# tablero.py
from evento import Evento

class Tablero:
    def __init__(self, tamaño=30):
        self._tamaño = tamaño
        self._casillas = [None] * (tamaño + 1)
        self._eventos = []

    @property
    def tamaño(self):
        return self._tamaño

    @property
    def casillas(self):
        return self._casillas

    def generar_eventos(self):
        trampa = Evento("Trampa de Arena", range(5, 11), "retrocede 2")
        canonazo = Evento("Cañonazo", range(11, 19), "pierde un turno")
        cofre = Evento("Cofre de Oro", range(19, 25), "avanza 4")
        kraken = Evento("Kraken", range(25, 30), "retroceso o muerte")

        self._eventos = [trampa, canonazo, cofre, kraken]

        for evento in self._eventos:
            for i in evento.rango_casillas:
                self._casillas[i] = evento

        self._casillas[30] = "Tesoro"

    def verificar_evento(self, jugador):
        posicion_actual = jugador.posicion
        evento_actual = self._casillas[posicion_actual]
        if isinstance(evento_actual, Evento):
            evento_actual.aplicar_evento(jugador)
        elif evento_actual == "Tesoro":
            print(f"¡{jugador.nombre} ha llegado al tesoro! Victoria asegurada.")
        else:
            print(f"Casilla {posicion_actual} segura. Continúa tu camino.")

    def mostrar_tablero(self):
        for i in range(1, self._tamaño + 1):
            evento_actual = self._casillas[i]
            if isinstance(evento_actual, Evento):
                print(f"{i}: {evento_actual.nombre}")
            elif evento_actual == "Tesoro":
                print(f"{i}: Tesoro")
            else:
                print(f"{i}: Casilla segura")
