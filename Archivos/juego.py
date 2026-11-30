"""juego.py
Punto de entrada de Batalla Naval. El menú y la conexión (IP y puerto)
se manejan por terminal; el juego se ve en una ventana gráfica (interfaz.py).
  1) Modo local (Jugador vs CPU)
  2) Modo en red como anfitrión (Jugador 1, usa server.py)
  3) Modo en red como invitado (Jugador 2, usa client.py)
"""
import client
import server
try:
    import interfaz
except ImportError as error:
    print(f"No se pudo cargar la ventana del juego: {error}")
    if "tkinter" in str(error):
        print("  - Windows/Mac: reinstala Python desde python.org marcando 'tcl/tk and IDLE'.")
        print("  - Linux (Debian/Ubuntu): sudo apt install python3-tk")
    raise SystemExit(1)

def pedir_puerto(por_defecto):
    texto = input(f"Puerto [{por_defecto}]: ").strip()
    return int(texto) if texto.isdigit() else por_defecto

def jugar_local():
    print("Abriendo la ventana del juego... (ciérrala para volver al menú)")
    interfaz.abrir_ventana("local")

def modo_anfitrion():
    puerto = pedir_puerto(server.PUERTO_POR_DEFECTO)
    try:
        conexion = server.iniciar_servidor(puerto)
    except OSError as error:
        print(f"No se pudo iniciar el servidor: {error}")
        return
    print("Abriendo la ventana del juego... (ciérrala para volver al menú)")
    interfaz.abrir_ventana("red", conexion, soy_anfitrion=True)

def modo_invitado():
    ip = input("IP del Jugador 1: ").strip()
    puerto = pedir_puerto(client.PUERTO_POR_DEFECTO)
    conexion = client.conectar(ip, puerto)
    if conexion is None:
        return
    print("Abriendo la ventana del juego... (ciérrala para volver al menú)")
    interfaz.abrir_ventana("red", conexion, soy_anfitrion=False)

def main():
    while True:
        print("\n===== BATALLA NAVAL =====")
        print("1) Modo local (vs CPU)")
        print("2) Modo en red: crear partida (Jugador 1)")
        print("3) Modo en red: unirse a partida (Jugador 2)")
        print("4) Salir")
        opcion = input("Elige una opción: ").strip()
        try:
            if opcion == "1":
                jugar_local()
            elif opcion == "2":
                modo_anfitrion()
            elif opcion == "3":
                modo_invitado()
            elif opcion == "4":
                print("¡Hasta la próxima!")
                return
            else:
                print("Opción no válida.")
        except (KeyboardInterrupt, EOFError):
            print("\nCancelado.")
if __name__ == "__main__":
    main()
