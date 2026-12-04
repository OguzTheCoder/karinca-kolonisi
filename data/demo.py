"""API anahtarı gerektirmeyen, kurgusal duraklar ve örnek mesafe matrisi."""

from dataclasses import dataclass
from math import hypot


@dataclass(frozen=True)
class DemoStop:
    name: str
    x: int
    y: int


_POINTS = (
    (1, 6), (2, 4), (3, 7), (4, 2), (4, 5),
    (5, 8), (6, 3), (6, 6), (7, 1), (7, 8),
    (8, 4), (8, 7), (9, 2), (9, 5), (10, 8),
    (11, 3), (11, 6), (12, 2), (12, 5), (13, 7),
)

DEMO_STOPS = tuple(
    DemoStop(f"Örnek mağaza {index:02}", x, y)
    for index, (x, y) in enumerate(_POINTS, start=1)
)


def demo_distance_matrix() -> list[list[float]]:
    return [
        [hypot(start.x - end.x, start.y - end.y) for end in DEMO_STOPS]
        for start in DEMO_STOPS
    ]
