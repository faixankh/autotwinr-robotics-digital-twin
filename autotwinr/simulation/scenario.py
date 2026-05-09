from __future__ import annotations
from dataclasses import dataclass
import numpy as np
from autotwinr.planning.grid import GridWorld

@dataclass(frozen=True)
class ScenarioSpec:
    name: str
    width: int
    height: int
    start: tuple[int, int]
    goal: tuple[int, int]
    obstacle_density: float
    corridor_bias: float
    dynamic_obstacles: int

DEFAULT_SCENARIOS = [
    ScenarioSpec('warehouse_crossdock', 70, 48, (3, 3), (65, 42), 0.115, 0.35, 10),
    ScenarioSpec('hospital_corridor', 72, 38, (4, 18), (68, 18), 0.095, 0.75, 8),
    ScenarioSpec('disaster_response_maze', 64, 54, (2, 2), (59, 50), 0.155, 0.2, 14),
    ScenarioSpec('factory_floor', 76, 50, (5, 45), (70, 6), 0.135, 0.45, 12),
    ScenarioSpec('parking_structure', 80, 44, (4, 38), (73, 5), 0.12, 0.55, 9),
    ScenarioSpec('campus_delivery', 84, 58, (4, 5), (79, 53), 0.09, 0.4, 16),
]

def generate_occupancy(spec: ScenarioSpec, seed: int = 42) -> np.ndarray:
    rng = np.random.default_rng(seed)
    grid = np.zeros((spec.height, spec.width), dtype=np.uint8)
    grid[0, :] = 1; grid[-1, :] = 1; grid[:, 0] = 1; grid[:, -1] = 1
    for y in range(1, spec.height - 1):
        for x in range(1, spec.width - 1):
            distance_to_corridor = min(abs(y - spec.start[1]), abs(x - spec.start[0]), abs(y - spec.goal[1]), abs(x - spec.goal[0]))
            p = spec.obstacle_density * (1.0 - spec.corridor_bias * np.exp(-distance_to_corridor / 5.0))
            if rng.random() < p:
                grid[y, x] = 1
    for t in np.linspace(0, 1, 160):
        x = round(spec.start[0]*(1-t) + spec.goal[0]*t)
        y = round(spec.start[1]*(1-t) + spec.goal[1]*t)
        grid[max(1,y-1):min(spec.height-1,y+2), max(1,x-1):min(spec.width-1,x+2)] = 0
    grid[spec.start[1], spec.start[0]] = 0
    grid[spec.goal[1], spec.goal[0]] = 0
    return grid

def build_world(spec: ScenarioSpec, seed: int = 42) -> GridWorld:
    return GridWorld(generate_occupancy(spec, seed), spec.start, spec.goal)
