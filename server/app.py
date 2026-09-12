

from flask import Flask, request, jsonify
from datetime import datetime

from auth import get_service_by_token
from db import init_db, insert_log, get_logs

app = Flask(__name__)

# Al arrancar el servidor, nos aseguramos de que la tabla exista
init_db()


def check_auth():

    auth_header = request.headers.get("Authorization", "")

    if not auth_header.startswith("Token "):
        return None

    token = auth_header.replace("Token ", "", 1)
    return get_service_by_token(token)


@app.route("/logs", methods=["POST"])
def post_logs():
    service = check_auth()
    if service is None:
        return jsonify({"error": "Quién sos, bro?"}), 401

    data = request.get_json()

    # Soportamos que manden un solo log (dict) o varios de una (lista de dicts)
    if isinstance(data, dict):
        data = [data]

    guardados = 0
    for log in data:
        insert_log(
            service=log.get("service", service),
            severity=log.get("severity", "INFO"),
            message=log.get("message", ""),
            timestamp=log.get("timestamp", datetime.now().isoformat()),
        )
        guardados += 1

    return jsonify({"mensaje": f"{guardados} log(s) guardado(s)"}), 201


@app.route("/logs", methods=["GET"])
def get_logs_endpoint():
    logs = get_logs(
        timestamp_start=request.args.get("timestamp_start"),
        timestamp_end=request.args.get("timestamp_end"),
        received_at_start=request.args.get("received_at_start"),
        received_at_end=request.args.get("received_at_end"),
    )
    return jsonify(logs), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)