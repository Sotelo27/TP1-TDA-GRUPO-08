"""
Problema 3 - Comparacion con Greedy (Ej 2 del TP1) y Programacion Dinamica (Ej 3A del TP1)
Teoria de Algoritmos - TP2

Corre los tres algoritmos sobre los mismos casos de casos/, guarda comparacion.csv
y genera graficos/grafico_comparacion_greedy_pd.png.
El Greedy y la PD son el codigo ORIGINAL del TP1 del Grupo 08, copiado sin
modificar en la carpeta tp1/:
- tp1/solucionG.py     (Problema 2 del TP1): mochila_greedy(objetos, capacidad)
- tp1/solucion_pd1.py  (Problema 3 del TP1, planteo tradicional):
  mochila_dp_maximizar_beneficio(capacidad, items)
Los tiempos no incluyen la lectura del archivo (igual que en el TP1).

La PD solo se corre hasta MAX_N_PD items, porque su tabla ocupa n * capacidad
celdas y con instancias mas grandes el tiempo y la memoria se vuelven excesivos.

Uso:
    python3 comparar.py [carpeta_de_casos]     (por defecto: casos)
"""
import csv
import importlib.util
import os
import sys
import time
import types

from solucion_randomizado import leer_instancia, mochila_randomizada

MAX_N_PD = 1000
CARPETA_GRAFICOS = "graficos"
ARCHIVO_GRAFICO = os.path.join(CARPETA_GRAFICOS, "grafico_comparacion_greedy_pd.png")
CARPETA_TP1 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tp1")


def cargar_greedy_tp1():
    """
    solucionG.py llama a main() al final del archivo, sin el
    'if __name__ == "__main__":'. Si se lo importa normalmente, corre todo el
    Problema 2 del TP1. Por eso se lee el archivo y se ejecuta sin esa ultima
    llamada, para usar solo sus funciones. El codigo del TP1 no se modifica.
    """
    ruta = os.path.join(CARPETA_TP1, "solucionG.py")
    with open(ruta) as f:
        lineas = f.read().splitlines()
    codigo = "\n".join(l for l in lineas if l.strip() != "main()")
    modulo = types.ModuleType("solucionG")
    modulo.__file__ = ruta
    exec(compile(codigo, ruta, "exec"), modulo.__dict__)
    return modulo


def cargar_pd_tp1():
    """solucion_pd1.py tiene 'if __name__ == "__main__":', se importa normalmente."""
    ruta = os.path.join(CARPETA_TP1, "solucion_pd1.py")
    spec = importlib.util.spec_from_file_location("solucion_pd1", ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


solucionG = cargar_greedy_tp1()
solucion_pd1 = cargar_pd_tp1()


def greedy_tp1(capacidad, items):
    """Greedy del TP1 (Ej 2). Devuelve (beneficio, peso)."""
    return solucionG.mochila_greedy(items, capacidad)


def pd_tp1(capacidad, items):
    """PD tradicional del TP1 (Ej 3A). Devuelve (beneficio, peso)."""
    beneficio, _, peso = solucion_pd1.mochila_dp_maximizar_beneficio(capacidad, items)
    return beneficio, peso


def medir(funcion, *args, **kwargs):
    inicio = time.perf_counter()
    resultado = funcion(*args, **kwargs)
    return resultado, time.perf_counter() - inicio


def main():
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "casos"
    archivos = [a for a in os.listdir(carpeta) if a.endswith(".txt")]
    archivos.sort(key=lambda a: os.path.getsize(os.path.join(carpeta, a)))
    filas = []
    for nombre in archivos:
        capacidad, items = leer_instancia(os.path.join(carpeta, nombre))
        n = len(items)
        (b_rand, _, _), t_rand = medir(mochila_randomizada, capacidad, items, semilla=1)
        (b_greedy, _), t_greedy = medir(greedy_tp1, capacidad, items)
        if n <= MAX_N_PD:
            (b_pd, _), t_pd = medir(pd_tp1, capacidad, items)
        else:
            b_pd, t_pd = "", ""
        filas.append({"n": n, "randomizado": b_rand, "greedy": b_greedy, "pd": b_pd,
                      "tiempo_rand_s": t_rand, "tiempo_greedy_s": t_greedy, "tiempo_pd_s": t_pd})
        print(f"n={n}: rand={b_rand} greedy={b_greedy} pd={b_pd} | "
              f"t_rand={t_rand:.6f} t_greedy={t_greedy:.6f} t_pd={t_pd}")

    with open("comparacion.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(filas[0].keys()))
        writer.writeheader()
        writer.writerows(filas)
    print("Resultados guardados en comparacion.csv")
    graficar_comparacion("comparacion.csv")


def graficar_comparacion(ruta_csv):
    """
    Genera graficos/grafico_comparacion_greedy_pd.png con dos paneles:
    - izquierda: tiempo de ejecucion de cada algoritmo (eje y logaritmico,
      porque los tiempos difieren en varios ordenes de magnitud);
    - derecha: beneficio de randomizado y greedy como % del optimo (PD).
    Solo usa los casos donde se corrio la PD.
    """
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    with open(ruta_csv) as f:
        filas = [r for r in csv.DictReader(f) if r["pd"] != ""]
    filas.sort(key=lambda r: int(r["n"]))
    etiquetas = [r["n"] for r in filas]
    x = list(range(len(filas)))

    fig, (izq, der) = plt.subplots(1, 2, figsize=(12, 4.5))

    for columna, nombre, marca in [("tiempo_rand_s", "Randomizado", "o-"),
                                   ("tiempo_greedy_s", "Greedy (TP1)", "s-"),
                                   ("tiempo_pd_s", "PD (TP1)", "^-")]:
        izq.plot(x, [float(r[columna]) for r in filas], marca, label=nombre)
    izq.set_yscale("log")
    izq.set_xticks(x)
    izq.set_xticklabels(etiquetas)
    izq.set_xlabel("n (cantidad de items)")
    izq.set_ylabel("tiempo (segundos, escala logaritmica)")
    izq.set_title("Tiempo de ejecucion")
    izq.legend()
    izq.grid(alpha=0.3, which="both")

    for columna, nombre, marca in [("randomizado", "Randomizado", "o-"),
                                   ("greedy", "Greedy (TP1)", "s-")]:
        porcentaje = [100 * int(r[columna]) / int(r["pd"]) for r in filas]
        der.plot(x, porcentaje, marca, label=nombre)
    der.axhline(100, linestyle="--", color="gray", label="Optimo (PD)")
    der.set_xticks(x)
    der.set_xticklabels(etiquetas)
    der.set_xlabel("n (cantidad de items)")
    der.set_ylabel("beneficio (% del optimo)")
    der.set_title("Calidad de la solucion")
    der.legend(loc="lower right")
    der.grid(alpha=0.3)

    fig.suptitle("Problema 3 - Randomizado vs Greedy y PD del TP1")
    fig.tight_layout()
    os.makedirs(CARPETA_GRAFICOS, exist_ok=True)
    fig.savefig(ARCHIVO_GRAFICO, dpi=150)
    plt.close(fig)
    print(f"Grafico guardado en {ARCHIVO_GRAFICO}")


if __name__ == "__main__":
    main()