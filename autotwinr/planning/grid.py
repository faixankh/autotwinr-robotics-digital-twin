from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable, Tuple
import numpy as np

Point = tuple[int, int]

@dataclass(frozen=True)
class GridWorld:
    occupancy: np.ndarray
    start: Point
    goal: Point

    @property
    def width(self) -> int:
        return int(self.occupancy.shape[1])

    @property
    def height(self) -> int:
        return int(self.occupancy.shape[0])

    def in_bounds(self, p: Point) -> bool:
        x, y = p
        return 0 <= x < self.width and 0 <= y < self.height

    def is_free(self, p: Point) -> bool:
        x, y = p
        return self.in_bounds(p) and int(self.occupancy[y, x]) == 0

    def neighbors(self, p: Point) -> Iterable[tuple[Point, float]]:
        x, y = p
        for dx, dy, cost in [(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,1,1.414),(1,-1,1.414),(-1,1,1.414),(-1,-1,1.414)]:
            nxt = (x + dx, y + dy)
            if self.is_free(nxt):
                yield nxt, cost
