# Set Cover: reducción desde Node Cover y algoritmo greedy

## Resumen

El problema **Set Cover** consiste en elegir una colección de conjuntos cuya unión cubra todos los elementos de un universo, minimizando el costo total de los conjuntos elegidos. Es un problema NP-completo en su versión de decisión. En este informe se presenta una reducción polinomial desde **Node Cover** (también llamado Vertex Cover) y se estudia el algoritmo greedy de aproximación, que en cada paso escoge el conjunto con menor razón entre costo y cantidad de elementos nuevos cubiertos. La garantía de este algoritmo es \(H(m)\), donde \(m\) es el número de elementos del universo y \(H(m)=1+\frac12+\cdots+\frac1m\leq \ln(m)+1\). Finalmente, se muestran los resultados de ejecutar la implementación sobre la instancia `scp41` de OR-Library.

## 1. Definición del problema

Una instancia de Set Cover tiene:

- un universo de elementos \(U=\{u_1,\ldots,u_m\}\);
- una familia de conjuntos \(S_1,\ldots,S_n\), donde cada \(S_j\subseteq U\);
- un costo no negativo \(c_j\) para cada conjunto \(S_j\).

El objetivo es encontrar una subfamilia de costo mínimo que cubra el universo:

\[
\min \sum_{j\in J} c_j
\quad\text{sujeto a}\quad
\bigcup_{j\in J} S_j=U.
\]

En la versión **no ponderada**, todos los costos son 1 y el objetivo equivale a minimizar la cantidad de conjuntos. En la versión ponderada, los conjuntos pueden tener distintos costos.

### Ejemplo

Sea \(U=\{a,b,c\}\) y sean \(S_1=\{a,b\}\), \(S_2=\{b,c\}\) y \(S_3=\{c\}\), cada uno con costo 1. Elegir \(S_1\) y \(S_2\) cubre el universo completo y tiene costo total 2.

En aplicaciones, los elementos pueden representar clientes, tareas o ubicaciones que deben atenderse; los conjuntos pueden representar instalaciones o recursos disponibles; y sus costos representan cuánto cuesta seleccionarlos. En una instancia de benchmark, esos costos son datos del problema y no necesariamente dinero real.

## 2. NP-completitud y reducción desde Node Cover

La versión de decisión pregunta: dados un límite \(B\), ¿existe una colección de conjuntos de costo total como máximo \(B\) que cubra \(U\)?

Set Cover pertenece a NP: una solución candidata es una lista de conjuntos; en tiempo polinómico se suman sus costos y se comprueba que cada elemento de \(U\) aparece en al menos uno de ellos.

Para demostrar NP-dureza, reducimos **Node Cover** a Set Cover. Una instancia de Node Cover es un grafo \(G=(V,E)\) y un entero \(k\). Se pregunta si existe un subconjunto de a lo sumo \(k\) vértices que toque todas las aristas.

La transformación es:

1. Crear un elemento del universo por cada arista: \(U=E\).
2. Para cada vértice \(v\in V\), crear un conjunto \(S_v\) que contenga las aristas incidentes en \(v\).
3. Asignar costo 1 a cada conjunto y conservar el mismo límite \(k\).

La equivalencia se cumple en ambas direcciones:

- Si \(C\subseteq V\) es una cobertura de vértices, cada arista tiene al menos un extremo en \(C\). Por tanto, los conjuntos correspondientes a los vértices de \(C\) cubren todos los elementos de \(U\).
- Si una colección de a lo sumo \(k\) conjuntos cubre \(U\), los vértices correspondientes tocan todas las aristas del grafo y forman una cobertura de vértices de tamaño a lo sumo \(k\).

La transformación se construye en tiempo polinómico y conserva el tamaño de la solución. Como Node Cover es NP-completo, Set Cover es NP-difícil; junto con su pertenencia a NP, esto demuestra que la versión de decisión de Set Cover es NP-completa. Esta transformación es la que debe exponerse para la reducción indicada en el proyecto.

## 3. Algoritmo greedy de aproximación

Greedy empieza con todos los elementos sin cubrir. En cada iteración, para cada conjunto \(S_j\), calcula cuántos elementos pendientes cubriría:

\[
g_j=|S_j\cap R|,
\]

donde \(R\) es el conjunto de elementos aún no cubiertos. Entre los conjuntos con \(g_j>0\), elige el que minimiza:

\[
\frac{c_j}{g_j}.
\]

Luego agrega ese conjunto a la solución, marca sus elementos como cubiertos y repite hasta cubrir \(U\). Si todos los costos son 1, este criterio equivale a elegir el conjunto que cubre más elementos pendientes.

### Pseudocódigo

```text
R = U
solucion = vacia

mientras R no este vacio:
    elegir S_j con g_j = |S_j interseccion R| > 0
        que minimice c_j / g_j
    agregar S_j a solucion
    R = R - S_j

devolver solucion
```

### Garantía

Si el universo tiene \(m\) elementos, el costo de la solución greedy satisface:

\[
\operatorname{costo}(\text{greedy})
\leq H(m)\operatorname{OPT},
\qquad
H(m)=\sum_{i=1}^{m}\frac1i
\leq \ln(m)+1,
\]

donde \(\operatorname{OPT}\) es el costo de una solución óptima. Es una garantía de peor caso: no afirma que la solución obtenida sea exactamente \(H(m)\) veces más cara. En muchas instancias puede estar mucho más cerca del óptimo. La garantía, sin embargo, no convierte a greedy en un algoritmo exacto.

## 4. Implementación e instancia utilizada

La implementación está en `set_cover_greedy.py` y puede ejecutarse con:

```bash
python3 set_cover_greedy.py ORL-scp/scp41.txt
```

El archivo de OR-Library contiene el número de filas y columnas, los costos de las columnas y, para cada fila, la lista de columnas que la cubren. El programa traduce cada columna a un conjunto de filas y aplica el criterio costo por cobertura nueva.

En `scp41`, las 200 filas son los elementos que deben cubrirse y las 1000 columnas son los conjuntos candidatos. La ejecución reportada produjo:

| Medida | Resultado |
|---|---:|
| Filas del universo | 200 |
| Conjuntos disponibles | 1000 |
| Conjuntos seleccionados | 82 |
| Costo total greedy | 471 |
| Tiempo medido | 0.028517 s |
| Garantía teórica | \(H(200)\approx 5.878031\) |

El costo 471 es la suma de los costos de los 82 conjuntos elegidos. El tiempo depende del equipo y de la ejecución. \(H(200)\) es el factor garantizado en el peor caso, no la razón real entre este resultado y el óptimo. Para calcular esa razón empírica se necesita conocer el costo óptimo o un valor óptimo de referencia para `scp41`.

## 5. Conclusión

Set Cover modela problemas donde se debe cubrir un conjunto de requisitos eligiendo opciones de distinto costo. La reducción desde Node Cover explica su NP-completitud. Como encontrar el óptimo puede ser computacionalmente difícil en instancias grandes, greedy ofrece una solución factible y una garantía de aproximación conocida. En `scp41`, la implementación cubrió las 200 filas con 82 conjuntos y costo 471; el resultado ilustra el comportamiento del algoritmo, pero por sí solo no permite afirmar qué tan cerca está del óptimo.

## Referencias

1. R. M. Karp, “Reducibility Among Combinatorial Problems,” en *Complexity of Computer Computations*, R. E. Miller y J. W. Thatcher (eds.), Plenum Press, 1972, pp. 85–103.
2. V. Chvátal, “A Greedy Heuristic for the Set-Covering Problem,” *Mathematics of Operations Research*, vol. 4, n.º 3, pp. 233–235, 1979.
3. J. E. Beasley, “OR-Library: Distributing Test Problems by Electronic Mail,” *Journal of the Operational Research Society*, vol. 41, n.º 11, pp. 1069–1072, 1990. Instancias SCP: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/scpinfo.html
