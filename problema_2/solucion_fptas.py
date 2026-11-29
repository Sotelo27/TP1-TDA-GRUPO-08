"""
Problema 2 - Algoritmo arbitrariamente bueno
Teoria de Algoritmos - TP2

PLANTILLA: falta implementar.

Algoritmo a usar (enunciado): el algoritmo arbitrariamente bueno visto en clase
para la mochila, con epsilon (cota de distancia al optimo) parametrizable.

Ejecutar en instancias de distintos tamanios y con distintos valores de epsilon.
Por cada ejecucion indicar: resultado del algoritmo, resultado optimo (por algun
metodo del TP1), valor de epsilon y tiempo de ejecucion.
"""
import math
import os
import time

def sumar_lista(l):
    total = 0
    for x in l:
        total = total + x
    return total

def sumar_pesos(items, ind):
    total = 0
    for i in ind:
        total = total + items[i][0]
    return total


def sumar_b(items, ind):
    total = 0
    for i in ind:
        total = total + items[i][1]
    return total

def tabla(pesos, b, V_max):
    INF = float("inf")
    #    OPT(i, V) = min( OPT(i-1, V) , peso_i + OPT(i-1, V - beneficio_i) )
    OPT = [[INF] * (V_max + 1)]
    OPT[0][0] = 0
    n = len(pesos)
    for i in range(1, n + 1):
        peso_i = pesos[i - 1]
        beneficio_i = b[i - 1]
        fila=[]
        for V in range(V_max + 1):
            # opcion 1: no uso el item i
            mejor_valor = OPT[i - 1][V]
            # opcion 2: uso el item i (solo si V alcanza para pagar su beneficio)
            if V >= beneficio_i:
                con_item = peso_i + OPT[i - 1][V - beneficio_i]
                if con_item < mejor_valor:
                    mejor_valor = con_item
            fila.append(mejor_valor)
        OPT.append(fila)
    return OPT

def buscar_mejor_b(OPT, n, V_max, capacidad):
    mejor = 0
    for V in range(V_max + 1):
        if OPT[n][V] <= capacidad:
            mejor = V
    return mejor

def reconstruir_sol(OPT, b, mejor):
    n = len(b)
    elegidos = []
    V = mejor
    for i in range(n, 0, -1):
        if OPT[i][V] != OPT[i - 1][V]:
            elegidos.append(i - 1)
            V = V - b[i - 1]
    return elegidos

def reescalar_b(items,ind,b):
    reescalados = []
    for i in ind:
        beneficio = items[i][1]
        nuevo = math.ceil(beneficio / b)
        reescalados.append(nuevo)
    return reescalados

def obtener_pesos(items, ind):
    pesos = []
    for i in ind:
        pesos.append(items[i][0])
    return pesos

def descarto_items(items,capacidad):
    indices = []
    for i in range(len(items)):
        peso = items[i][0]
        if peso <= capacidad:
            indices.append(i)
    return indices

def maximo_b(items, ind):
    maximo = 0
    for i in ind:
        beneficio = items[i][1]
        if beneficio > maximo:
            maximo = beneficio
    return maximo

#Mochila resuelta por Programacion Dinamica :minimizar el peso para un beneficio fijo.
def pd_por_beneficio(pesos, b, capacidad):
    n = len(pesos)
    V_max = sumar_lista(b)

    OPT = tabla(pesos, b, V_max)
    mejor = buscar_mejor_b(OPT, n, V_max, capacidad)
    return reconstruir_sol(OPT, b, mejor)

def mochila_fptas(capacidad, items, epsilon):
    candidatos=descarto_items(items,capacidad)
    if len(candidatos) == 0:
        return 0, [], 0
    
    n = len(candidatos)
    v_maximo=maximo_b(items, candidatos)
    if v_maximo == 0:
        return 0, [], 0
    
    b = (epsilon / (2 * n))* v_maximo
    pesos = obtener_pesos(items, candidatos)
    b_reescalados = reescalar_b(items, candidatos, b)
    posiciones = pd_por_beneficio(pesos, b_reescalados, capacidad)
    indices = []
    for pos in posiciones:
        indices.append(candidatos[pos])

    indices.sort()
    beneficio = sumar_b(items, indices)
    peso = sumar_pesos(items, indices)
    return beneficio, peso

def leer_caso(r):
    archivo = open(r, "r")
    lineas = archivo.readlines()
    archivo.close()

    capacidad = 0
    items = []
    primera = True

    for linea in lineas:
        linea = linea.strip()
        if linea == "" or linea.startswith("#"):
            continue

        if primera:
            capacidad = int(linea)
            primera = False
        else:
            partes = linea.split(",")
            peso = int(partes[0])
            beneficio = int(partes[1])
            items.append((peso, beneficio))

    return capacidad, items
def guardar_resultados(filas, ruta):
    # Guarda las filas en un archivo CSV
    with open(ruta, "w") as arch:
        arch.write("n,eps,beneficio,peso,tiempo\n")
        for fila in filas:
            n, eps, beneficio, peso, tiempo = fila
            arch.write(str(n) + "," + str(eps) + "," + str(beneficio) + ","
                       + str(peso) + "," + str(tiempo) + "\n")


from generar_casos import TAMANIOS
EPSILONS = [1, 1 / 2, 1 / 4, 1 / 10]
NOMBRE_RESULTADOS = "resultados.csv"

def main():
    carpeta_script = os.path.dirname(os.path.abspath(__file__))
    carpeta_casos = os.path.join(carpeta_script, "casos")
    filas=[]
    for n in TAMANIOS:
        ruta = os.path.join(carpeta_casos, "mochila" + str(n) + ".txt")
        capacidad, items = leer_caso(ruta)
        for eps in EPSILONS:
            t0 = time.perf_counter()
            beneficio, peso=mochila_fptas(capacidad, items, eps)
            tiempo = time.perf_counter() - t0   
            assert peso <= capacidad
            filas.append((n, eps, beneficio, peso, tiempo))

    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), NOMBRE_RESULTADOS)
    guardar_resultados(filas, ruta)

main()