from random import randint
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
