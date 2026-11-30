"""
Problema 4 - Graficos
Teoria de Algoritmos - TP2

PLANTILLA: falta implementar.

Leer tiempos_todos.csv y generar en graficos/ el grafico comparativo de tiempos, con la
curva de valores medidos y la curva teorica de ajuste.
"""
import csv
import os
import re
import matplotlib.pyplot as plt

CARPETA = os.path.dirname(os.path.abspath(__file__))
RUTA_CSV = os.path.join(CARPETA, "resultados_comparativa.csv")
CARPETA_GRAFICOS = os.path.join(CARPETA, "graficos")


def extraer_beneficio(texto):
    """Extrae el valor numerico de beneficio incluso si el campo es una tupla con comas."""
    match = re.search(r"-?\d+(?:\.\d+)?", str(texto))
    if not match:
        raise ValueError(f"No se pudo leer el beneficio desde: {texto!r}")
    return float(match.group(0))


def leer_resultados(ruta):
    datos = {}
    with open(ruta, "r", newline="", encoding="utf-8") as arch:
        lector = csv.reader(arch)
        encabezado = next(lector, None)
        if not encabezado:
            return datos

        for fila in lector:
            if len(fila) < 7:
                continue

            n = int(fila[0].strip())
            algoritmo = fila[1].strip()
            beneficio = extraer_beneficio(",".join(fila[2:-4]))
            optimo = float(fila[-4].strip())
            tiempo = float(fila[-3].strip())
            cota_lp_str = fila[-2].strip()
            cota_mt_str = fila[-1].strip()

            cota_lp = float(cota_lp_str) if cota_lp_str else None
            cota_mt = float(cota_mt_str) if cota_mt_str else None

            datos.setdefault(algoritmo, []).append({
                "n": n,
                "beneficio": beneficio,
                "optimo": optimo,
                "tiempo": tiempo,
                "cota_lp": cota_lp,
                "cota_mt": cota_mt,
            })

    for algoritmo in datos:
        datos[algoritmo].sort(key=lambda r: r["n"])

    return datos


def graficar_tiempos(datos, salida):
    plt.figure(figsize=(10, 6))

    for algoritmo, filas in datos.items():
        ns = [r["n"] for r in filas]
        tiempos = [max(r["tiempo"], 1e-6) for r in filas]
        plt.plot(ns, tiempos, marker="o", linewidth=2, label=algoritmo)

    plt.yscale("log")
    plt.xlabel("Tamano de la instancia (n)")
    plt.ylabel("Tiempo de ejecucion (s, escala log)")
    plt.title("Tiempos de ejecucion por tamano de instancia")
    plt.grid(True, which="both", linestyle="--", alpha=0.4)
    plt.legend(loc="best")
    plt.tight_layout()
    plt.savefig(salida, dpi=300)
    plt.close()


def graficar_beneficios_y_cotas(datos, salida):
    referencia = None
    for filas in datos.values():
        if filas and filas[0]["cota_lp"] is not None:
            referencia = filas
            break

    plt.figure(figsize=(10, 6))

    if referencia is not None:
        ns_ref = [r["n"] for r in referencia]
        optimos = [r["optimo"] for r in referencia]
        cotas_lp = [r["cota_lp"] for r in referencia]
        cotas_mt = [r["cota_mt"] for r in referencia if r["cota_mt"] is not None]

        plt.plot(ns_ref, optimos, linestyle="-", marker="s", linewidth=2.2, color="black", label="Optimo (PD)")
        plt.plot(ns_ref, cotas_lp, linestyle="--", marker="^", linewidth=1.8, label="Cota LP")
        if len(cotas_mt) == len(ns_ref):
            plt.plot(ns_ref, cotas_mt, linestyle=":", marker="d", linewidth=1.8, label="Cota MT")

    aproximados = {"Greedy", "Aprox 1 (Sahni)", "Aprox 2 (FPTAS)", "Randomizado"}
    for algoritmo, filas in datos.items():
        if algoritmo not in aproximados:
            continue
        ns = [r["n"] for r in filas]
        beneficios = [r["beneficio"] for r in filas]
        plt.plot(ns, beneficios, marker="o", linewidth=1.8, label=algoritmo)

    plt.xlabel("Tamano de la instancia (n)")
    plt.ylabel("Beneficio / Cota")
    plt.title("Algoritmos aproximados vs. Optimo y Cotas LP / MT")
    plt.grid(True, linestyle="--", alpha=0.4)
    plt.legend(loc="best")
    plt.tight_layout()
    plt.savefig(salida, dpi=300)
    plt.close()


def main():
    if not os.path.isfile(RUTA_CSV):
        print("No se encontro el CSV en:", RUTA_CSV)
        return

    os.makedirs(CARPETA_GRAFICOS, exist_ok=True)
    datos = leer_resultados(RUTA_CSV)
    ruta_tiempos = os.path.join(CARPETA_GRAFICOS, "comparativa_tiempos.png")
    ruta_cotas = os.path.join(CARPETA_GRAFICOS, "comparativa_beneficios_cotas.png")

    graficar_tiempos(datos, ruta_tiempos)
    graficar_beneficios_y_cotas(datos, ruta_cotas)
    print("Graficos guardados en:", CARPETA_GRAFICOS)
    print(" -", ruta_tiempos)
    print(" -", ruta_cotas)


if __name__ == "__main__":
    main()
