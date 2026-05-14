import random 
import os

class TresEnRaya: 
    def __init__(self, jugador1 , jugador2 ):
        self.jugador1 = jugador1
        self.jugador2 = jugador2
        self.tablero = [
            [" ", " ", " "],
            [" ", " ", " "],
            [" ", " ", " "]
        ]

        self.jugador_actual = ""
        self.simbolo_actual = ""
        self.juego_terminado = False
        self.elegir_inicio()

    def elegir_inicio(self):

        if random.randint(0, 1) == 0:
            self.jugador_actual = self.jugador1
            self.simbolo_actual = "X"

        else:
            self.jugador_actual = self.jugador2
            self.simbolo_actual = "X"

    def mostrar_tablero(self, con_numeros = True):
        numero = 1

        for fila in range(3):
            for columna in range(3):

                if self.tablero[fila][columna] == " " and con_numeros:
                    print(numero, end="")
                else:
                    print(self.tablero[fila][columna], end="")

                if columna < 2:
                    print(" | ", end="")

                numero += 1
            print()

            if fila < 2:
                print("--+---+--")

    def colocar_ficha(self, posicion):

        if posicion < 1 or posicion > 9:
            print("Posicion fuera de rango :(")
            return False

        fila = (posicion - 1) // 3
        columna = (posicion - 1) % 3

        if self.tablero[fila][columna] != " ":
            print("La posicion ya esta ocupada")
            return False

        self.tablero[fila][columna] = self.simbolo_actual
        return True

    def verificar_ganador(self):

        # Filas
        for fila in self.tablero:
            if fila[0] == fila[1] == fila[2] and fila[0] != " ":
                return fila[0]

        for columna in range(3):
            if (
                self.tablero[0][columna]
                == self.tablero[1][columna]
                == self.tablero[2][columna]
                and self.tablero[0][columna] != " "
            ):
                return self.tablero[0][columna]

        if (
            self.tablero[0][0]
            == self.tablero[1][1]
            == self.tablero[2][2]
            and self.tablero[0][0] != " "
        ):
            return self.tablero[0][0]

        if (
            self.tablero[0][2]
            == self.tablero[1][1]
            == self.tablero[2][0]
            and self.tablero[0][2] != " "
        ):
            return self.tablero[0][2]

        return None

    def tablero_lleno(self):

        for fila in self.tablero:
            if " " in fila:
                return False

        return True 
    
    def cambiar_turno(self):

        if self.simbolo_actual == "X": 
            self.simbolo_actual = "O"

            if self.jugador_actual == self.jugador1:
                self.jugador_actual = self.jugador2

            else:
                self.jugador_actual = self.jugador1

        else:
            self.simbolo_actual = "X"

            if self.jugador_actual == self.jugador1:
                self.jugador_actual = self.jugador2
            else:
                self.jugador_actual = self.jugador1

    def reiniciar(self):
        
        self.tablero = [
            [" ", " ", " "],
            [" ", " ", " "],
            [" ", " ", " "]
        ]

        self.juego_terminado = False
        self.elegir_inicio()


def cargar_historial():

    historial = {}

    if os.path.exists("historial.txt"):

        archivo = open("historial.txt", "r")

        for linea in archivo:

            datos = linea.strip().split(",")

            nombre = datos[0]
            victorias = int(datos[1])

            historial[nombre] = victorias

        archivo.close()

    return historial


def guardar_historial(historial):

    archivo = open("historial.txt", "w")

    for nombre in historial:
        archivo.write(f"{nombre},{historial[nombre]}\n")

    archivo.close()


historial = cargar_historial()

jugador1 = input("Ingresa el nombre del jugador 1: ")
jugador2 = input("Ingresa el nombre del jugador 2: ")

if jugador1 not in historial:
    historial[jugador1] = 0

if jugador2 not in historial:
    historial[jugador2] = 0

juego = TresEnRaya(jugador1, jugador2)

while True:

    juego.reiniciar()

    while True:

        juego.mostrar_tablero(con_numeros = True)

        print(f"Turno de: {juego.jugador_actual}")
        print(f"Simbolo: {juego.simbolo_actual}")

        posicion = int(input("Ingresa la posicion de la ficha (1-9): "))

        while posicion not in range(1,10):
            print("ERROR!!!: Número inválido, tiene que ser del 1 al 9")
            posicion = int(input("Ingresa la posicion de la ficha (1-9): "))

        if juego.colocar_ficha(posicion):

            ganador = juego.verificar_ganador()

            if ganador != None:

                juego.mostrar_tablero(con_numeros = False)

                print(f"Ganador: {juego.jugador_actual}")

                historial[juego.jugador_actual] += 1

                print(f"Historial: {historial}")

                break

            elif juego.tablero_lleno():

                juego.mostrar_tablero(con_numeros = False)

                print("Empate")

                break

            else:
                juego.cambiar_turno()

    opcion = input("Desea jugar otra vez? (s/n): ")

    if opcion.lower() != "s":
        guardar_historial(historial)
        print("Historial guardado")
        break