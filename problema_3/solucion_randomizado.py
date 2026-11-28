"""
Problema 3 - Algoritmo randomizado
Teoria de Algoritmos - TP2

Algoritmo a usar (enunciado): un algoritmo randomizado de disenio propio que
resuelva la mochila en forma aproximada. El enunciado no fija cual.

Ejecutar en instancias de distintos tamanios y:
- indicar y justificar la complejidad temporal y espacial;
- explicar y fundamentar el uso del azar;
- comparar resultado y tiempo con Greedy (Ej 2 del TP1) y Programacion
  Dinamica (Ej 3A del TP1).

Algoritmo disenado (Monte Carlo):
- Intento 0: orden del greedy (beneficio/peso de mayor a menor), metiendo
  cada item que entra. Asegura no quedar nunca peor que el greedy.
- k intentos: mezclar los items en un orden al azar y meter cada item que entra.
- Devolver la mejor solucion encontrada.

Complejidad temporal: O(n log n + k*n)
Complejidad espacial: O(n)

"""


import csv
import os
import random
import sys
import time

K_POR_DEFECTO = 100


def llenar(orden, capacidad, items):
    """Recorre los items en el orden dado y mete cada uno que entra. O(n)."""
    libre = capacidad
    beneficio = 0
    indices = []
    for i in orden:
        peso_i, beneficio_i = items[i]
        if peso_i <= libre:
            indices.append(i)
            libre -= peso_i
            beneficio += beneficio_i
    return beneficio, indices, capacidad - libre


def mochila_randomizada(capacidad, items, k=K_POR_DEFECTO, semilla=None):
    """
    Parametros: capacidad (entero), items (lista de tuplas (peso, beneficio)).
    Opcionales: k (cantidad de intentos al azar), semilla (para repetir resultados).
    Devuelve (beneficio, indices, peso).
    """
    rng = random.Random(semilla)
    n = len(items)

    # Intento 0: orden del greedy, beneficio/peso de mayor a menor. O(n log n)
    orden = sorted(range(n), key=lambda i: items[i][1] / items[i][0], reverse=True)
    mejor = llenar(orden, capacidad, items)

    # k intentos con el orden al azar. O(k*n)
    orden = list(range(n))
    for _ in range(k):
        rng.shuffle(orden)                      # el azar: mezclar el orden, O(n)
        resultado = llenar(orden, capacidad, items)
        if resultado[0] > mejor[0]:             # quedarse con la mejor
            mejor = resultado

    return mejor


def leer_instancia(ruta):
    """Lee un archivo: primera linea la capacidad, despues 'peso,beneficio' por linea."""
    with open(ruta) as f:
        lineas = [linea.replace(",", " ").split() for linea in f if linea.strip()]
    capacidad = int(lineas[0][0])
    items = [(int(l[0]), int(l[1])) for l in lineas[1:]]
    return capacidad, items


def main():
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "casos"
    filas = []
    archivos = [a for a in os.listdir(carpeta) if a.endswith(".txt")]
    for nombre in sorted(archivos, key=lambda a: os.path.getsize(os.path.join(carpeta, a))):
        capacidad, items = leer_instancia(os.path.join(carpeta, nombre))
        inicio = time.perf_counter()
        beneficio, indices, peso = mochila_randomizada(capacidad, items, semilla=1)
        tiempo = time.perf_counter() - inicio
        filas.append({"archivo": nombre, "n": len(items), "capacidad": capacidad,
                      "beneficio": beneficio, "peso": peso, "tiempo_s": tiempo})
        print(f"{nombre}: n={len(items)} capacidad={capacidad} "
              f"beneficio={beneficio} peso={peso} tiempo={tiempo:.6f}s")

    with open("tiempos_randomizado.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(filas[0].keys()))
        writer.writeheader()
        writer.writerows(filas)
    print("Resultados guardados en tiempos_randomizado.csv")


if __name__ == "__main__":
    main()