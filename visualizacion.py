import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from game_of_life import GameOfLife, crear_glider, crear_blinker, crear_toad


def animar_juego(rows=64, cols=64, generaciones=100, intervalo_ms=100, usar_numba=False):
    """
    Muestra una animación del Juego de la Vida con una grilla aleatoria.

    Parámetros:
        rows, cols      : tamaño de la grilla (funciona con 32x32, 128x128, 512x512, etc.)
        generaciones    : cuántos pasos animar
        intervalo_ms    : milisegundos entre cada frame
        usar_numba      : si True usa la versión rápida con Numba
    """

    juego = GameOfLife(rows, cols)

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_title(f"Juego de la Vida - Grilla {rows}x{cols}")
    ax.axis("off")

    imagen = ax.imshow(juego.get_state(), cmap="binary", vmin=0, vmax=1)

    texto_gen = ax.text(
        0.02, 0.95, "",
        transform=ax.transAxes,
        color="red",
        fontsize=10
    )

    def actualizar(frame):
        juego.step(usar_numba=usar_numba)
        imagen.set_data(juego.get_state())
        texto_gen.set_text(f"Generación: {juego.generacion}")
        return imagen, texto_gen

    anim = animation.FuncAnimation(
        fig,
        actualizar,
        frames=generaciones,
        interval=intervalo_ms,
        blit=True
    )

    plt.tight_layout()
    plt.show()

    return anim


def animar_patron(nombre_patron, rows=32, cols=32, generaciones=20, intervalo_ms=200):
    """
    Anima un patrón clásico específico.

    Parámetros:
        nombre_patron : "glider", "blinker" o "toad"
        rows, cols    : tamaño de la grilla
        generaciones  : cuántos pasos animar
        intervalo_ms  : milisegundos entre cada frame
    """

    patrones = {
        "glider":  crear_glider(rows, cols),
        "blinker": crear_blinker(rows, cols),
        "toad":    crear_toad(rows, cols),
    }

    if nombre_patron not in patrones:
        print(f"Patrón '{nombre_patron}' no reconocido.")
        print(f"Opciones disponibles: {list(patrones.keys())}")
        return

    tablero_inicial = patrones[nombre_patron]
    juego = GameOfLife(rows, cols, initial_state=tablero_inicial)

    fig, ax = plt.subplots(figsize=(5, 5))
    ax.set_title(f"Patrón: {nombre_patron.capitalize()} ({rows}x{cols})")
    ax.axis("off")

    imagen = ax.imshow(juego.get_state(), cmap="binary", vmin=0, vmax=1)
    texto_gen = ax.text(
        0.02, 0.95, "Generación: 0",
        transform=ax.transAxes,
        color="red",
        fontsize=10
    )

    def actualizar(frame):
        juego.step()
        imagen.set_data(juego.get_state())
        texto_gen.set_text(f"Generación: {juego.generacion}")
        return imagen, texto_gen

    anim = animation.FuncAnimation(
        fig,
        actualizar,
        frames=generaciones,
        interval=intervalo_ms,
        blit=True
    )

    plt.tight_layout()
    plt.show()

    return anim


def mostrar_evolucion_patrones(generaciones_a_mostrar=None):
    """
    Muestra una cuadrícula con los 3 patrones clásicos y su evolución
    en varias generaciones. Se guarda como imagen para el informe.
    """

    if generaciones_a_mostrar is None:
        generaciones_a_mostrar = [0, 1, 2, 4, 8]

    patrones = {
        "Glider":  crear_glider(16, 16),
        "Blinker": crear_blinker(16, 16),
        "Toad":    crear_toad(16, 16),
    }

    num_patrones = len(patrones)
    num_gens = len(generaciones_a_mostrar)

    fig, ejes = plt.subplots(
        num_patrones, num_gens,
        figsize=(num_gens * 2.5, num_patrones * 2.5)
    )

    fig.suptitle("Evolución de patrones clásicos", fontsize=14, y=1.02)

    for fila_idx, (nombre, tablero_inicial) in enumerate(patrones.items()):
        juego = GameOfLife(16, 16, initial_state=tablero_inicial)
        generacion_actual = 0

        for col_idx, gen_objetivo in enumerate(generaciones_a_mostrar):
            pasos_necesarios = gen_objetivo - generacion_actual
            if pasos_necesarios > 0:
                juego.run(pasos_necesarios)
                generacion_actual = gen_objetivo

            ax = ejes[fila_idx][col_idx]
            ax.imshow(juego.get_state(), cmap="binary", vmin=0, vmax=1)
            ax.axis("off")

            if fila_idx == 0:
                ax.set_title(f"Gen {gen_objetivo}", fontsize=9)

            if col_idx == 0:
                ax.set_ylabel(nombre, fontsize=10, rotation=0, labelpad=40, va="center")

    plt.tight_layout()
    plt.savefig("evolucion_patrones.png", dpi=150, bbox_inches="tight")
    print("Imagen guardada como evolucion_patrones.png")
    plt.show()


#menu

if __name__ == "__main__":
    print("=== Visualización - Juego de la Vida ===")
    print("1. Animación con grilla aleatoria")
    print("2. Animación de un patrón clásico")
    print("3. Evolución de los 3 patrones clásicos (imagen)")
    print()

    opcion = input("Elegí una opción (1-3): ").strip()

    if opcion == "1":
        tam = int(input("Tamaño de grilla (ej: 32, 64, 128, 512): ").strip())
        animar_juego(rows=tam, cols=tam, generaciones=200, intervalo_ms=80)

    elif opcion == "2":
        patron = input("¿Qué patrón? (glider / blinker / toad): ").strip().lower()
        animar_patron(patron, rows=32, cols=32, generaciones=40, intervalo_ms=300)

    elif opcion == "3":
        mostrar_evolucion_patrones()

    else:
        print("Opción no válida.")