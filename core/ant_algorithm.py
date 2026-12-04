"""Yönlü mesafe matrisinde açık rota arayan Karınca Kolonisi algoritması."""

from dataclasses import dataclass
from itertools import pairwise
from math import isfinite
from random import Random
from typing import Sequence


@dataclass(frozen=True)
class ACOParameters:
    ants: int = 30
    iterations: int = 80
    alpha: float = 1.0
    beta: float = 3.0
    evaporation: float = 0.35
    seed: int | None = None

    def __post_init__(self) -> None:
        if self.ants < 1 or self.iterations < 1:
            raise ValueError("Karınca ve iterasyon sayısı en az bir olmalı.")
        if not (0 <= self.alpha <= 5 and 0 <= self.beta <= 5):
            raise ValueError("Alfa ve beta 0 ile 5 arasında olmalı.")
        if not 0 < self.evaporation < 1:
            raise ValueError("Buharlaşma oranı 0 ile 1 arasında olmalı.")


@dataclass(frozen=True)
class ACOResult:
    route: tuple[int, ...]
    distance: float
    best_by_iteration: tuple[float, ...]


def find_route(
    matrix: Sequence[Sequence[float]], parameters: ACOParameters
) -> ACOResult:
    """Tüm durakları birer kez ziyaret eden, bulunan en kısa açık rotayı döndürür."""
    size = len(matrix)
    if size < 2 or any(len(row) != size for row in matrix):
        raise ValueError("Mesafe matrisi en az 2 × 2 boyutunda ve kare olmalı.")
    if any(not isfinite(distance) or distance < 0 for row in matrix for distance in row):
        raise ValueError("Mesafeler sonlu ve sıfırdan büyük veya sıfıra eşit olmalı.")

    rng = Random(parameters.seed)
    pheromones = [[1.0] * size for _ in range(size)]
    visibility = [
        [max(distance, 1.0) ** -parameters.beta for distance in row]
        for row in matrix
    ]
    best_route: list[int] = []
    best_distance = float("inf")
    history: list[float] = []

    for _ in range(parameters.iterations):
        routes: list[tuple[list[int], float]] = []
        for _ in range(parameters.ants):
            unvisited = list(range(size))
            route = [unvisited.pop(rng.randrange(size))]
            while unvisited:
                current = route[-1]
                weights = [
                    pheromones[current][stop] ** parameters.alpha
                    * visibility[current][stop]
                    for stop in unvisited
                ]
                next_stop = rng.choices(unvisited, weights=weights, k=1)[0]
                route.append(next_stop)
                unvisited.remove(next_stop)

            distance = sum(matrix[start][end] for start, end in pairwise(route))
            routes.append((route, distance))
            if distance < best_distance:
                best_route, best_distance = route, distance

        for row in pheromones:
            for column, level in enumerate(row):
                row[column] = max(level * (1 - parameters.evaporation), 1e-12)

        # Her karınca, yol uzunluğuyla ters orantılı feromonu geçtiği yöne bırakır.
        for route, distance in routes:
            deposit = max(best_distance, 1.0) / max(distance, 1.0)
            for start, end in pairwise(route):
                pheromones[start][end] += deposit

        history.append(best_distance)

    return ACOResult(tuple(best_route), best_distance, tuple(history))
