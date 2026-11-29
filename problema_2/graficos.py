"""
Problema 2 - Graficos
Teoria de Algoritmos - TP2

PLANTILLA: falta implementar.

Leer tiempos_fptas.csv y generar en graficos/ el grafico comparativo de tiempos, con la
curva de valores medidos y la curva teorica de ajuste.
"""

import os
import matplotlib.pyplot as plt

from solucion_fptas import leer_caso

NOMBRE_RESULTADOS = "resultados.csv"
CARPETA=os.path.dirname(os.path.abspath(__file__))

def guardar_grafico(nombre):
    carpeta = os.path.join(CARPETA, "graficos")
    os.makedirs(carpeta, exist_ok=True)
    plt.savefig(os.path.join(carpeta, nombre), dpi=150, bbox_inches="tight")
    plt.close()


def leer_resultados(ruta):
    # Lee resultados.csv. Devuelve:
    #   resultados[(n, eps)] = (beneficio, tiempo)
    #   tamanios : lista de n (sin repetir, en orden)
    #   epsilons : lista de eps (sin repetir, en orden)
    resultados = {}
    tamanios = []
    epsilons = []

    with open(ruta, "r") as arch:
        lineas = arch.readlines()

    for linea in lineas[1:]:                 # salteo el encabezado
        linea = linea.strip()
        if linea == "":
            continue
        partes = linea.split(",")
        n = int(partes[0])
        eps = float(partes[1])
        beneficio = int(partes[2])
        tiempo = float(partes[4])

        resultados[(n, eps)] = (beneficio, tiempo)
        if n not in tamanios:
            tamanios.append(n)
        if eps not in epsilons:
            epsilons.append(eps)

    return resultados, tamanios, epsilons

def mochila_optima(capacidad, items):
    # Optimo exacto por PD clasica por capacidad (solo el valor).
    # Reemplazar por la solucion del TP1 si se prefiere.
    mejor = []
    for c in range(capacidad + 1):
        mejor.append(0)

    for item in items:
        peso = item[0]
        beneficio = item[1]
        # de derecha a izquierda para no usar el mismo item dos veces
        for c in range(capacidad, peso - 1, -1):
            candidato = mejor[c - peso] + beneficio
            if candidato > mejor[c]:
                mejor[c] = candidato
    return mejor[capacidad]


def calcular_optimos(tamanios):
    # optimos[n] = beneficio optimo del caso de tamanio n
    optimos = {}
    for n in tamanios:
        r=os.path.join(CARPETA, "casos", "mochila" + str(n) + ".txt")
        capacidad, items = leer_caso(r)
        optimos[n] = mochila_optima(capacidad, items)
    return optimos


def verificar_garantia(resultados, tamanios, epsilons, optimos):
    # Chequea beneficio >= (1 - e) * optimo en todos los experimentos.
    for n in tamanios:
        for eps in epsilons:
            beneficio = resultados[(n, eps)][0]
            assert beneficio >= (1 - eps) * optimos[n] - 1e-9, \
                "Se viola la garantia en n=" + str(n) + ", e=" + str(eps)


def imprimir_tabla(resultados, tamanios, epsilons, optimos):
    print(f"{'n':>5} {'eps':>6} {'fptas':>8} {'optimo':>8} {'ratio':>7} {'tiempo(s)':>10}")
    for n in tamanios:
        for eps in epsilons:
            beneficio, tiempo = resultados[(n, eps)]
            optimo = optimos[n]
            if optimo > 0:
                ratio = beneficio / optimo
            else:
                ratio = 1
            print(f"{n:>5} {eps:>6.2f} {beneficio:>8} {optimo:>8} "
                  f"{ratio:>7.3f} {tiempo:>10.4f}")

def calcular_constante(resultados, tamanios, epsilons):
    # Ajuste por cuadrados minimos de T = c * n^3 / eps
    suma_tx = 0
    suma_xx = 0
    for n in tamanios:
        for eps in epsilons:
            x = (n ** 3) / eps
            tiempo = resultados[(n, eps)][1]
            suma_tx = suma_tx + tiempo * x
            suma_xx = suma_xx + x * x
    return suma_tx / suma_xx


def grafico_tiempo_vs_n(resultados, tamanios, epsilons):
    # Puntos medidos y curva teorica c * n^3 / eps, una por cada epsilon
    c = calcular_constante(resultados, tamanios, epsilons)
    print("Constante de ajuste c =", c)

    plt.figure()
    for eps in epsilons:
        medidos = []
        teoricos = []
        for n in tamanios:
            medidos.append(resultados[(n, eps)][1])
            teoricos.append(c * (n ** 3) / eps)

        puntos = plt.plot(tamanios, medidos, marker="o", linestyle="none",
                          label="medido, e = " + str(eps))
        # la curva teorica usa el mismo color que sus puntos
        plt.plot(tamanios, teoricos, linestyle="--", color=puntos[0].get_color())

    plt.xlabel("Cantidad de items (n)")
    plt.ylabel("Tiempo de ejecucion (s)")
    plt.title("Tiempo medido vs curva teorica c * n^3 / e")
    plt.legend()
    plt.grid(True)
    guardar_grafico("tiempo_vs_n.png")


def grafico_tiempo_vs_inverso_eps(resultados, tamanios, epsilons):
    # Una linea por cada n. Esperado: lineal en 1/e.
    inversos = []
    for eps in epsilons:
        inversos.append(1 / eps)

    plt.figure()
    for n in tamanios:
        tiempos = []
        for eps in epsilons:
            tiempos.append(resultados[(n, eps)][1])
        plt.plot(inversos, tiempos, marker="o", label="n = " + str(n))

    plt.xlabel("1 / e")
    plt.ylabel("Tiempo de ejecucion (s)")
    plt.title("FPTAS: tiempo vs 1/e")
    plt.legend()
    plt.grid(True)
    guardar_grafico("tiempo_vs_inverso_eps.png")


def grafico_calidad_vs_eps(resultados, tamanios, epsilons, optimos):
    # beneficio_fptas / optimo para cada epsilon. 
    # La recta punteada 1 - e es la garantia: ninguna curva puede quedar debajo.
    plt.figure()
    for n in tamanios:
        ratios = []
        for eps in epsilons:
            ratios.append(resultados[(n, eps)][0] / optimos[n])
        plt.plot(epsilons, ratios, marker="o", label="n = " + str(n))

    garantia = []
    for eps in epsilons:
        garantia.append(1 - eps)
    plt.plot(epsilons, garantia, "k--", label="garantia 1 - e")

    plt.xlabel("e")
    plt.ylabel("beneficio FPTAS / optimo")
    plt.title("FPTAS: calidad de la solucion")
    plt.legend()
    plt.grid(True)
    guardar_grafico("calidad_vs_eps.png")

def main():
    ruta = os.path.join(CARPETA, NOMBRE_RESULTADOS)
    if not os.path.isfile(ruta):
        print("No existe", ruta)
        print("Primero ejecuta: python solucion_fptas.py")
        return

    resultados, tamanios, epsilons = leer_resultados(ruta)
    optimos = calcular_optimos(tamanios)

    verificar_garantia(resultados, tamanios, epsilons, optimos)
    imprimir_tabla(resultados, tamanios, epsilons, optimos)

    grafico_tiempo_vs_n(resultados, tamanios, epsilons)
    grafico_tiempo_vs_inverso_eps(resultados, tamanios, epsilons)
    grafico_calidad_vs_eps(resultados, tamanios, epsilons, optimos)

if __name__ == "__main__":
    main()