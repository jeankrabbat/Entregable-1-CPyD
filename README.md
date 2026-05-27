# Tarea 1 - Juego de la Vida de Conway
# Jean Carlo Rabbat

Juego de la Vida de Conway - Clase computacion parelela y distribuida

## Files

- `game_of_life.py` — Clase principal `GameOfLife` con los patrones clasicos
- `visualizacion.py` — Animaciones y visualización de patrones
- `benchmark.py` — Medición de rendimiento y graficas de complejidad

## Requisitos

Python 3.10 o superior y las siguientes librerías:

```
pip install numpy numba matplotlib
```

## Cómo ejecutar?

### Simulación y visualización

```
python visualizacion.py
```

Se abre un menu con 3 opciones:

```
1. Animación con grilla aleatoria
2. Animación de un patrón clásico
3. Evolución de los 3 patrones clásicos (imagen)
```

**Opción 1** : Va a pedir el tamaño de grilla (por ej: 32, 128, 512)

**Opción 2** : Pedirá el nombre del patrón (`glider`, `blinker` o `toad`)

**Opción 3** : Genera una imagen con la evolución de los 3 patrones clásicos y la guarda como `evolucion_patrones.png`.

### Benchmark de rendimiento

```
python benchmark.py
```

Corre el benchmark para grillas de 32×32 hasta 1024×1024 y genera dos gráficas:

- `benchmark_normal.png` — Tiempo vs número de celdas en escala normal
- `benchmark_loglog.png` — Los mismos datos en escala log-log


## 6.4 Análisis y discusión

### Resultados del benchmark

| Tamaño    | Celdas    | NumPy (s) | Numba (s) |
|-----------|-----------|-----------|-----------|
| 32x32     | 1,024     | 0.004622  | 0.000009  |
| 64x64     | 4,096     | 0.006554  | 0.000032  |
| 128x128   | 16,384    | 0.036373  | 0.000118  |
| 256x256   | 65,536    | 0.109684  | 0.000463  |
| 512x512   | 262,144   | 0.438589  | 0.001861  |
| 1024x1024 | 1,048,576 | 1.879360  | 0.012865  |

### Escalabilidad

Mirando los datos, cuando el número de celdas se multiplica por 4 (por ejemplo de 64x64 a 128x128), el tiempo de NumPy también se multiplica aproximadamente por 4. Eso indica que la implementación escala de forma **O(n)**, donde n es el número de celdas. Esto tiene sentido porque el algoritmo recorre cada celda exactamente una vez por iteración.

En la gráfica log-log se puede confirmar esto: la curva de NumPy sigue una línea recta con pendiente cercana a 1, lo que corresponde a complejidad lineal O(n).

### Comparación NumPy vs Numba

Numba es significativamente más rápido en todos los tamaños. En la grilla más grande (1024x1024), Numba tarda 0.012 segundos por iteración mientras que NumPy tarda 1.87 segundos, lo que representa una aceleración de aproximadamente **146 veces**.

La razón es que NumPy en este caso usa loops de Python internamente (la versión `_step_normal`), mientras que Numba compila el código directamente a instrucciones de máquina, eliminando el overhead de Python.

### Escalabilidad en memoria

Cada celda ocupa 1 byte. Una grilla de 1024x1024 ocupa aproximadamente 1 MB. El programa mantiene dos copias del tablero en memoria (el actual y el siguiente), por lo que el uso máximo es de 2 MB para la grilla más grande. Esto no representa un cuello de botella en hardware moderno.

### Limitaciones y cuellos de botella

- **NumPy con loops**: La versión `_step_normal` usa loops de Python que son lentos. Para grillas grandes (512x512 en adelante) el tiempo crece de forma notable.
- **Primera llamada de Numba**: La compilación inicial de Numba tarda varios segundos. Esto no afecta el rendimiento en uso normal, pero sí aparece si se mide sin el calentamiento previo.
- **Grillas muy grandes**: A partir de 2048x2048 el tiempo de NumPy se volvería impracticable para animaciones en tiempo real. Numba seguiría siendo viable.

### Conclusiones

La implementación logra complejidad O(n) en tiempo y memoria, lo cual es óptimo para este algoritmo ya que no es posible hacerlo mejor sin modificar las reglas. Numba demuestra ser una herramienta muy efectiva para acelerar loops en Python sin cambiar la lógica del programa.
