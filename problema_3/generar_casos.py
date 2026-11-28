"""
Problema 3 - Generacion de casos de prueba
Teoria de Algoritmos - TP2

Generar en casos/ los archivos mochila<n>.txt con el formato de crear_mochila.py
de la catedra (primera linea: capacidad; siguientes: peso,beneficio), y
justificar en el informe el criterio con que se eligieron los tamanios.

Criterios:
- Tamanios n = 10, 50, 100, 200, 500, 1000, 2000: van de muy chico a grande para
  ver como crece el tiempo y tener puntos repartidos en el grafico. El maximo es
  2000 porque la Programacion Dinamica, con la que hay que comparar, es O(n*W)
  y con instancias mas grandes tarda demasiado.
- Pesos y beneficios enteros al azar entre 1 y 100, todos igual de probables:
  instancias "comunes", que no favorecen a ningun algoritmo.
- Capacidad = la mitad de la suma de los pesos: entra mas o menos la mitad de
  los items, asi el problema no es trivial (ni entra todo ni no entra nada).
- Semilla fija (igual a n): al volver a correr el programa se generan
  exactamente los mismos archivos, y los experimentos se pueden repetir.
- mochila3.txt: caso chico armado a mano donde el greedy falla
  (greedy = 13, optimo = 20). Sirve para el seguimiento.

Uso:
    python3 generar_casos.py
"""
import os
import random

CARPETA_CASOS = "casos"
TAMANIOS = [10, 50, 100, 200, 500, 1000]
MIN_VALOR = 1
MAX_VALOR = 100


def escribir_caso(ruta, capacidad, items):
    """Primera linea: capacidad; siguientes: peso,beneficio."""
    with open(ruta, "w") as f:
        f.write(f"{capacidad}\n")
        for peso, beneficio in items:
            f.write(f"{peso},{beneficio}\n")


def generar_caso(n):
    rng = random.Random(n)  # semilla fija para poder repetir
    items = [(rng.randint(MIN_VALOR, MAX_VALOR), rng.randint(MIN_VALOR, MAX_VALOR))
             for _ in range(n)]
    capacidad = sum(peso for peso, _ in items) // 2
    return capacidad, items


def main():
    os.makedirs(CARPETA_CASOS, exist_ok=True)
    for n in TAMANIOS:
        capacidad, items = generar_caso(n)
        escribir_caso(os.path.join(CARPETA_CASOS, f"mochila{n}.txt"), capacidad, items)

    # Caso chico donde el greedy falla (greedy = 13, optimo = 20)
    escribir_caso(os.path.join(CARPETA_CASOS, "mochila3.txt"), 10, [(6, 13), (5, 10), (5, 10)])

    print(f"Casos generados en {CARPETA_CASOS}/")


if __name__ == "__main__":
    main()