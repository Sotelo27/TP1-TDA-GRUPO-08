"""
Problema 4 - Conclusiones
Teoria de Algoritmos - TP2

PLANTILLA: falta implementar.

Comparar, en los rangos en que sea posible y sobre los mismos problemas, los
tiempos de los algoritmos de los TPs 1 y 2:
- Fuerza bruta
- Backtracking
- Greedy (aproximado)
- Programacion dinamica (tradicional)
- Programacion lineal
- Algoritmo aproximado 1 (Sahni, Problema 1)
- Algoritmo aproximado 2 (Problema 2, con un epsilon fijo)
- Algoritmo randomizado propio (Problema 3)

Para los aproximados indicar tambien las cotas de la relajacion lineal y de
Martello y Toth, y analizar los resultados.
"""
"""
Problema 4 - Conclusiones
Teoria de Algoritmos - TP2

Compara, sobre las mismas instancias, los tiempos de los algoritmos de los
TPs 1 y 2, y las cotas de los aproximados.
"""
import sys
import importlib.util
import math
import os
import random
import time
from generar_casos import TAMANIOS
CARPETA = os.path.dirname(os.path.abspath(__file__))
LIMITE_SEGUNDOS = 30          # si un algoritmo lo supera, no se prueba con n mayores
NOMBRE_RESULTADOS = "resultados_comparativa.csv"
def cargar(nombre, *partes_ruta):
    """Carga un archivo .py por su ruta. Devuelve None si no se puede."""
    ruta = os.path.join(CARPETA, *partes_ruta)
    if not os.path.isfile(ruta):
        print("No se encontro", ruta)
        return None
    try:
        spec = importlib.util.spec_from_file_location(nombre, ruta)
        modulo = importlib.util.module_from_spec(spec)
        sys.modules[nombre] = modulo
        spec.loader.exec_module(modulo)
        return modulo
    except Exception as error:
        sys.modules.pop(nombre, None)
        print("No se pudo cargar", nombre, ":", error)
        return None


# TP1 (copiados dentro de problema_4/tp1)
fb = cargar("fuerza_bruta", "algoritmos", "fuerza_bruta.py")
bt = cargar("backtracking", "algoritmos", "backtraking.py")
gr = cargar("greedy", "algoritmos", "greedy.py")
pd = cargar("pd_tradicional", "algoritmos", "pd.py")
pl = cargar("pulp_pl", "algoritmos", "programacion_lineal.py")

# TP2 (carpetas vecinas)
fptas = cargar("fptas", "..", "problema_2", "solucion_fptas.py")
utilidades = cargar("utilidades", "..", "problema_1", "utilidades.py")
cotas = cargar("cotas", "..", "problema_1", "cotas.py")
sahni = cargar("sahni", "..", "problema_1", "solucion_sahni.py")
rand = cargar("randomizado", "..", "problema_3", "solucion_randomizado.py")

def leer_caso(n):
    ruta = os.path.join(CARPETA, "casos", "mochila" + str(n) + ".txt")
    if not os.path.isfile(ruta):
        print("Falta", ruta, "- corre generar_casos.py primero")
        return None

    with open(ruta, "r") as arch:
        lineas = arch.readlines()

    capacidad = int(lineas[0])
    items = []
    for linea in lineas[1:]:
        linea = linea.strip()
        if linea == "":
            continue
        partes = linea.split(",")
        items.append((int(partes[0]), int(partes[1])))
    return capacidad, items

def alg_fuerza_bruta(capacidad, items):
    if fb is None:
        raise NotImplementedError
    return fb.fuerza_bruta(capacidad, items)[0]


def alg_backtracking(capacidad, items):
    if bt is None:
        raise NotImplementedError
    return bt.mochila_backtracking(capacidad, items)[0]


def alg_greedy(capacidad, items):
    if gr is None:
        raise NotImplementedError
    # ojo: el greedy recibe (objetos, capacidad), al reves que los demas
    return gr.greedy(items, capacidad)[0]


def alg_pd_tradicional(capacidad, items):
    if pd is None:
        raise NotImplementedError
    return pd.mochila_dp_maximizar_beneficio(capacidad, items)[0]

def alg_programacion_lineal(capacidad, items):
    if pl is None:
        raise NotImplementedError
    return pl.mochila_pulp(capacidad, items)[0]

def alg_fptas(capacidad, items):
    if fptas is None:
        raise NotImplementedError
    return fptas.mochila_fptas(capacidad, items, epsilon=1/2)[0]


def alg_aprox_sahni(capacidad, items):
    if sahni is None:
        raise NotImplementedError
    return sahni.mochila_sahni(capacidad, items, k=2)[0]

def alg_randomizado(capacidad, items):
    if rand is None:
        raise NotImplementedError
    return rand.mochila_randomizada(capacidad, items, semilla=1)[0]

# (nombre, funcion, n maximo, es aproximado)
ALGORITMOS = [
    ("Fuerza bruta",        alg_fuerza_bruta,        20,     False),
    ("Backtracking",        alg_backtracking,        50,  False),
    ("Greedy",              alg_greedy,              10**9,  True),
    ("PD tradicional",      alg_pd_tradicional,      10**9,  False),
    ("Programacion lineal", alg_programacion_lineal, 10**9,  False),
    ("Aprox 1 (Sahni)",     alg_aprox_sahni,         10**9,  True),
    ("Aprox 2 (FPTAS)",     alg_fptas,               10**9,  True),
    ("Randomizado",         alg_randomizado,         10**9,  True),
]

def razon(item):
    # beneficio por unidad de peso
    return item[1] / item[0]


def calcular_cotas(capacidad, items):
    """
    Devuelve (cota_lp, cota_mt).
    Se ordenan los items por razon beneficio/peso, de mayor a menor, y se
    busca el item critico s: el primero que ya no entra.
    """
    ordenados = sorted(items, key=razon, reverse=True)
    n = len(ordenados)

    peso_acum = 0
    benef_acum = 0
    s = -1
    for j in range(n):
        peso_j = ordenados[j][0]
        beneficio_j = ordenados[j][1]
        if peso_acum + peso_j > capacidad:
            s = j
            break
        peso_acum = peso_acum + peso_j
        benef_acum = benef_acum + beneficio_j

    if s == -1:                          # entran todos: el optimo es la suma
        return benef_acum, benef_acum

    capacidad_restante = capacidad - peso_acum
    peso_s = ordenados[s][0]
    benef_s = ordenados[s][1]

    # relajacion lineal: se mete la fraccion del item critico que entra
    cota_lp = benef_acum + capacidad_restante * benef_s / peso_s

    # Martello y Toth: dos casos y se toma el mayor
    caso_a = benef_acum                  # el item critico NO se usa
    if s + 1 < n:
        benef_sig = ordenados[s + 1][1]
        peso_sig = ordenados[s + 1][0]
        caso_a = benef_acum + math.floor(capacidad_restante * benef_sig / peso_sig)

    caso_b = benef_acum                  # el item critico SI se usa
    if s - 1 >= 0:
        benef_ant = ordenados[s - 1][1]
        peso_ant = ordenados[s - 1][0]
        caso_b = benef_acum + math.floor(
            benef_s - (peso_s - capacidad_restante) * benef_ant / peso_ant)

    cota_mt = max(caso_a, caso_b)
    return cota_lp, cota_mt

def guardar_resultados(filas, ruta):
    with open(ruta, "w") as arch:
        arch.write("n,algoritmo,beneficio,optimo,tiempo,cota_lp,cota_mt\n")
        for fila in filas:
            partes = []
            for dato in fila:
                partes.append(str(dato))
            arch.write(",".join(partes) + "\n")


def main():
    # calentamiento de PuLP (su primera resolucion es mas lenta); no se mide
    try:
        alg_programacion_lineal(50, [(10, 60), (20, 100), (30, 120)])
    except (NotImplementedError, TypeError):
        pass

    filas = []
    superaron_limite = []
    no_disponibles = []

    for n in TAMANIOS:
        capacidad, items = leer_caso(n)
        optimo = alg_pd_tradicional(capacidad, items)
        cota_lp, cota_mt = calcular_cotas(capacidad, items)
        print("n =", n, "| optimo =", optimo,
              "| cota LP =", round(cota_lp, 1), "| cota MT =", cota_mt)

        for nombre, funcion, n_max, es_aprox in ALGORITMOS:
            if n > n_max or nombre in superaron_limite or nombre in no_disponibles:
                continue

            t0 = time.perf_counter()
            try:
                beneficio = funcion(capacidad, items)
            except NotImplementedError:
                print("   pendiente de conectar:", nombre)
                no_disponibles.append(nombre)
                continue
            tiempo = time.perf_counter() - t0

            if tiempo > LIMITE_SEGUNDOS:
                superaron_limite.append(nombre)

            if es_aprox:
                lp = cota_lp
                mt = cota_mt
            else:
                lp = ""
                mt = ""
            filas.append((n, nombre, beneficio, optimo, tiempo, lp, mt))
            print("   ", nombre, "| beneficio =", beneficio, "| tiempo =", round(tiempo, 4))

    guardar_resultados(filas, os.path.join(CARPETA, NOMBRE_RESULTADOS))
    print("\nResultados guardados en", NOMBRE_RESULTADOS)


if __name__ == "__main__":
    main()