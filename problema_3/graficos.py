"""
Problema 3 - Graficos
Teoria de Algoritmos - TP2

Leer tiempos_randomizado.csv y generar en graficos/ el grafico comparativo de tiempos, con la
curva de valores medidos y la curva teorica de ajuste.

Curva teorica: T(n) = a * (n log n + k*n), segun la complejidad O(n log n + k*n).
La constante a se ajusta por minimos cuadrados: es el valor que deja la curva
teorica lo mas cerca posible de los tiempos medidos.

Uso:
    python3 graficos.py
Necesita matplotlib (pip install matplotlib).
"""
import csv
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from solucion_randomizado import K_POR_DEFECTO

ARCHIVO_CSV = "tiempos_randomizado.csv"
CARPETA_GRAFICOS = "graficos"
ARCHIVO_GRAFICO = os.path.join(CARPETA_GRAFICOS, "tiempos_randomizado.png")


def forma_teorica(n, k):
    """Forma de la complejidad: n log n + k*n."""
    return n * math.log2(n) + k * n if n > 1 else k * n


def leer_tiempos(ruta):
    """Devuelve las listas de n y de tiempos, ordenadas por n."""
    with open(ruta) as f:
        filas = sorted(csv.DictReader(f), key=lambda fila: int(fila["n"]))
    ns = [int(fila["n"]) for fila in filas]
    tiempos = [float(fila["tiempo_s"]) for fila in filas]
    return ns, tiempos


def ajustar_constante(ns, tiempos, k):
    """Minimos cuadrados para T = a*g(n): a = suma(g*t) / suma(g*g)."""
    g = [forma_teorica(n, k) for n in ns]
    return sum(gi * ti for gi, ti in zip(g, tiempos)) / sum(gi * gi for gi in g)


def main():
    k = K_POR_DEFECTO
    ns, tiempos = leer_tiempos(ARCHIVO_CSV)
    a = ajustar_constante(ns, tiempos, k)

    # Curva teorica con muchos puntos para que se vea suave
    paso = max(1, (max(ns) - min(ns)) // 200)
    n_curva = list(range(max(2, min(ns)), max(ns) + 1, paso))
    t_curva = [a * forma_teorica(n, k) for n in n_curva]

    os.makedirs(CARPETA_GRAFICOS, exist_ok=True)
    plt.figure(figsize=(7, 4.5))
    plt.plot(ns, tiempos, "o-", label="tiempo medido")
    plt.plot(n_curva, t_curva, "--", label="curva teórica: a·(n log n + k·n)")
    plt.xlabel("n (cantidad de items)")
    plt.ylabel("tiempo (segundos)")
    plt.title(f"Problema 3 - Mochila randomizada (k = {k})")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(ARCHIVO_GRAFICO, dpi=150)
    plt.close()
    print(f"Constante ajustada a = {a:.3e}")
    print(f"Grafico guardado en {ARCHIVO_GRAFICO}")


if __name__ == "__main__":
    main()