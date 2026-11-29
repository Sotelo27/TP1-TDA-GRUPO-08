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

## 3. Informe de resultados
**Tiempos y complejidad.** Los tiempos medidos son consistentes con las complejidades teóricas:
 
- **Fuerza bruta:** pasa de 0,0010 s (n = 10) a 0,0374 s (n = 15) y a 1,5743 s (n = 20); al sumar 5 ítems el tiempo se multiplica por ≈ 40, coherente con O(n·2ⁿ).
- **Backtracking:** la poda lo hace unas 1000 veces más rápido que la fuerza bruta en n = 20 (0,0015 s contra 1,5743 s), pero sigue creciendo rápido: de 0,0166 s en n = 25 a 5,99 s en n = 50. Su tiempo depende de los datos y en el peor caso sigue siendo exponencial.
- **PD tradicional:** el tiempo se multiplica por ≈ 4 al duplicar n (0,0197 → 0,0815 → 0,3339 s), como se espera de O(n·W) con W = 50·n, es decir, cuadrático en n.
- **Aproximado 2 (FPTAS):** se multiplica por ≈ 7,4 y ≈ 8,7 al duplicar n (0,0275 → 0,2047 → 1,7716 s), consistente con O(n³/ε).
- **Aproximado 1 (Sahni, k = 2):** se multiplica por ≈ 6,7 y ≈ 9,1 (0,0055 → 0,0367 → 0,3322 s), un crecimiento mayor que el de la PD (completar con la complejidad calculada en el Problema 1).
- **Randomizado:** el tiempo se duplica al duplicar n (0,0011 → 0,0022 → 0,0043 s), crecimiento lineal. El greedy queda por debajo de la resolución de la medición.
**PD frente a los aproximados.** Para n ≤ 25 el FPTAS es más rápido que la PD (por ejemplo, 0,0024 s contra 0,0030 s en n = 20), pero desde n = 50 la PD es más rápida y la diferencia crece (en n = 200: 0,33 s contra 1,77 s). Sahni es más rápido que la PD hasta n = 100 (0,0367 s contra 0,0815 s) y en n = 200 ya empatan (0,3322 s contra 0,3339 s), por lo que más allá la superaría. La razón es que en estas instancias la capacidad es chica (W = 50·n), y el costo de la PD, O(n·W), es cuadrático en n, mientras que el del FPTAS es cúbico. Los algoritmos aproximados de este tipo se vuelven ventajosos cuando la capacidad es muy grande respecto de n, donde la PD deja de ser viable. En cambio, el greedy y el randomizado sí son claramente más rápidos que la PD (en n = 200: 0,0043 s del randomizado contra 0,3339 s).
 
**Calidad de las soluciones.**
 
- Los algoritmos exactos (fuerza bruta y backtracking) coinciden con el óptimo en todos los tamaños en que se ejecutaron.
- El aproximado 2 con ε = 1/2 alcanzó el óptimo en las siete instancias, muy por encima de su garantía teórica (al menos el 50 % del óptimo).
- Sahni con k = 2 alcanzó el óptimo en seis de las siete instancias, y en n = 200 quedó un 0,02 % por debajo (83330 contra 83347).
- El greedy alcanzó el óptimo en n = 20, 25 y 50. En el resto perdió 2,95 % (n = 10), 1,03 % (n = 15), 0,29 % (n = 100) y 0,04 % (n = 200): el error relativo tiende a bajar al crecer n, porque el ítem que no entra pesa cada vez menos frente al total.
- El randomizado alcanzó el óptimo en n = 15, 20, 25 y 50, y coincidió con el greedy en n = 10 y n = 200 (completar n = 100).
Todos los errores observados (≤ 3 %) quedan muy por debajo de las garantías de peor caso (1/2 para el greedy con el mejor ítem individual, 1 − ε para el FPTAS y k/(k+1) para Sahni; confirmar este último con el Problema 1).
 
**Cotas.** En todos los casos se cumple óptimo ≤ Martello y Toth ≤ relajación lineal, y la cota de Martello y Toth es siempre igual o más ajustada. Por ejemplo, en n = 10 la relajación lineal supera al óptimo en un 4,9 % y Martello y Toth en un 2,0 %. Ambas se acercan al óptimo al crecer n (en n = 200 la diferencia es de un 0,04 %). Su utilidad práctica es que permiten acotar el error sin conocer el óptimo: en n = 200, el greedy (83314) está como mucho un 0,08 % por debajo del óptimo, porque este no puede superar 83378. Esto sirve justamente en los tamaños donde los algoritmos exactos no llegan.
 
**Programación lineal.** (Completar con los tiempos y el comentario de la programación lineal con PuLP/CBC.)
 
**Limitaciones.** Los resultados salen de una sola instancia aleatoria por tamaño y de una sola medición por celda, y los tiempos de milisegundos tienen ruido. Además, las instancias aleatorias suelen ser favorables para los algoritmos aproximados, por lo que estos resultados no reflejan sus peores casos.
