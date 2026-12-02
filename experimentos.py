#!/usr/bin/env python3
"""Compara greedy con fuerza bruta en instancias aleatorias pequeñas y reproducibles."""

import random
import time
from set_cover_greedy import brute_force_set_cover, greedy_set_cover


SEED = 2026
REPETITIONS = 5
TIMING_REPETITIONS = 5
SCALES = ((4, 8), (6, 10), (8, 12), (10, 14), (12, 16))


def generate_instance(
    row_count: int, column_count: int, rng: random.Random
) -> tuple[list[set[int]], list[int]]:
    columns = [set() for _ in range(column_count)]
    for row in range(row_count):
        for column in columns:
            if rng.random() < 0.35:
                column.add(row)
        if not any(row in column for column in columns):
            columns[rng.randrange(column_count)].add(row)

    costs = [rng.randint(1, 10) for _ in columns]
    return columns, costs


def main() -> None:
    if REPETITIONS <= 0 or TIMING_REPETITIONS <= 0:
        raise ValueError("las repeticiones deben ser mayores que cero")

    rng = random.Random(SEED)
    measurements: list[dict[str, float]] = []

    for row_count, column_count in SCALES:
        for repetition in range(1, REPETITIONS + 1):
            columns, costs = generate_instance(row_count, column_count, rng)

            greedy_solution: list[int] = []
            greedy_cost = 0
            greedy_uncovered: set[int] = set()
            start = time.perf_counter()
            for _ in range(TIMING_REPETITIONS):
                greedy_solution, greedy_cost, greedy_uncovered = greedy_set_cover(
                    row_count, columns, costs
                )
            greedy_seconds = (time.perf_counter() - start) / TIMING_REPETITIONS

            exact_solution: list[int] = []
            exact_cost = 0
            exact_uncovered: set[int] = set()
            start = time.perf_counter()
            for _ in range(TIMING_REPETITIONS):
                exact_solution, exact_cost, exact_uncovered = brute_force_set_cover(
                    row_count, columns, costs
                )
            exact_seconds = (time.perf_counter() - start) / TIMING_REPETITIONS

            if (
                not greedy_solution
                or greedy_uncovered
                or not exact_solution
                or exact_uncovered
            ):
                raise RuntimeError("la instancia generada no produjo una cobertura válida")

            measurements.append(
                {
                    "rows": row_count,
                    "columns": column_count,
                    "repetition": repetition,
                    "greedy_cost": greedy_cost,
                    "exact_cost": exact_cost,
                    "ratio": greedy_cost / exact_cost,
                    "greedy_ms": greedy_seconds * 1000,
                    "exact_ms": exact_seconds * 1000,
                }
            )

    summary: list[dict[str, float]] = []
    for row_count, column_count in SCALES:
        group = [
            row
            for row in measurements
            if row["rows"] == row_count and row["columns"] == column_count
        ]
        summary.append(
            {
                "rows": row_count,
                "columns": column_count,
                "greedy_cost": sum(float(row["greedy_cost"]) for row in group) / len(group),
                "exact_cost": sum(float(row["exact_cost"]) for row in group) / len(group),
                "ratio": sum(float(row["ratio"]) for row in group) / len(group),
                "greedy_ms": sum(float(row["greedy_ms"]) for row in group) / len(group),
                "exact_ms": sum(float(row["exact_ms"]) for row in group) / len(group),
            }
        )

    print("filas columnas greedy exacto razón tiempo_greedy_ms tiempo_exacto_ms")
    for row in summary:
        print(
            f'{row["rows"]:5.0f} {row["columns"]:8.0f} '
            f'{row["greedy_cost"]:6.2f} {row["exact_cost"]:6.2f} '
            f'{row["ratio"]:5.3f} {row["greedy_ms"]:16.3f} {row["exact_ms"]:16.3f}'
        )
if __name__ == "__main__":
    main()
