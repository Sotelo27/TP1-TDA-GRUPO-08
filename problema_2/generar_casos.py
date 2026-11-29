"""
Problema 2 - Generacion de casos de prueba
Teoria de Algoritmos - TP2

PLANTILLA: falta implementar.

Generar en casos/ los archivos mochila<n>.txt con el formato de crear_mochila.py
de la catedra (primera linea: capacidad; siguientes: peso,beneficio), y
justificar en el informe el criterio con que se eligieron los tamanios.
"""
import os
import random

from crear_mochila import crear_mochila, CARPETA_CASOS

TAMANIOS = [10, 20, 40, 60, 80, 100]

def main():
    random.seed(0)      # opcional: asi siempre salen los mismos casos
    os.makedirs(CARPETA_CASOS, exist_ok=True)

    for n in TAMANIOS:
        crear_mochila(n)
        
main()
