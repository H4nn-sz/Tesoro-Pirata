# jugador.py
class Jugador:
    def __init__(self, nombre, edad):
        self._nombre = nombre
        self._edad = edad
        self._posicion = 1
        self._turno_perdido = False
        self._vivo = True

    @property
    def nombre(self):
        return self._nombre

    @property
    def edad(self):
        return self._edad

    @property
    def posicion(self):
        return self._posicion

    @property
    def turno_perdido(self):
        return self._turno_perdido

    def mover(self, casillas):
        if self._vivo:
            self._posicion += casillas
            if self._posicion > 30:
                self._posicion = 30

    def retroceder(self, casillas):
        self._posicion -= casillas
        if self._posicion < 1:
            self._posicion = 1

    def perder_turno(self):
        self._turno_perdido = True

    def recuperar_turno(self):
        self._turno_perdido = False

    def morir(self):
        self._vivo = False

    def reiniciar_posicion(self):
        self._posicion = 1

    def esta_vivo(self):
        return self._vivo
