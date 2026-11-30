#!/usr/bin/env python3
"""Greedy para Set Cover con instancias SCP de OR-Library."""

import argparse
import math
import time
from collections.abc import Iterator
from pathlib import Path


def read_integers(path: Path) -> Iterator[int]:
    with path.open(encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            for token in line.split():
                try:
                    yield int(token)
                except ValueError as error:
                    raise ValueError(
                        f"{path}:{line_number}: se esperaba un entero, se encontro {token!r}"
                    ) from error


def read_orlib_instance(path: Path) -> tuple[int, list[set[int]], list[int]]:
    tokens = iter(read_integers(path))

    def take(description: str) -> int:
        try:
            return next(tokens)
        except StopIteration as error:
            raise ValueError(f"fin inesperado del archivo al leer {description}") from error

    row_count = take("el numero de filas")
    column_count = take("el numero de columnas")
    if row_count <= 0 or column_count <= 0:
        raise ValueError("la instancia debe tener al menos una fila y una columna")

    costs = [take(f"el costo de la columna {column + 1}") for column in range(column_count)]
    if any(cost < 0 for cost in costs):
        raise ValueError("los costos de las columnas no pueden ser negativos")

    columns: list[set[int]] = [set() for _ in range(column_count)]
    for row in range(row_count):
        column_coverage_count = take(
            f"la cantidad de columnas que cubren la fila {row + 1}"
        )
        if column_coverage_count < 0:
            raise ValueError(
                f"la cantidad de columnas de la fila {row + 1} no puede ser negativa"
            )

        seen_columns: set[int] = set()
        for _ in range(column_coverage_count):
            column = take(f"una columna que cubre la fila {row + 1}")
            if not 1 <= column <= column_count:
                raise ValueError(
                    f"columna {column} fuera del rango 1..{column_count} "
                    f"en la fila {row + 1}"
                )
            if column in seen_columns:
                raise ValueError(f"columna repetida en la fila {row + 1}: {column}")
            seen_columns.add(column)
            columns[column - 1].add(row)

    try:
        extra_token = next(tokens)
    except StopIteration:
        pass
    else:
        raise ValueError(f"hay datos extra al final del archivo (por ejemplo, {extra_token})")

    return row_count, columns, costs


def greedy_set_cover(
    row_count: int, columns: list[set[int]], costs: list[int]
) -> tuple[list[int], int, set[int]]:
    uncovered = set(range(row_count))
    chosen: list[int] = []
    total_cost = 0

    while uncovered:
        best_column = None
        best_gain = 0
        best_cost = 0

        for column_index, rows in enumerate(columns):
            gain = len(rows & uncovered)
            if gain == 0:
                continue

            cost = costs[column_index]
            if (
                best_column is None
                or cost * best_gain < best_cost * gain
                or (
                    cost * best_gain == best_cost * gain
                    and gain > best_gain
                )
            ):
                best_column = column_index
                best_gain = gain
                best_cost = cost

        if best_column is None:
            return chosen, total_cost, uncovered

        chosen.append(best_column)
        total_cost += costs[best_column]
        uncovered.difference_update(columns[best_column])

    return chosen, total_cost, uncovered


def harmonic_number(n: int) -> float:
    return math.fsum(1.0 / value for value in range(1, n + 1))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Resuelve Set Cover con greedy para una instancia SCP de OR-Library."
    )
    parser.add_argument("instance", type=Path, help="ruta al archivo de instancia")
    args = parser.parse_args()

    try:
        row_count, columns, costs = read_orlib_instance(args.instance)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    start = time.perf_counter()
    chosen, total_cost, uncovered = greedy_set_cover(row_count, columns, costs)
    elapsed = time.perf_counter() - start

    print(f"Filas (elementos del universo): {row_count}")
    print(f"Columnas (conjuntos): {len(columns)}")
    print(f"Columnas elegidas: {len(chosen)}")
    print(f"Costo total: {total_cost}")
    print(f"Tiempo greedy: {elapsed:.6f} s")
    print(f"Garantia teorica: H({row_count}) = {harmonic_number(row_count):.6f}")

    if uncovered:
        rows = ", ".join(str(row + 1) for row in sorted(uncovered))
        print(f"No se encontro cobertura. Filas sin cubrir: {rows}")
        return 1

    selected = ", ".join(str(column + 1) for column in chosen)
    print(f"Columnas seleccionadas (indices OR-Library): {selected}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
