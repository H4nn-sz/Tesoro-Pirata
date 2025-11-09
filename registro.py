# registro.py
from datetime import datetime

class Registro:
    def __init__(self):
        self.partidas = {}

    def agregar_partida(self, jugador, lanzamientos, resultado, maxima_posicion, contador_kraken):
        fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.partidas[fecha_hora] = {
            "jugador": jugador.nombre,
            "edad": jugador.edad,
            "lanzamientos": lanzamientos,
            "resultado": resultado,
            "maxima_posicion": maxima_posicion,
            "contador_kraken": contador_kraken
        }

    def mostrar_estadisticas(self):
        if not self.partidas:
            print("No hay partidas registradas.")
            return
        for fecha, datos in self.partidas.items():
            print(f"{fecha}: {datos}")

    def mostrar_estadisticas_jugador(self, nombre_jugador):
        filtradas = {fecha: datos for fecha, datos in self.partidas.items() if datos["jugador"] == nombre_jugador}
        if not filtradas:
            print(f"No hay partidas registradas para {nombre_jugador}.")
        for fecha, datos in filtradas.items():
            print(f"{fecha}: {datos}")
