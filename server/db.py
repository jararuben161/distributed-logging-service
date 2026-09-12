import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return psycopg2.connect(
        host = os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS logs(
    id SERIAL PRIMARY KEY,
    service VARCHAR(100)NOT NULL,
    severity VARCHAR(20) NOT NULL,
    message TEXT NOT NULL,
    timestamp TIMESTAMP NOT NULL,
    received_at TIMESTAMP NOT NULL DEFAULT NOW()
    );
    """)

    conn.commit()
    cursor.close()
    conn.close()


def insert_log(service, severity, message, timestamp):
    """
    Guarda un log nuevo en la base de datos.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO logs (service, severity, message, timestamp)
        VALUES (%s, %s, %s, %s);
    """, (service, severity, message, timestamp))

    conn.commit()
    cursor.close()
    conn.close()


def get_logs(timestamp_start=None, timestamp_end=None, received_at_start=None, received_at_end=None):
    """
    Busca logs en la base de datos, con filtros opcionales de fecha.
    Si no le pasan ningun filtro, devuelve todos los logs.
    """
    conn = get_connection()
    cursor = conn.cursor()

    # El "WHERE 1=1" es un truco: siempre es verdadero,
    # asi podemos ir agregando "AND algo" despues sin preocuparnos
    # si es el primer filtro o no.
    query = "SELECT id, service, severity, message, timestamp, received_at FROM logs WHERE 1=1"
    params = []

    if timestamp_start:
        query += " AND timestamp >= %s"
        params.append(timestamp_start)
    if timestamp_end:
        query += " AND timestamp <= %s"
        params.append(timestamp_end)
    if received_at_start:
        query += " AND received_at >= %s"
        params.append(received_at_start)
    if received_at_end:
        query += " AND received_at <= %s"
        params.append(received_at_end)

    query += " ORDER BY received_at DESC"

    cursor.execute(query, params)
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    # Convertimos cada fila (una tupla) en un diccionario,
    # para que despues sea facil transformarlo a JSON
    result = []
    for row in rows:
        result.append({
            "id": row[0],
            "service": row[1],
            "severity": row[2],
            "message": row[3],
            "timestamp": row[4].isoformat(),
            "received_at": row[5].isoformat(),
        })

    return result