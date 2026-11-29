# Problema 3 - Algoritmo randomizado

## 1. Supuestos

- Se trata de la mochila 0/1: cada objeto se lleva entero o no se lleva.
- Los pesos, los valores y la capacidad W son números enteros positivos.
- El algoritmo es aproximado: no garantiza encontrar la solución óptima. Cuantas más repeticiones (k), más probable es encontrar una buena solución.
- La cantidad de repeticiones k se fija de antemano (k = 100).
- Los números al azar se obtienen con un generador pseudoaleatorio con semilla, para poder repetir los experimentos y obtener los mismos resultados.
- Al mezclar, todos los órdenes posibles de los objetos tienen la misma probabilidad.

## 2. Diseño

### 2.a Pseudocódigo

```
mochila_randomizada(objetos, W, k, semilla):
    rng = generador_pseudoaleatorio(semilla)

    # (A) Intento 0: greedy (orden por valor/peso, de mayor a menor)
    orden = ordenar(objetos por valor/peso, de mayor a menor)
    mejor_sol, mejor_valor = llenar(orden, W)

    repetir k veces:
        orden = mezclar_al_azar(objetos, rng)
        sol, valor = llenar(orden, W)
        si valor > mejor_valor:
            mejor_sol = sol
            mejor_valor = valor

    devolver mejor_sol, mejor_valor

llenar(orden, W):
    cap = W ; valor = 0 ; sol = lista vacía
    para cada objeto o en orden:
        si peso(o) <= cap:
            agregar o a sol
            cap = cap - peso(o)
            valor = valor + valor(o)
    devolver sol, valor
```

### 2.b Estructuras de datos

- **objetos:** lista con el peso y el valor de cada objeto (tamaño n).
- **orden:** lista con los objetos en el orden del intento actual, ya sea el del greedy o uno mezclado al azar (tamaño n).
- **sol:** lista con los objetos elegidos en el intento actual (tamaño máximo n).
- **mejor_sol:** lista con la mejor solución encontrada hasta el momento (tamaño máximo n).
- **cap, valor, mejor_valor:** números para la capacidad libre, el valor del intento actual y el mejor valor encontrado.
- **rng:** generador de números pseudoaleatorios con semilla.

## 3. Seguimiento

Se usa el caso reducido `mochila3.txt`, con capacidad 10 y 3 items:

| Item | Peso | Beneficio | Beneficio/peso |
|---|---|---|---|
| 0 | 6 | 13 | 2,17 |
| 1 | 5 | 10 | 2,00 |
| 2 | 5 | 10 | 2,00 |

El óptimo es llevar los items 1 y 2, con beneficio 20 y peso 10.

**Intento 0 (orden del greedy).** Se ordenan los items por beneficio/peso de mayor a menor: 0, 1, 2.

- Item 0 (peso 6): entra. Libre: 10 − 6 = 4. Beneficio: 13.
- Item 1 (peso 5): no entra (5 > 4).
- Item 2 (peso 5): no entra (5 > 4).

Resultado: items [0], beneficio 13, peso 6. Es la mejor solución hasta el momento.

**Intentos al azar (semilla = 1).** Se muestran los primeros 6 de los k = 100:

| Intento | Orden al azar | Items elegidos | Beneficio | Peso | ¿Mejora? | Mejor hasta ahora |
|---|---|---|---|---|---|---|
| 1 | 1, 2, 0 | [1, 2] | 20 | 10 | sí | 20 |
| 2 | 0, 1, 2 | [0] | 13 | 6 | no | 20 |
| 3 | 0, 2, 1 | [0] | 13 | 6 | no | 20 |
| 4 | 0, 1, 2 | [0] | 13 | 6 | no | 20 |
| 5 | 1, 2, 0 | [1, 2] | 20 | 10 | no (igual) | 20 |
| 6 | 0, 1, 2 | [0] | 13 | 6 | no | 20 |

Detalle del intento 1, con orden 1, 2, 0:

- Item 1 (peso 5): entra. Libre: 10 − 5 = 5. Beneficio: 10.
- Item 2 (peso 5): entra. Libre: 5 − 5 = 0. Beneficio: 20.
- Item 0 (peso 6): no entra (6 > 0).

Como 20 > 13, pasa a ser la mejor solución.

Los intentos restantes no superan el beneficio 20. Resultado final: items [1, 2], beneficio 20, peso 10, que coincide con el óptimo. El greedy, en cambio, obtiene 13.

El seguimiento muestra el uso del azar: cuando el item 0 queda primero, el resultado es 13, igual que el greedy. Cuando queda después de los items 1 y 2, ya no entra y se obtiene el óptimo.

## 4. Complejidad temporal

**O(n log n + k·n)**

- Intento 0: ordenar los objetos por valor/peso cuesta O(n log n), y llenar la mochila O(n).
- Cada uno de los k intentos: mezclar los objetos cuesta O(n), porque se recorre la lista una vez. Llenar la mochila cuesta O(n), porque cada objeto se mira una vez con operaciones de costo constante (comparar, sumar, restar). Comparar con la mejor solución cuesta O(1), salvo cuando hay que copiar la solución, que cuesta O(n). En total, cada intento cuesta O(n).
- Total: O(n log n) + k · O(n) = O(n log n + k·n). Para un k fijo, el término k·n crece linealmente con n.

### Complejidad espacial

**O(n)**

- Se guardan las listas objetos, orden, sol y mejor_sol, de tamaño máximo n cada una, y algunas variables numéricas.
- No se guardan las k soluciones, solo la mejor encontrada. Por lo tanto, la memoria usada crece linealmente con n.

### Uso del azar

El azar se usa en el orden en que se recorren los objetos. En cada intento se mezclan al azar y se mete cada objeto que todavía entra.

Fundamento: el greedy toma siempre las mismas decisiones, porque recorre los objetos siempre en el mismo orden (por valor/peso). Por eso, con ciertas entradas falla siempre de la misma forma. Por ejemplo, con una mochila de 10 kg y los objetos A (6 kg, 13), B (5 kg, 10) y C (5 kg, 10), el greedy mete A primero y después no entra nada más: obtiene 13, cuando el óptimo es B + C = 20. Como se vio en clase, el azar se usa en los casos en que un algoritmo determinístico fallaría o sería menos eficiente.

La idea se basa en el QuickSort randomizado visto en clase: en lugar de una decisión fija (allí, el pivote; aquí, el orden), se toma una decisión al azar, de modo que ninguna entrada sea mala para todas las ejecuciones. En el ejemplo, de los 6 órdenes posibles, 4 obtienen 20 (probabilidad 2/3). La cantidad esperada de intentos hasta encontrarlo es 1/p = 1,5.

Como un solo intento puede dar un mal resultado, el procedimiento se repite k veces y se conserva la mejor solución, como en el algoritmo de Karger. El primer intento usa el orden del greedy, para que el resultado final nunca sea peor que el del greedy.

El algoritmo es de tipo Monte Carlo: su tiempo de ejecución es acotado (siempre realiza k intentos), pero la respuesta puede no ser la óptima.

## 5. Sets de datos

Los casos se generan con `generar_casos.py` en la carpeta `casos/`, con el formato de `crear_mochila.py` de la cátedra (primera línea: capacidad; siguientes: `peso,beneficio`).

| Archivo | Cantidad de items (n) | Capacidad |
|---|---|---|
| mochila3.txt | 3 | 10 |
| mochila10.txt | 10 | 275 |
| mochila50.txt | 50 | 1313 |
| mochila100.txt | 100 | 2373 |
| mochila200.txt | 200 | 5019 |
| mochila500.txt | 500 | 12502 |
| mochila1000.txt | 1000 | 25673 |

Criterios con que se tomaron:

- **Tamaños de 10 a 1000 items:** van de muy chico a grande, para observar cómo crece el tiempo de ejecución y tener puntos repartidos en el gráfico. El máximo es 1000 porque la Programación Dinámica, con la que se compara, tiene complejidad O(n·W), y con instancias más grandes su tiempo de ejecución se vuelve excesivo.
- **Pesos y beneficios enteros al azar entre 1 y 100,** todos con la misma probabilidad: son instancias generales, que no favorecen a ningún algoritmo en particular.
- **Capacidad igual a la mitad de la suma de los pesos:** entra aproximadamente la mitad de los items, así el problema no es trivial (ni entran todos ni no entra ninguno).
- **Semilla fija (igual a n):** al volver a ejecutar el generador se obtienen exactamente los mismos archivos, de modo que los experimentos son reproducibles.
- **mochila3.txt:** caso reducido armado a mano en el que el greedy no obtiene el óptimo (greedy = 13, óptimo = 20). Se usa para el seguimiento y para mostrar el efecto del azar.

## 6. Tiempos de ejecución

Tiempos medidos con k = 100 y semilla = 1 (`tiempos_randomizado.csv`):

| Archivo | n | Capacidad | Beneficio obtenido | Tiempo (s) |
|---|---|---|---|---|
| mochila3.txt | 3 | 10 | 20 | 0,000109 |
| mochila10.txt | 10 | 275 | 310 | 0,000235 |
| mochila50.txt | 50 | 1313 | 1962 | 0,000921 |
| mochila100.txt | 100 | 2373 | 4539 | 0,001765 |
| mochila200.txt | 200 | 5019 | 8177 | 0,003483 |
| mochila500.txt | 500 | 12502 | 21179 | 0,010518 |
| mochila1000.txt | 1000 | 25673 | 40615 | 0,020193 |

![Tiempos medidos y curva teórica](graficos/tiempos_randomizado.png)

El gráfico compara los tiempos medidos con la curva teórica de ajuste T(n) = a·(n log n + k·n), donde la constante a se obtuvo por mínimos cuadrados. Los tiempos medidos se ajustan a la curva teórica. El crecimiento es prácticamente lineal en n: al duplicar la cantidad de items, el tiempo se duplica aproximadamente (0,0105 s con 500 items y 0,0202 s con 1000). Esto se corresponde con la complejidad temporal calculada, O(n log n + k·n), ya que para k = 100 el término k·n predomina sobre n log n.

## 7. Informe de resultados

### Comparación de resultado y tiempo contra Greedy y Programación Dinámica

Se ejecutaron los tres algoritmos sobre los mismos casos de prueba mediante el script `comparar.py`. Para el Greedy y la PD se usó el código original del TP1 (`solucionG.py` y `solucion_pd1.py`). Los tiempos no incluyen la lectura de los archivos.

| n | Randomizado | Greedy (TP1) | PD (TP1) | Tiempo rand. (s) | Tiempo Greedy (s) | Tiempo PD (s) |
|---|---|---|---|---|---|---|
| 3 | 20 | 13 | 20 | 0,000109 | 0,000005 | 0,000014 |
| 10 | 310 | 299 | 310 | 0,000233 | 0,000005 | 0,000210 |
| 50 | 1962 | 1962 | 1962 | 0,000908 | 0,000011 | 0,006303 |
| 100 | 4539 | 4539 | 4543 | 0,001759 | 0,000019 | 0,023544 |
| 200 | 8177 | 8177 | 8180 | 0,003521 | 0,000036 | 0,100436 |
| 500 | 21179 | 21179 | 21182 | 0,010643 | 0,000104 | 0,667048 |
| 1000 | 40615 | 40615 | 40617 | 0,020222 | 0,000205 | 2,831003 |

![Comparación con Greedy y PD](graficos/grafico_comparacion_greedy_pd.png)

El gráfico de la izquierda muestra los tiempos de ejecución en escala logarítmica, ya que difieren en varios órdenes de magnitud. El de la derecha muestra el beneficio obtenido por el randomizado y el Greedy como porcentaje del óptimo calculado por la PD.

**Resultados.** El algoritmo randomizado obtuvo en todos los casos un beneficio mayor o igual al del Greedy, ya que su primer intento utiliza el mismo orden por beneficio/peso. En las instancias chicas lo superó y alcanzó el óptimo: con n = 3, el Greedy obtuvo 13 (65% del óptimo) y el randomizado 20 (100%); con n = 10, 299 (96,5%) contra 310 (100%). En las instancias más grandes empató con el Greedy, a muy poca distancia del óptimo: por ejemplo, 21179 contra 21182 con n = 500 (una diferencia de 0,014%) y 40615 contra 40617 con n = 1000 (0,005%). Con muchos items, el Greedy ya obtiene soluciones muy cercanas al óptimo. Además, un orden completamente al azar suele incluir items de baja relación beneficio/peso, por lo que los intentos al azar no logran superarlo.

**Tiempos.** El Greedy es el más rápido en todos los casos. A partir de n = 50, el randomizado tarda entre 80 y 100 veces más que el Greedy, lo que es esperable porque realiza k = 100 recorridas de los n items. Con n = 3 y n = 10, la PD es más rápida que el randomizado: con tan pocos items su tabla es chica, mientras que el randomizado siempre hace sus 100 intentos. A partir de n = 50 la situación se invierte y la diferencia crece rápidamente: con n = 1000, el randomizado tardó 0,020 s contra 2,83 s de la PD, unas 140 veces menos.

El randomizado queda en un punto intermedio entre los dos algoritmos del TP1: es más lento que el Greedy, pero nunca obtiene un resultado peor y en algunos casos lo mejora. A diferencia de la PD, no garantiza el óptimo, pero su tiempo crece mucho más lento a medida que aumenta n.

### ¿Los tiempos se corresponden con la complejidad determinada inicialmente?

Los resultados obtenidos muestran que el tiempo de ejecución del algoritmo randomizado crece de forma compatible con la complejidad teórica O(n log n + k·n). Como k se mantuvo fijo en 100, el término k·n es el que domina y el crecimiento es prácticamente lineal en n. Por ejemplo, al pasar de 500 a 1000 elementos el tiempo pasó de 0,0106 s a 0,0202 s, es decir, casi se duplicó. En el gráfico de la sección 6 se ve que la curva de tiempos medidos sigue de cerca a la curva teórica ajustada.

Al comparar con los algoritmos del TP1, el comportamiento de cada uno también coincide con su complejidad. El Greedy, que es O(n log n), pasó de 0,000104 s a 0,000205 s en el mismo salto de 500 a 1000 elementos, o sea que también se duplicó aproximadamente. En cambio, la Programación Dinámica pasó de 0,67 s a 2,83 s, multiplicándose por 4,2. Esto se debe a que su complejidad es O(n·capacidad) y en nuestros casos la capacidad también crece con n, por lo que al duplicar n el tiempo se multiplica por cuatro aproximadamente.

Por lo tanto, los tiempos medidos se corresponden con la complejidad determinada inicialmente. Las pequeñas diferencias entre la curva medida y la teórica se deben a factores de ejecución, como otros procesos que corren en la computadora al mismo tiempo, que no se tienen en cuenta en la notación asintótica.

### Gráfico comparativo con la curva de valores medidos y la curva teórica de ajuste

![Tiempos medidos y curva teórica](graficos/tiempos_randomizado.png)

Ver el análisis de la sección 6.
