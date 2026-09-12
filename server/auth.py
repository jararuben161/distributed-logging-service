# Lista manual de tokens validos: token -> nombre del servicio dueño
VALID_TOKENS = {
    "abc123": "servicio-pagos",
    "def456": "servicio-login",
    "ghi789": "servicio-inventario",
}


def get_service_by_token(token):
    """
    Si el token es valido, devuelve el nombre del servicio dueño.
    Si no es valido, devuelve None.
    """
    return VALID_TOKENS.get(token)