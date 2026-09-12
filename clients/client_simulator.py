
import requests
import random
import time
from datetime import datetime

SERVER_URL = "http://127.0.0.1:5000/logs"

# Cada "servicio simulado" tiene su propio token, igual que en auth.py
SERVICIOS = [
    {"nombre": "servicio-pagos", "token": "abc123"},
    {"nombre": "servicio-login", "token": "def456"},
    {"nombre": "servicio-inventario", "token": "ghi789"},
]

SEVERIDADES = ["INFO", "DEBUG", "ERROR", "WARNING"]

MENSAJES = [
    "Conexion establecida correctamente",
    "Usuario no encontrado",
    "Tiempo de espera agotado",
    "Operacion completada con exito",
    "Error inesperado al procesar la solicitud",
]


def generar_log_falso(servicio):
    """
    Arma un log falso (pero con formato real) para un servicio dado.
    """
    return {
        "service": servicio["nombre"],
        "severity": random.choice(SEVERIDADES),
        "message": random.choice(MENSAJES),
        "timestamp": datetime.now().isoformat(),
    }


def enviar_log(servicio, log):
    """
    Manda el log al servidor central por POST, con el token del servicio.
    """
    headers = {
        "Authorization": f"Token {servicio['token']}",
        "Content-Type": "application/json",
    }
    respuesta = requests.post(SERVER_URL, json=log, headers=headers)
    print(f"[{servicio['nombre']}] status {respuesta.status_code}: {respuesta.json()}")


if __name__ == "__main__":
    # Cada servicio manda 3 logs de prueba
    for servicio in SERVICIOS:
        for _ in range(3):
            log = generar_log_falso(servicio)
            enviar_log(servicio, log)
            time.sleep(0.5)  # una pausita, para que no sea todo instantaneo