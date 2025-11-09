# main.py
from jugador import Jugador
from tablero import Tablero
from evento import Evento
from registro import Registro
import auxiliares

def registrar_jugador():
    while True:
        nombre_jugador = input("Ingrese su nombre (máx 16 caracteres): ")
        if len(nombre_jugador) > 16:
            print("Nombre demasiado largo, intenta nuevamente.")
            continue
        try:
            edad_jugador = int(input("Ingrese su edad: "))
            if edad_jugador < 5 or edad_jugador > 90:
                print("Edad inválida, intenta nuevamente.")
                continue
            break
        except ValueError:
            print("Edad inválida, debe ser un número entero.")
    return Jugador(nombre_jugador, edad_jugador)

def iniciar_juego(jugador, registro_juego):
    tablero = Tablero()
    tablero.generar_eventos()
    turno_perdido = False
    maxima_posicion = 1
    contador_kraken = 0
    contador_lanzamientos = 0

    print(f"\n¡Comienza la partida de {jugador.nombre}!\n")
    auxiliares.print_pirata()

    while jugador.posicion < 30 and jugador.esta_vivo():
        if jugador.turno_perdido:
            print(f"{jugador.nombre} pierde este turno por un evento anterior.")
            jugador.recuperar_turno()
        else:
            input("Presiona ENTER para lanzar el dado...")
            tirada_dado = auxiliares.lanzar_dado()
            jugador.mover(tirada_dado)
            contador_lanzamientos += 1
            if jugador.posicion > maxima_posicion:
                maxima_posicion = jugador.posicion
            tablero.verificar_evento(jugador)

    resultado_partida = "Victoria" if jugador.posicion >= 30 and jugador.esta_vivo() else "Derrota"
    if resultado_partida == "Victoria":
        print(f"\n¡Felicidades {jugador.nombre}! Has llegado al tesoro.\n")
        auxiliares.print_barco()
    registro_juego.agregar_partida(jugador, contador_lanzamientos, resultado_partida, maxima_posicion, contador_kraken)

def mostrar_menu():
    print("\n--- MENÚ DEL JUEGO ---")
    print("1. Ver instrucciones")
    print("2. Registrar jugador")
    print("3. Iniciar nuevo juego")
    print("4. Mostrar estadísticas generales")
    print("5. Mostrar estadísticas de un jugador")
    print("6. Salir")

def main():
    jugador_actual = None
    registro_juego = Registro()

    while True:
        mostrar_menu()
        try:
            opcion_seleccionada = int(input("Elige una opción: "))
        except ValueError:
            print("Opción inválida, ingresa un número entre 1 y 6.")
            continue

        if opcion_seleccionada == 1:
            auxiliares.print_pirata()
            print("""
Objetivo: Llegar al casillero 30 para ganar el tesoro.
Obstáculos y Eventos:
- Trampa de Arena (5-10): Retrocede 2 casillas
- Cañonazo (11-18): Pierde un turno
- Cofre de Oro (19-24): Avanza 4 casillas
- Kraken (25-29): Dado impar = pierde / Dado par = retrocede al inicio
""")
        elif opcion_seleccionada == 2:
            jugador_actual = registrar_jugador()
            print(f"Jugador {jugador_actual.nombre} registrado con éxito.\n")
        elif opcion_seleccionada == 3:
            if jugador_actual is None:
                print("Primero debes registrar un jugador.")
            else:
                iniciar_juego(jugador_actual, registro_juego)
        elif opcion_seleccionada == 4:
            registro_juego.mostrar_estadisticas()
        elif opcion_seleccionada == 5:
            if not registro_juego.partidas:
                print("No hay partidas registradas aún.")
            else:
                nombre_jugador = input("Ingrese el nombre del jugador: ")
                registro_juego.mostrar_estadisticas_jugador(nombre_jugador)
        elif opcion_seleccionada == 6:
            print("Gracias por jugar a El Tesoro Pirata. ¡Hasta la próxima!")
            break
        else:
            print("Opción inválida, intenta nuevamente.")

if __name__ == "__main__":
    main()
