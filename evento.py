# evento.py
import random

class Evento:
    def __init__(self, nombre, rango_casillas, efecto):
        self._nombre = nombre
        self._rango_casillas = rango_casillas
        self._efecto = efecto

    @property
    def nombre(self):
        return self._nombre

    @property
    def rango_casillas(self):
        return self._rango_casillas

    @property
    def efecto(self):
        return self._efecto

    def aplicar_evento(self, jugador):
        if self._nombre == "Trampa de Arena":
            print("¡Caíste en una trampa de arena! Retrocedes 2 casillas.")
            jugador.retroceder(2)
        elif self._nombre == "Cañonazo":
            print("¡Un cañonazo! Pierdes un turno.")
            jugador.perder_turno()
        elif self._nombre == "Cofre de Oro":
            print("¡Encontraste un cofre de oro! Avanzas 4 casillas.")
            jugador.mover(4)
        elif self._nombre == "Kraken":
            print("¡Cuidado, el Kraken aparece!")
            tirada = random.randint(1,6)
            if tirada % 2 == 1:
                print("¡El Kraken te derrotó! Partida perdida.")
                jugador.morir()
            else:
                print("¡El Kraken te envió de vuelta al inicio!")
                jugador.reiniciar_posicion()
        else:
            print(f"Evento {self._nombre} no definido.")

    def __str__(self):
        return f"{self._nombre} - Casillas: {self._rango_casillas} - Efecto: {self._efecto}"
