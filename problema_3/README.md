# Problema 3 - Mochila 0/1: Algoritmo randomizado

## Descripción del problema

Resuelve la mochila 0/1 en forma aproximada con un algoritmo randomizado propio y compara resultado y tiempo con Greedy (Ej 2 del TP1) y Programación Dinámica (Ej 3A del TP1).

El algoritmo es de tipo Monte Carlo: el primer intento recorre los elementos en el orden del Greedy (beneficio/peso de mayor a menor) y después realiza k = 100 intentos en los que los elementos se recorren en un orden al azar, metiendo cada uno que entra en la mochila. Devuelve la mejor solución encontrada.

- Complejidad temporal: O(n log n + k·n)
- Complejidad espacial: O(n)

## Requisitos

- Python 3
- matplotlib (`pip install matplotlib`), para los gráficos

## Estructura de archivos y carpetas

| Archivo / carpeta | Descripción |
|---|---|
| `casos/` | Archivos `mochila<n>.txt` con las instancias, generados por `generar_casos.py`. |
| `graficos/` | Gráficos `.png` generados por `graficos.py` y `comparar.py`. |
| `tp1/` | Código original del TP1 (`solucionG.py` y `solucion_pd1.py`), sin modificar, usado para la comparación. |
| `generar_casos.py` | Genera los casos con el formato de `crear_mochila.py` de la cátedra (primera línea: capacidad; siguientes: `peso,beneficio`). |
| `solucion_randomizado.py` | Algoritmo randomizado. Lee `casos/`, resuelve cada uno y guarda `tiempos_randomizado.csv`. |
| `graficos.py` | Lee `tiempos_randomizado.csv` y genera en `graficos/` el gráfico de tiempos medidos y la curva teórica de ajuste. |
| `comparar.py` | Ejecuta el randomizado, el Greedy y la PD del TP1 sobre los mismos casos, guarda `comparacion.csv` y genera `graficos/grafico_comparacion_greedy_pd.png`. |
| `tiempos_randomizado.csv` | Resultados y tiempos del algoritmo randomizado para cada set de datos. |
| `comparacion.csv` | Resultados y tiempos de los tres algoritmos para cada set de datos. |
| `informe.md` | Plantilla de esta sección del informe, para pasar a Google Docs. |

## Orden de ejecución

Parado en esta carpeta:

```
1. python generar_casos.py
2. python solucion_randomizado.py
3. python graficos.py
4. python comparar.py
```

El paso 4 tarda algunos segundos, porque ejecuta la Programación Dinámica del TP1.

## Sets de datos

Se generan casos con n = 10, 50, 100, 200, 500 y 1000 elementos, con pesos y beneficios enteros al azar entre 1 y 100, y capacidad igual a la mitad de la suma de los pesos. Además, `mochila3.txt` es un caso chico armado a mano en el que el Greedy no obtiene el óptimo (Greedy = 13, óptimo = 20).

## Nota sobre los datos

`generar_casos.py` usa una semilla fija, por lo que volver a ejecutarlo genera exactamente los mismos sets de datos. Los beneficios obtenidos también se repiten, porque `solucion_randomizado.py` usa una semilla fija para el azar. Los tiempos de ejecución sí pueden variar entre ejecuciones y entre computadoras.
