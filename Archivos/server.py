"""server.py
Jugador 1 (anfitrión): abre un socket servidor TCP y espera al Jugador 2.
"""
import socket
from game_logic import Conexion
PUERTO_POR_DEFECTO = 5000

def obtener_ip_local():
    """IP de la red local para que el Jugador 2 sepa a dónde conectarse."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))  # no envía datos, solo elige la interfaz
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()

def iniciar_servidor(puerto=PUERTO_POR_DEFECTO, host="0.0.0.0"):
    """Bloquea hasta que un cliente se conecta. Devuelve una Conexion."""
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((host, puerto))
    servidor.listen(1)
    print(f"Servidor listo. Pásale al Jugador 2 esta IP: {obtener_ip_local()}  puerto: {puerto}")
    print("Esperando al Jugador 2... (Ctrl+C para cancelar)")
    try:
        sock, direccion = servidor.accept()
    finally:
        servidor.close()
    print(f"Jugador 2 conectado desde {direccion[0]}")
    return Conexion(sock)
