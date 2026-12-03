# distributed-logging-service

Servicio central que recibe logs de varios servicios, los guarda en PostgreSQL y permite consultarlos por fecha.

## Introducción

En un sistema con varios servicios (pagos, login, inventario), cada uno genera sus propios logs. Si quedan repartidos, encontrar la causa de una falla es muy lento. La idea de este proyecto es centralizarlos: cada servicio envía sus logs a un servidor común, que verifica quién los manda y los guarda en una sola base de datos.

El servicio incluye simuladores de clientes que generan logs para probarlo.

## Desarrollo

### Herramientas

| Herramienta | Para qué se usó |
|---|---|
| Python | Lenguaje del proyecto |
| Flask | Servidor web y API REST |
| PostgreSQL y psycopg2 | Base de datos y conexión desde Python |
| python-dotenv | Guardar las credenciales de la base fuera del código |
| Requests | Simuladores de clientes que envían logs |

### Cómo funciona

- **Autenticación por token.** Cada servicio tiene su propio token y lo envía en el encabezado `Authorization: Token <token>`. Si falta o es inválido, el servidor responde con error 401.
- **Recepción de logs.** `POST /logs` acepta un log o una lista de logs en formato JSON. Cada uno guarda servicio, severidad, mensaje y fecha del evento, y la base agrega automáticamente la fecha de recepción.
- **Consulta.** `GET /logs` devuelve los logs y permite filtrarlos por rango de fecha del evento (`timestamp_start`, `timestamp_end`) o de recepción (`received_at_start`, `received_at_end`).
- **Simuladores.** `client_simulator.py` simula servicios enviando logs, y `thousend_tesr.py` envía 1.000 logs con severidades y mensajes aleatorios como prueba de carga.

### Estructura

```
server/
  app.py     Rutas de la API
  auth.py    Verificación de tokens
  db.py      Conexión y consultas a PostgreSQL
clients/
  client_simulator.py   Simulador de servicios
  thousend_tesr.py      Prueba con 1.000 logs
```

## Conclusión

Cada herramienta cumple una función: **Flask** recibe y responde los pedidos, los **tokens** identifican de qué servicio viene cada log, **PostgreSQL** los guarda de forma ordenada y consultable, y **dotenv** evita dejar contraseñas dentro del código.

