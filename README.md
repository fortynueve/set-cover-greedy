# Set Cover: greedy

Implementación en Python del algoritmo greedy para Set Cover, junto con una búsqueda exacta por fuerza bruta para validar casos pequeños y experimentos reproducibles.

## Requisitos

- Python 3.9 o posterior
- Sin dependencias externas

## Ejecución

Desde la carpeta del proyecto:

```bash
python3 set_cover_greedy.py ORL-scp/scp41.txt
```

El programa informa cuántas filas y columnas tiene la instancia, cuántas columnas selecciona, el costo de la solución, el tiempo de ejecución y la garantía teórica H(m).

## Formato de entrada

Se usa el formato SCP de OR-Library. El archivo contiene, separados por espacios o saltos de línea:

1. El número de filas y el número de columnas.
2. El costo de cada columna.
3. Para cada fila, la cantidad de columnas que la cubren, seguida por sus índices (numerados desde 1).

El lector valida los conteos, los índices, las repeticiones por fila y que no queden datos sobrantes.

## Validación y experimentos

La búsqueda por fuerza bruta calcula el óptimo y está limitada a instancias de hasta 20 columnas; se usa para validar casos pequeños, no para ejecutar las instancias completas de OR-Library.

Reproduce los experimentos sintéticos deterministas (semilla 2026), que comparan greedy con fuerza bruta e imprimen en consola los promedios de costos, razones y tiempos:

```bash
python3 experimentos.py
```

## Archivos

- `set_cover_greedy.py`: lector de instancias SCP, algoritmo greedy ponderado y búsqueda exacta por fuerza bruta para casos pequeños.
- `experimentos.py`: experimento reproducible.
- `ORL-scp/`: instancias `scp41`–`scp44` de OR-Library.

Las instancias pertenecen a la colección Set Covering Problem de [OR-Library](https://people.brunel.ac.uk/~mastjjb/jeb/orlib/scpinfo.html).
