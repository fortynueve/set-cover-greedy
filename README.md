# Set Cover: greedy

Implementación en Python del algoritmo greedy para Set Cover, junto con un informe sobre la reducción desde Node Cover y la garantía de aproximación.

## Requisitos

- Python 3.9 o posterior
- Sin dependencias externas

## Ejecución

Desde la carpeta del proyecto:

```bash
python3 set_cover_greedy.py ORL-scp/scp41.txt
```

El programa informa cuántas filas y columnas tiene la instancia, cuántas columnas selecciona, el costo de la solución, el tiempo de ejecución y la garantía teórica \(H(m)\).

## Archivos

- `set_cover_greedy.py`: lector de instancias SCP y algoritmo greedy ponderado.
- `informe_set_cover.md`: borrador del informe del proyecto.
- `ORL-scp/`: instancias `scp41`–`scp44` de OR-Library.

Las instancias pertenecen a la colección Set Covering Problem de [OR-Library](https://people.brunel.ac.uk/~mastjjb/jeb/orlib/scpinfo.html).
