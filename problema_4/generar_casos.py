"""
Problema 4 - Generacion de casos de prueba
Teoria de Algoritmos - TP2

PLANTILLA: falta implementar.

Generar en casos/ los archivos mochila<n>.txt con el formato de crear_mochila.py
de la catedra (primera linea: capacidad; siguientes: peso,beneficio), y
justificar en el informe el criterio con que se eligieron los tamanios.
"""

from random import randint, seed
import os
CARPETA_CASOS = "casos"
def crear_mochila(n):
    nombre = os.path.join(CARPETA_CASOS, "mochila" + str(n) + ".txt")

    with open(nombre, "w") as arch:
        capacidad = n * 50
        arch.write(str(capacidad) + "\n")

        for i in range(n):
            peso = randint(1, 200)
            beneficio = randint(1, 1000)

            arch.write(str(peso) + "," + str(beneficio) + "\n")

TAMANIOS = [10, 15, 20, 25, 50, 100, 200]

def main():
    seed(0)      # asi los casos son siempre los mismos al volver a generarlos
    os.makedirs(CARPETA_CASOS, exist_ok=True)

    for n in TAMANIOS:
        crear_mochila(n)
        
main()
