import client
import server
from game_logic import (
    Tablero, Seguimiento, CPU,
    R_HUNDIDO, R_REPETIDO, R_INVALIDO,
    parsear_coordenada, nombre_coordenada, mostrar_tableros,
)


def pedir_disparo(seguimiento):
    # Pide en dónde realizar el disparo
    while True:
        texto = input("Tu disparo (ej. B5): ")
        coord = parsear_coordenada(texto)
        if coord is None:
            print("Coordenada inválida, intenta otra vez")
            continue
        fila, col = coord
        if seguimiento.ya_disparado(fila, col):
            print("Ya disparaste ahí, elige otra casilla")
            continue
        return fila, col


def jugar_local():
    # Prepara la partida (tableros y barcos de manera aleatoria)
    tu_flota = Tablero()
    tu_flota.colocar_flota_aleatoria()
    rival = Tablero()
    rival.colocar_flota_aleatoria()
    mis_disparos = Seguimiento()
    cpu = CPU()

    while True:
        mostrar_tableros(tu_flota, mis_disparos)

        # Tu turno
        fila, col = pedir_disparo(mis_disparos)
        resultado, barco = rival.recibir_disparo(fila, col)
        mis_disparos.registrar(fila, col, resultado)
        print("Resultado:", resultado)
        if rival.flota_hundida():
            print("¡Ganaste!")
            break

        # Turno de la CPU
        f, c = cpu.elegir()
        resultado, barco = tu_flota.recibir_disparo(f, c)
        cpu.informar(f, c, resultado)
        print("La CPU disparó a", nombre_coordenada(f, c), "->", resultado)
        if tu_flota.flota_hundida():
            print("Perdiste")
            break


def jugar_red(conexion, soy_servidor):
    # Cada jugador tiene solo su flota
    # El Jugador 1 (servidor) dispara primero y luego se turnan
    mi_flota = Tablero()
    mi_flota.colocar_flota_aleatoria()
    mis_disparos = Seguimiento()
    mi_turno = soy_servidor

    try:
        while True:
            mostrar_tableros(mi_flota, mis_disparos)

            if mi_turno:
                # Tu turno:
                fila, col = pedir_disparo(mis_disparos)
                conexion.enviar({"tipo": "disparo", "fila": fila, "col": col})
                respuesta = conexion.recibir()
                if respuesta is None:
                    print("El rival se desconectó")
                    break
                if respuesta.get("tipo") != "resultado":
                    print("Mensaje inesperado del rival")
                    break

                resultado = respuesta.get("resultado")
                if resultado in (R_REPETIDO, R_INVALIDO):
                    print("El rival no aceptó ese disparo, intenta otra vez")
                    continue

                mis_disparos.registrar(fila, col, resultado)
                print("Resultado:", resultado)
                if resultado == R_HUNDIDO:
                    print("¡Hundiste el", respuesta.get("barco"), "!")
                if respuesta.get("fin"):
                    mostrar_tableros(mi_flota, mis_disparos)
                    print("¡Ganaste!")
                    break
                mi_turno = False

            else:
                # Turno del rival:
                print("Esperando el disparo del rival...")
                mensaje = conexion.recibir()
                if mensaje is None:
                    print("El rival se desconectó")
                    break
                if mensaje.get("tipo") != "disparo":
                    print("Mensaje inesperado del rival")
                    break

                fila = mensaje.get("fila")
                col = mensaje.get("col")
                if isinstance(fila, int) and isinstance(col, int):
                    resultado, barco = mi_flota.recibir_disparo(fila, col)
                else:
                    resultado, barco = R_INVALIDO, None
                fin = mi_flota.flota_hundida()
                conexion.enviar({
                    "tipo": "resultado",
                    "resultado": resultado,
                    "barco": barco,
                    "fin": fin,
                })

                if resultado in (R_REPETIDO, R_INVALIDO):
                    continue
                print("El rival disparó a", nombre_coordenada(fila, col), "->", resultado)
                if resultado == R_HUNDIDO:
                    print("Te hundieron el", barco)
                if fin:
                    mostrar_tableros(mi_flota, mis_disparos)
                    print("Perdiste")
                    break
                mi_turno = True

    except (KeyboardInterrupt, EOFError):
        print("\nPartida cancelada")
    except (OSError, ValueError):
        print("Se perdió la conexión con el rival")
    finally:
        conexion.cerrar()


def pedir_puerto():
    por_defecto = server.PUERTO_POR_DEFECTO
    while True:
        texto = input(f"Puerto (Enter = {por_defecto}): ").strip()
        if texto == "":
            return por_defecto
        if texto.isdigit() and 1024 <= int(texto) <= 65535:
            return int(texto)
        print("Puerto inválido, escribe un número entre 1024 y 65535")


def modo_red():
    while True:
        print("""
1) Crear partida (serás el Jugador 1)
2) Unirse a una partida (serás el Jugador 2)
3) Volver
""")
        resp = input("Elige una opción: ").strip().lower()
        if resp in ("1", "1)", "uno"):
            puerto = pedir_puerto()
            try:
                conexion = server.iniciar_servidor(puerto)
            except OSError as error:
                print("No se pudo abrir el puerto:", error)
                continue
            except KeyboardInterrupt:
                print("\nEspera cancelada")
                continue
            jugar_red(conexion, True)
            return
        elif resp in ("2", "2)", "dos"):
            ip = input("IP del Jugador 1: ").strip()
            if ip == "":
                print("Escribe la IP que te dio el Jugador 1")
                continue
            puerto = pedir_puerto()
            conexion = client.conectar(ip, puerto)
            if conexion is None:
                continue
            jugar_red(conexion, False)
            return
        elif resp in ("3", "3)", "tres", "volver"):
            return
        else:
            print("Opción inválida, elige 1, 2 o 3")


def menu():
    while True:
        print("""
1) Modo Local: Vs CPU
2) Modo Red: Vs Jugador
3) Salir
""")
        resp = input("Elige una opción: ").strip().lower()
        if resp in ("1", "1)", "uno"):
            print("=== MODO LOCAL ===")
            jugar_local()
        elif resp in ("2", "2)", "dos"):
            print("=== MODO RED ===")
            modo_red()
        elif resp in ("3", "3)", "tres", "salir"):
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida, elige 1, 2 o 3")


if __name__ == "__main__":
    menu()
