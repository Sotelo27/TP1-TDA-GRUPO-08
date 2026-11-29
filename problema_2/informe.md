# Problema 2 - Algoritmo arbitrariamente bueno (FPTAS)

## 1. Supuestos

- Pesos, beneficios y capacidad son **enteros positivos** 
- Cada ítem se usa **a lo sumo una vez** (mochila 0/1).
- Los ítems con peso mayor a la capacidad se **descartan** antes de empezar: no
  pueden estar en ninguna solución, así que no cambian el óptimo. Consecuencia:
  todo ítem que queda tiene un beneficio menor o igual al óptimo, porque entra
  solo en la mochila.
- Se exige que **1/ε sea entero** (condición vista en clase). Los valores usados
  son ε = 1, 1/2, 1/4 y 1/10.
- El óptimo de referencia se calcula con programación dinámica clásica por capacidad, de costo O(nW).

## 2. Diseño

### 2.a Pseudocódigo

```
MochilaFPTAS(capacidad, items, ε):
    candidatos = DescartarItems(items, capacidad)
    si candidatos está vacío:
        devolver (0, [], 0)

    n = cantidad de candidatos
    v_maximo = MaximoBeneficio(items, candidatos)
    si v_maximo = 0:
        devolver (0, [], 0)

    escala = (ε / (2 · n)) · v_maximo
    pesos = ObtenerPesos(items, candidatos)
    v' = ReescalarBeneficios(items, candidatos, escala)

    posiciones = PDPorBeneficio(pesos, v', capacidad)

    indices = lista vacía
    para cada pos en posiciones:
        agregar candidatos[pos] a indices
    ordenar indices

    beneficio = suma de los beneficios originales de los ítems en indices
    peso = suma de los pesos de los ítems en indices
    devolver (beneficio, peso)
```

### 2.b Estructuras de datos

- **Lista de ítems:** lista de tuplas `(peso, beneficio)`, una por ítem.
- **Listas de pesos y de beneficios reescalados:** dos listas de enteros,
  una posición por cada ítem candidato.
- **Tabla `OPT`:** lista de listas (matriz) de (n + 1) filas por (V_max + 1)
  columnas. `OPT[i][V]` guarda el mínimo peso necesario para lograr
  exactamente el beneficio reescalado `V` usando los primeros `i` ítems.
  Se inicializa con infinito (`float("inf")`) para marcar los beneficios
  imposibles. Se guarda completa, y no solo la última fila, porque la
  reconstrucción de la solución la recorre hacia atrás.
- **Lista de solución:** lista con los índices de los ítems elegidos.

El espacio lo domina la tabla `OPT`: O(n · V_max) = O(n³/ε).

## 3. Seguimiento

Ejemplo reducido: capacidad = 5, ε = 1, con tres ítems (peso, beneficio):
ítem 1 = (2, 12), ítem 2 = (3, 19), ítem 3 = (4, 30).

**Paso 1 - Descartar ítems.** Los tres pesan menos que 5, así que los tres son
candidatos: n = 3.

**Paso 2 - Escala.** El mayor beneficio es v_maximo = 30.

    escala = (ε / 2n) · v_maximo = (1 / 6) · 30 = 5

**Paso 3 - Reescalar.** Cada beneficio se divide por la escala y se redondea hacia arriba:

    ⌈12 / 5⌉ = 3      ⌈19 / 5⌉ = 4      ⌈30 / 5⌉ = 6

Los pesos no cambian: (2, 3, 4). V_max = 3 + 4 + 6 = 13.

**Paso 4 - Tabla.** `OPT[i][V]` es el mínimo peso para lograr exactamente el
beneficio reescalado V usando los primeros i ítems. Se muestran solo las columnas
con algún valor finito (en el resto, todas las filas valen ∞):

| V →      | 0 | 3 | 4 | 6 | 7 | 9 | 10 | 13 |
|----------|---|---|---|---|---|---|----|----|
| i = 0    | 0 | ∞ | ∞ | ∞ | ∞ | ∞ | ∞  | ∞  |
| i = 1 (peso 2, v' = 3) | 0 | 2 | ∞ | ∞ | ∞ | ∞ | ∞  | ∞  |
| i = 2 (peso 3, v' = 4) | 0 | 2 | 3 | ∞ | 5 | ∞ | ∞  | ∞  |
| i = 3 (peso 4, v' = 6) | 0 | 2 | 3 | 4 | 5 | 6 | 7  | 9  |

Ejemplo de una celda: OPT[3][9] = min( OPT[2][9] , 4 + OPT[2][3] ) = min(∞, 4 + 2) = 6.

**Paso 5 - Mejor beneficio.** Con capacidad 5 entran los V cuyo peso mínimo es ≤ 5:
V = 0, 3, 4, 6 y 7 (pesos 0, 2, 3, 4 y 5). El mayor es **V = 7**.

**Paso 6 - Reconstrucción** (de i = 3 hacia atrás, con V = 7):
- i = 3: `OPT[3][7] = 5` es igual a `OPT[2][7] = 5` → el ítem 3 no se usa.
- i = 2: `OPT[2][7] = 5` es distinto de `OPT[1][7] = ∞` → se usa el ítem 2, V = 7 − 4 = 3.
- i = 1: `OPT[1][3] = 2` es distinto de `OPT[0][3] = ∞` → se usa el ítem 1, V = 3 − 3 = 0.

**Paso 7 - Resultado** con los valores originales: ítems 1 y 2, con beneficio
12 + 19 = 31 y peso 2 + 3 = 5.

El óptimo es 31 (la otra opción factible, el ítem 3 solo, da 30), por lo que en
este ejemplo el algoritmo encontró el óptimo aun habiendo redondeado los beneficios.

## 4. Complejidad temporal

Sea n la cantidad de ítems.

**Pasos que recorren los ítems una sola vez: O(n).**
Descartar ítems, buscar el máximo beneficio, reescalar los beneficios, obtener
los pesos, reconstruir la solución y sumar el beneficio y el peso final.

**Tamaño de la tabla.** Cada beneficio reescalado es ⌈ v_i / b ⌉ con
b = (ε / 2n) · v_max, entonces:

    v_i ≤ v_max / b = 2n / ε

Como V_max es la suma de los n beneficios reescalados:

    V_max ≤ n · (2n / ε) = 2n² / ε

**Construcción de la tabla (`Tabla`).** Tiene dos bucles anidados: i va de 1 a n
y V va de 0 a V_max. Cada celda se calcula con una cantidad constante de
operaciones, entonces:

    O(n · V_max) = O(n · 2n² / ε) = O(n³ / ε)

La creación inicial de la tabla (llenarla con infinito) también cuesta O(n · V_max).

**Buscar el mejor beneficio (`BuscarMejor`).** Un solo bucle sobre V_max
posiciones: O(V_max) = O(n² / ε).

**Total:**

    O(n) + O(n³ / ε) + O(n² / ε) + O(n)  =  O(n³ / ε)

El término dominante es el llenado de la tabla. El algoritmo es polinomial tanto
en n como en 1/ε, por lo que es un FPTAS (para un valor fijo de ε es polinomial
en n). La condición de que 1/ε sea entero se pide para que 2n/ε sea un entero
exacto.

## 5. Sets de datos

Se generaron con `crear_mochila.py` (provisto por la cátedra) instancias de
**n = 10, 20, 40, 60, 80 y 100 ítems**, cada una en un archivo `mochila<n>.txt`.
En todas, los pesos son enteros aleatorios en [1, 200], los beneficios son enteros
aleatorios en [1, 1000] y la capacidad es 50·n (aproximadamente la mitad del peso
total esperado, ya que el peso medio es ≈ 100; así la mochila no es trivial).

Criterio para elegir los tamaños:
- Cubrir un orden de magnitud (de 10 a 100 ítems), suficiente para observar cómo
  crece el tiempo con n (con O(n³) debería multiplicarse por ≈ 1000).
- Tener varios puntos en ese rango para que la tendencia no dependa de un solo dato.
- Poder calcular el óptimo exacto con la PD del TP1 y comparar contra él.
- Mantener tiempos y memoria razonables en Python: la tabla crece como n³/ε, y
  n = 100 con ε = 1/10 ya demora cerca de 1 segundo.

Cada instancia se ejecutó con ε = 1, 1/2, 1/4 y 1/10 (se pide que 1/ε sea entero).
## 6. Tiempos de ejecución

Tiempo de ejecución del algoritmo (en segundos) para cada set de datos y cada
valor de ε. No incluye la lectura del archivo, solo la ejecución de `mochila_fptas`.

| n \ ε | 1 | 1/2 | 1/4 | 1/10 |
|:---|:---:|:---:|:---:|:---:|
| 10  | 0.0002 | 0.0003 | 0.0006 | 0.0014 |
| 20  | 0.0012 | 0.0023 | 0.0048 | 0.0118 |
| 40  | 0.0087 | 0.0171 | 0.0347 | 0.0840 |
| 60  | 0.0235 | 0.0469 | 0.0948 | 0.2356 |
| 80  | 0.0540 | 0.1084 | 0.2098 | 0.5282 |
| 100 | 0.1086 | 0.2076 | 0.4024 | 1.0244 |

![Tiempo vs 1/ε](graficos/tiempo_vs_inverso_eps.png)

El tiempo crece al aumentar n y al disminuir ε.
# 7. Informe de resultados

## Tabla por ejecución

| n | ε | Resultado del algoritmo | Óptimo | Tiempo (s) |
|:---:|:---:|:---:|:---:|:---:|
| 10 | 1 | 4642 | 4642 | 0.0002 |
| 10 | 1/2 | 4642 | 4642 | 0.0003 |
| 10 | 1/4 | 4642 | 4642 | 0.0006 |
| 10 | 1/10 | 4642 | 4642 | 0.0014 |
| 20 | 1 | 10647 | 10647 | 0.0012 |
| 20 | 1/2 | 10647 | 10647 | 0.0023 |
| 20 | 1/4 | 10647 | 10647 | 0.0048 |
| 20 | 1/10 | 10647 | 10647 | 0.0118 |
| 40 | 1 | 18022 | 18022 | 0.0087 |
| 40 | 1/2 | 18022 | 18022 | 0.0171 |
| 40 | 1/4 | 18022 | 18022 | 0.0347 |
| 40 | 1/10 | 18022 | 18022 | 0.0840 |
| 60 | 1 | 25258 | 25258 | 0.0235 |
| 60 | 1/2 | 25258 | 25258 | 0.0469 |
| 60 | 1/4 | 25258 | 25258 | 0.0948 |
| 60 | 1/10 | 25258 | 25258 | 0.2356 |
| 80 | 1 | 30548 | 30548 | 0.0540 |
| 80 | 1/2 | 30548 | 30548 | 0.1084 |
| 80 | 1/4 | 30548 | 30548 | 0.2098 |
| 80 | 1/10 | 30548 | 30548 | 0.5282 |
| 100 | 1 | 36150 | 36150 | 0.1086 |
| 100 | 1/2 | 36150 | 36150 | 0.2076 |
| 100 | 1/4 | 36150 | 36150 | 0.4024 |
| 100 | 1/10 | 36150 | 36150 | 1.0244 |

En todas las ejecuciones el algoritmo obtuvo el valor óptimo.

## Efecto de ε sobre el error y sobre el tiempo

**Error.** El beneficio obtenido coincidió con el óptimo en todos los casos
(cociente = 1.000), muy por encima de la garantía teórica de (1 − ε). Esto no
contradice la teoría: la garantía es una cota de peor caso, y en instancias
aleatorias el redondeo de los beneficios no alcanzó a cambiar cuál es la mejor
solución. Por lo tanto, en estas pruebas ε no tuvo efecto observable sobre la
calidad del resultado.

**Tiempo.** ε sí afecta al tiempo, de forma proporcional a 1/ε. Para n = 100, al
pasar de ε = 1 a ε = 1/10 el tiempo pasó de 0.1086 s a 1.0244 s (≈ ×9.4), y cada
vez que ε se divide por 2 el tiempo se duplica aproximadamente
(0.1086 → 0.2076 → 0.4024 s). Achicar ε mejora la garantía de calidad, pero se
paga con tiempo de ejecución.

## ¿Los tiempos se corresponden con la complejidad determinada inicialmente?

La complejidad calculada fue O(n³/ε). Los resultados son consistentes con ella:

- **Respecto de ε:** el tiempo crece prácticamente de forma proporcional a 1/ε
  (×9.4 al pasar de ε = 1 a ε = 1/10, contra ×10 teórico).
- **Respecto de n:** al duplicar n, el tiempo debería multiplicarse por 2³ = 8.
  Con ε = 1/10 se observó ×8.4 (de n = 10 a 20), ×7.1 (de 20 a 40) y ×6.3 (de
  40 a 80). Entre n = 10 y n = 100 el tiempo creció unas 730 veces, lo que
  equivale a un exponente de ≈ 2.9, cercano al 3 teórico.

Las diferencias con el ×8 exacto pueden deberse a costos que no crecen como n³
(lectura de los ítems, reescalado, reconstrucción, todos O(n)), a la variabilidad
de las mediciones (en tiempos de milisegundos, como los de n = 10, el reloj tiene
poca precisión relativa) y a que cada n corresponde a una instancia aleatoria
distinta, con su propia suma de beneficios reescalados.

## Gráfico comparativo: valores medidos y curva teórica

![Medido vs teórico](graficos/tiempo_vs_n.png)

Los puntos son los tiempos medidos y las líneas punteadas son la curva teórica
T = c · n³/ε, donde la constante c = 1.03·10⁻⁷ s se ajustó por cuadrados
mínimos. Para n ≥ 60 los tiempos medidos están muy cerca de la curva (por
ejemplo, para n = 100 y ε = 1/10 se midió 1.0244 s y la curva da 1.03 s). Para
n chicos los puntos quedan algo por encima de la curva, porque hay costos fijos
que no crecen como n³. En conjunto, el comportamiento medido confirma el O(n³/ε).
