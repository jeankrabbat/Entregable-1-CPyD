import numpy as np
from numba import njit

@njit
def calcular_siguiente_generacion(tablero, filas, columnas):
    nuevo_tablero = np.zeros((filas, columnas), dtype=np.int8)

    for fila in range(filas):
        for columna in range(columnas):

  
            vecinos = 0
            for df in range(-1, 2): 
                for dc in range(-1, 2):  
                    if df == 0 and dc == 0:
                        continue


                    fila_vecino = (fila + df) % filas
                    col_vecino = (columna + dc) % columnas

                    vecinos += tablero[fila_vecino, col_vecino]

            # reglas
            celda_actual = tablero[fila, columna]

            if celda_actual == 1:
                # Regla 1: muere por soledad
                if vecinos < 2:
                    nuevo_tablero[fila, columna] = 0
                # Regla 2: sobrevive con 2 o 3 vecinos
                elif vecinos == 2 or vecinos == 3:
                    nuevo_tablero[fila, columna] = 1
                # Regla 3: muere por superpoblación
                elif vecinos > 3:
                    nuevo_tablero[fila, columna] = 0
            else:
                # Regla 4: celda muerta nace si tiene exactamente 3 vecinos
                if vecinos == 3:
                    nuevo_tablero[fila, columna] = 1

    return nuevo_tablero


class GameOfLife:

    def __init__(self, rows, cols, initial_state=None):
        self.rows = rows
        self.cols = cols
        self.generacion = 0

        if initial_state is not None:
            self.tablero = np.array(initial_state, dtype=np.int8)
        else:
            self.tablero = np.random.choice(
                [0, 1],
                size=(rows, cols),
                p=[0.7, 0.3]   
            ).astype(np.int8)

    def step(self, usar_numba=False):

        if usar_numba:

            self.tablero = calcular_siguiente_generacion(
                self.tablero, self.rows, self.cols
            )
        else:
  
            self.tablero = self._step_normal()

        self.generacion += 1

    def _step_normal(self):


        nuevo_tablero = np.zeros((self.rows, self.cols), dtype=np.int8)

        for fila in range(self.rows):
            for columna in range(self.cols):

                vecinos = 0
                for df in range(-1, 2):
                    for dc in range(-1, 2):
                        if df == 0 and dc == 0:
                            continue
                        fila_vecino = (fila + df) % self.rows
                        col_vecino = (columna + dc) % self.cols
                        vecinos += self.tablero[fila_vecino, col_vecino]

                celda = self.tablero[fila, columna]

                if celda == 1:
                    if vecinos < 2 or vecinos > 3:
                        nuevo_tablero[fila, columna] = 0
                    else:
                        nuevo_tablero[fila, columna] = 1
                else:
                    if vecinos == 3:
                        nuevo_tablero[fila, columna] = 1

        return nuevo_tablero

    def run(self, steps, usar_numba=False):
        # Ejecuta múltiples generaciones seguidas
        for i in range(steps):
            self.step(usar_numba=usar_numba)

    def get_state(self):

        return self.tablero.copy()




def crear_glider(rows, cols):
    tablero = np.zeros((rows, cols), dtype=np.int8)
    tablero[1][2] = 1
    tablero[2][3] = 1
    tablero[3][1] = 1
    tablero[3][2] = 1
    tablero[3][3] = 1
    return tablero


def crear_blinker(rows, cols):
    tablero = np.zeros((rows, cols), dtype=np.int8)
    centro_fila = rows // 2
    centro_col = cols // 2
    tablero[centro_fila - 1][centro_col] = 1
    tablero[centro_fila][centro_col] = 1
    tablero[centro_fila + 1][centro_col] = 1
    return tablero


def crear_toad(rows, cols):
    tablero = np.zeros((rows, cols), dtype=np.int8)
    f = rows // 2
    c = cols // 2
    tablero[f][c] = 1
    tablero[f][c + 1] = 1
    tablero[f][c + 2] = 1
    tablero[f + 1][c - 1] = 1
    tablero[f + 1][c] = 1
    tablero[f + 1][c + 1] = 1
    return tablero


def crear_block(rows, cols):
    tablero = np.zeros((rows, cols), dtype=np.int8)
    f = rows // 2
    c = cols // 2
    tablero[f][c] = 1
    tablero[f][c + 1] = 1
    tablero[f + 1][c] = 1
    tablero[f + 1][c + 1] = 1
    return tablero
