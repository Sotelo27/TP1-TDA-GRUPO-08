# Problema 4 - Conclusiones

## 1. Sets de datos
Se usaron siete instancias comunes, de n = 10, 15, 20, 25, 50, 100 y 200 ítems, generadas con generar_casos.py con las mismas reglas del crear_mochila.py de la cátedra: pesos enteros aleatorios en [1, 200], beneficios enteros aleatorios en [1, 1000] y capacidad 50·n. Todos los algoritmos se ejecutaron sobre exactamente los mismos archivos (casos/mochila<n>.txt), de modo que los resultados y los tiempos son comparables.
Criterio de elección de los tamaños: los chicos (10 a 25) permiten ejecutar los algoritmos de costo exponencial, y los grandes (50, 100 y 200) permiten comparar los que escalan mejor (PD, programación lineal, greedy y aproximados).
Rango en que corre cada algoritmo:
- Fuerza bruta: hasta n = 20 (ya con n = 20 tarda 1,57 s; extrapolando, n = 25 tardaría cerca de un minuto).
- Backtracking: hasta n = 50 (con n = 50 tarda unos 6 s).
- Greedy, PD tradicional, programación lineal, Sahni, aproximado 2 y randomizado: en todos los tamaños, hasta n = 200.

Los topes de la fuerza bruta y del backtracking son límites fijados para esta comparación, no el punto exacto en que dejan de ser viables.
## 2. Tiempos de ejecución
Tiempos en segundos, de una sola ejecución por celda, sin contar la lectura del archivo. El guion (—) indica que el algoritmo no se ejecutó en ese tamaño, y «<0,0001» que el tiempo está por debajo de la resolución de 4 decimales mostrada (los valores exactos están en `resultados_comparativa.csv`). Aproximado 1 = Sahni con $k = 2$; aproximado 2 = FPTAS con $\varepsilon = 1/2$.

| n | Fuerza bruta | Backtracking | Greedy | PD | PL | Aprox. 1 (Sahni) | Aprox. 2 ($\varepsilon$ fijo) | Randomizado |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **10** | 0,0008 | <0,0001 | <0,0001 | 0,0007 | 0,0157 | 0,0001 | 0,0003 | 0,0003 |
| **15** | 0,0387 | 0,0001 | <0,0001 | 0,0020 | 0,0172 | 0,0003 | 0,0011 | 0,0004 |
| **20** | 1,6010 | 0,0015 | <0,0001 | 0,0031 | 0,0164 | 0,0005 | 0,0024 | 0,0006 |
| **25** | — | 0,0174 | <0,0001 | 0,0050 | 0,0179 | 0,0009 | 0,0042 | 0,0008 |
| **50** | — | 6,0504 | <0,0001 | 0,0203 | 0,0249 | 0,0054 | 0,0275 | 0,0011 |
| **100** | — | — | <0,0001 | 0,0834 | 0,0244 | 0,0375 | 0,2124 | 0,0022 |
| **200** | — | — | <0,0001 | 0,3562 | 0,0423 | 0,2874 | 1,7622 | 0,0044 |

![Comparación de tiempos de ejecución](graficos/comparativa_tiempos.png)

## 3. Análisis de los Resultados

### Tiempos y complejidad

Los tiempos medidos son consistentes con las complejidades teóricas:

- **Fuerza bruta:** pasa de 0,0008 s (n = 10) a 0,0387 s (n = 15) y a 1,6010 s (n = 20). Al sumar 5 ítems, el tiempo se multiplica por aproximadamente 48 y 41, respectivamente, coherente con el crecimiento exponencial de O(n · 2ⁿ).
- **Backtracking:** la poda lo hace unas 1000 veces más rápido que la fuerza bruta en n = 20 (0,0015 s contra 1,6010 s), pero sigue creciendo rápidamente: pasa de 0,0174 s en n = 25 a 6,0504 s en n = 50. Su tiempo depende de los datos y, en el peor caso, sigue siendo exponencial.
- **PD tradicional:** el tiempo se multiplica por aproximadamente 4 al duplicar n (0,0203 → 0,0834 → 0,3562 s), como se espera de O(n · W) con W = 50 · n, es decir, cuadrático en n.
- **Aproximado 2 (FPTAS):** se multiplica por aproximadamente 7,7 y 8,3 al duplicar n (0,0275 → 0,2124 → 1,7622 s), consistente con O(n³/ε). Como ε se mantiene fijo en 1/2, el crecimiento es cúbico respecto de n.
- **Aproximado 1 (Sahni, k = 2):** se multiplica por aproximadamente 6,9 y 7,7 al duplicar n (0,0054 → 0,0375 → 0,2874 s). Esto es consistente con la complejidad O(n³) calculada en el Problema 1, ya que para k = 2 el costo es O(nᵏ⁺¹).
- **Randomizado:** el tiempo se duplica aproximadamente al duplicar n (0,0011 → 0,0022 → 0,0044 s). En las instancias medidas muestra un comportamiento cercano al lineal, aunque su complejidad teórica es O(n log n + k · n), que para k fijo queda en O(n log n). El greedy queda por debajo de la resolución de la medición (<0,0001 s).

PD frente a los aproximados: Para los tamaños en los que se cuenta con mediciones de ambos algoritmos, el FPTAS es más lento que la PD desde n = 50 (en n = 200: 1,7622 s contra 0,3562 s). En cambio, Sahni es más rápido que la PD hasta n = 100 (0,0375 s contra 0,0834 s), mientras que en n = 200 ambos presentan tiempos del mismo orden (0,2874 s contra 0,3562 s). Esto se relaciona con las complejidades de los algoritmos y con los parámetros utilizados: la PD tiene costo O(n · W), que resulta cuadrático porque W = 50 · n, mientras que los aproximados considerados presentan crecimiento cúbico.

### Calidad de las soluciones

- **Algoritmos exactos:** fuerza bruta y backtracking coinciden con el óptimo en todos los tamaños en que se ejecutaron.
- **Aproximado 2:** con ε = 1/2 alcanzó el óptimo en las siete instancias, muy por encima de su garantía teórica (al menos el 50 % del óptimo).
- **Sahni:** con k = 2 alcanzó el óptimo en seis de las siete instancias, y en n = 200 quedó un 0,02 % por debajo (83330 contra 83347).
- **Greedy:** alcanzó el óptimo en n = 20, 25 y 50. En el resto perdió un 2,95 % (n = 10), un 1,03 % (n = 15), un 0,29 % (n = 100) y un 0,04 % (n = 200). En estas instancias se observa que el error relativo disminuye a medida que aumenta el tamaño.
- **Randomizado:** alcanzó el óptimo en n = 15, 20, 25 y 50. En n = 10, 100 y 200 coincidió con el greedy.

Todos los errores observados (≤ 3 %) quedan muy por debajo de las garantías de peor caso: 1/2 para el greedy complementado con el mejor elemento individual, 1 − ε para el FPTAS y k/(k + 1) para Sahni.

Cotas: En todos los casos se cumple óptimo ≤ Martello y Toth ≤ relajación lineal, y la cota de Martello y Toth es siempre igual o más ajustada. Por ejemplo, en n = 10 la relajación lineal supera al óptimo en un 4,9 % y Martello y Toth en un 2,0 %. Ambas se acercan al óptimo al crecer n (en n = 200 la diferencia es de un 0,04 %).

Su utilidad práctica es que permiten acotar cuánto puede alejarse una solución del óptimo sin necesidad de conocerlo. Por ejemplo, en n = 200, el greedy obtiene 83314 y la cota de Martello y Toth es 83378. Por lo tanto, el óptimo no puede superar ese último valor y la diferencia entre el greedy y el óptimo es, como máximo, de aproximadamente un 0,08 %. Esto resulta especialmente útil para los tamaños en los que los algoritmos exactos no llegan a ejecutarse.

Programación lineal: Los tiempos de PuLP/CBC se mantienen relativamente bajos: pasan de 0,0157 s en n = 10 a 0,0423 s en n = 200. El crecimiento no es uniforme; por ejemplo, entre n = 50 y n = 100 el tiempo prácticamente se mantiene (0,0249 → 0,0244 s), mientras que entre n = 100 y n = 200 aumenta aproximadamente 1,7 veces.

Esto se debe a que PuLP delega la resolución del modelo entero al solver CBC, cuyo tiempo depende de las características de cada instancia y de las decisiones de búsqueda y poda. Por lo tanto, no corresponde atribuirle directamente una complejidad polinomial simple a partir de estos resultados.

Limitaciones: Los resultados se obtuvieron a partir de una sola instancia aleatoria por tamaño y de una única medición por algoritmo, por lo que los tiempos del orden de los milisegundos pueden presentar variaciones. Además, las instancias aleatorias utilizadas pueden resultar favorables para los algoritmos aproximados y no necesariamente representan sus peores casos.