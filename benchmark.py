# Tarea 1 - Juego de la Vida de Conway
# Parte 3: Medición de rendimiento y complejidad empírica

import time
import numpy as np
import matplotlib.pyplot as plt
from game_of_life import GameOfLife



TAMANOS = [32, 64, 128, 256, 512, 1024]

REPETICIONES = 10


def medir_tiempo_por_iteracion(rows, cols, repeticiones, usar_numba=False):
    """
    Mide el tiempo promedio de una iteración para una grilla de tamaño rows x cols.

    Parámetros:
        rows, cols   : tamaño de la grilla
        repeticiones : cuántas veces correr step() para promediar
        usar_numba   : si True usa la versión Numba

    Retorna:
        tiempo_promedio : segundos por iteración (promedio de todas las repeticiones)
    """

    juego = GameOfLife(rows, cols)

    if usar_numba:
        juego.step(usar_numba=True)

    tiempos = []

    for i in range(repeticiones):
        inicio = time.perf_counter()     
        juego.step(usar_numba=usar_numba)
        fin = time.perf_counter()

        tiempos.append(fin - inicio)


    return np.mean(tiempos)


def correr_benchmark():
    """
    Corre el benchmark completo para todos los tamaños,
    tanto con NumPy como con Numba.

    Retorna:
        celdas          : lista con el número de celdas de cada grilla
        tiempos_numpy   : tiempo promedio por iteración con NumPy
        tiempos_numba   : tiempo promedio por iteración con Numba
    """

    celdas = []
    tiempos_numpy = []
    tiempos_numba = []

    print(f"{'Tamaño':<12} {'Celdas':<12} {'NumPy (s)':<15} {'Numba (s)':<15}")
    print("-" * 54)

    for tam in TAMANOS:
        n_celdas = tam * tam

        t_numpy = medir_tiempo_por_iteracion(tam, tam, REPETICIONES, usar_numba=False)
        t_numba = medir_tiempo_por_iteracion(tam, tam, REPETICIONES, usar_numba=True)

        celdas.append(n_celdas)
        tiempos_numpy.append(t_numpy)
        tiempos_numba.append(t_numba)

        print(f"{tam}x{tam:<8} {n_celdas:<12} {t_numpy:<15.6f} {t_numba:<15.6f}")

    return celdas, tiempos_numpy, tiempos_numba


def graficar_resultados(celdas, tiempos_numpy, tiempos_numba):
    """
    Genera dos gráficas:
        1. Escala normal: tiempo vs número de celdas
        2. Escala log-log: mismos datos pero en escala logarítmica

    En ambas se comparan NumPy, Numba y las curvas teóricas O(n), O(n log n), O(n²).
    """

    celdas = np.array(celdas)
    tiempos_numpy = np.array(tiempos_numpy)
    tiempos_numba = np.array(tiempos_numba)

    escala = tiempos_numpy[0] / celdas[0]        

    curva_on    = escala * celdas
    curva_onlogn = escala * celdas * np.log2(celdas)
    curva_on2   = escala * celdas ** 2


    curva_on     = curva_on     * (tiempos_numpy[0] / curva_on[0])
    curva_onlogn = curva_onlogn * (tiempos_numpy[0] / curva_onlogn[0])
    curva_on2    = curva_on2    * (tiempos_numpy[0] / curva_on2[0])

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(celdas, tiempos_numpy,  "o-",  color="blue",   label="NumPy (medido)")
    ax.plot(celdas, tiempos_numba,  "s-",  color="green",  label="Numba (medido)")
    ax.plot(celdas, curva_on,       "--",  color="gray",   label="O(n) teórico")
    ax.plot(celdas, curva_onlogn,   "-.",  color="orange", label="O(n log n) teórico")
    ax.plot(celdas, curva_on2,      ":",   color="red",    label="O(n²) teórico")

    ax.set_xlabel("Número de celdas (n = filas × columnas)")
    ax.set_ylabel("Tiempo promedio por iteración (segundos)")
    ax.set_title("Rendimiento del Juego de la Vida - Escala normal")
    ax.legend()
    ax.grid(True)

    plt.tight_layout()
    plt.savefig("benchmark_normal.png", dpi=150)
    print("Gráfica guardada como benchmark_normal.png")
    plt.close()

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.loglog(celdas, tiempos_numpy,  "o-",  color="blue",   label="NumPy (medido)")
    ax.loglog(celdas, tiempos_numba,  "s-",  color="green",  label="Numba (medido)")
    ax.loglog(celdas, curva_on,       "--",  color="gray",   label="O(n) teórico")
    ax.loglog(celdas, curva_onlogn,   "-.",  color="orange", label="O(n log n) teórico")
    ax.loglog(celdas, curva_on2,      ":",   color="red",    label="O(n²) teórico")

    ax.set_xlabel("Número de celdas (n) — escala logarítmica")
    ax.set_ylabel("Tiempo promedio por iteración (s) — escala logarítmica")
    ax.set_title("Rendimiento del Juego de la Vida - Escala log-log")
    ax.legend()
    ax.grid(True, which="both")  

    plt.tight_layout()
    plt.savefig("benchmark_loglog.png", dpi=150)
    print("Gráfica guardada como benchmark_loglog.png")


    plt.show()

if __name__ == "__main__":
    print("=== Benchmark - Juego de la Vida ===\n")
    print(f"Tamaños a probar: {TAMANOS}")
    print(f"Repeticiones por tamaño: {REPETICIONES}\n")

    celdas, tiempos_numpy, tiempos_numba = correr_benchmark()

    print("\nGenerando gráficas...")
    graficar_resultados(celdas, tiempos_numpy, tiempos_numba)

    print("\nListo.")