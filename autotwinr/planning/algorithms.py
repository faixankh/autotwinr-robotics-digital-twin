from __future__ import annotations
from heapq import heappop, heappush
from math import hypot
from random import Random
from .grid import GridWorld, Point


def heuristic(a: Point, b: Point) -> float:
    return hypot(a[0] - b[0], a[1] - b[1])


def reconstruct(came_from: dict[Point, Point], current: Point) -> list[Point]:
    path = [current]
    while current in came_from and came_from[current] is not None:
        current = came_from[current]
        path.append(current)
    return list(reversed(path))


def astar(world: GridWorld) -> list[Point]:
    queue: list[tuple[float, float, Point]] = [(heuristic(world.start, world.goal), 0.0, world.start)]
    came_from: dict[Point, Point] = {}
    cost_so_far: dict[Point, float] = {world.start: 0.0}
    visited: set[Point] = set()
    while queue:
        _, cost, current = heappop(queue)
        if current in visited:
            continue
        visited.add(current)
        if current == world.goal:
            return reconstruct(came_from, current)
        for nxt, weight in world.neighbors(current):
            new_cost = cost_so_far[current] + weight
            if nxt not in cost_so_far or new_cost < cost_so_far[nxt]:
                cost_so_far[nxt] = new_cost
                came_from[nxt] = current
                heappush(queue, (new_cost + heuristic(nxt, world.goal), new_cost, nxt))
    return []


def dijkstra(world: GridWorld) -> list[Point]:
    queue: list[tuple[float, Point]] = [(0.0, world.start)]
    came_from: dict[Point, Point] = {}
    cost_so_far: dict[Point, float] = {world.start: 0.0}
    visited: set[Point] = set()
    while queue:
        cost, current = heappop(queue)
        if current in visited:
            continue
        visited.add(current)
        if current == world.goal:
            return reconstruct(came_from, current)
        for nxt, weight in world.neighbors(current):
            new_cost = cost + weight
            if nxt not in cost_so_far or new_cost < cost_so_far[nxt]:
                cost_so_far[nxt] = new_cost
                came_from[nxt] = current
                heappush(queue, (new_cost, nxt))
    return []


def line_free(world: GridWorld, a: Point, b: Point) -> bool:
    steps = max(abs(a[0] - b[0]), abs(a[1] - b[1]), 1)
    for i in range(steps + 1):
        x = round(a[0] + (b[0] - a[0]) * i / steps)
        y = round(a[1] + (b[1] - a[1]) * i / steps)
        if not world.is_free((x, y)):
            return False
    return True


def rrt_star(world: GridWorld, seed: int = 7, iterations: int = 1200, step_size: int = 5) -> list[Point]:
    rng = Random(seed)
    nodes = [world.start]
    parent: dict[Point, Point | None] = {world.start: None}
    cost: dict[Point, float] = {world.start: 0.0}
    free = [(x, y) for y in range(world.height) for x in range(world.width) if world.is_free((x, y))]
    for _ in range(iterations):
        sample = world.goal if rng.random() < 0.18 else rng.choice(free)
        nearest = min(nodes, key=lambda n: heuristic(n, sample))
        distance = max(heuristic(nearest, sample), 1e-6)
        new = (
            round(nearest[0] + (sample[0] - nearest[0]) / distance * min(step_size, distance)),
            round(nearest[1] + (sample[1] - nearest[1]) / distance * min(step_size, distance)),
        )
        if new in cost or not world.is_free(new) or not line_free(world, nearest, new):
            continue
        near = [n for n in nodes if heuristic(n, new) < step_size * 1.8 and line_free(world, n, new)]
        best = nearest
        best_cost = cost[nearest] + heuristic(nearest, new)
        for node in near:
            candidate_cost = cost[node] + heuristic(node, new)
            if candidate_cost < best_cost:
                best = node
                best_cost = candidate_cost
        nodes.append(new)
        parent[new] = best
        cost[new] = best_cost
        for node in near:
            rewired_cost = cost[new] + heuristic(new, node)
            if rewired_cost < cost[node]:
                parent[node] = new
                cost[node] = rewired_cost
        if heuristic(new, world.goal) < step_size * 1.2 and line_free(world, new, world.goal):
            parent[world.goal] = new
            return reconstruct(parent, world.goal)
    return astar(world)


def path_length(path: list[Point]) -> float:
    return sum(heuristic(a, b) for a, b in zip(path[:-1], path[1:])) if len(path) > 1 else 0.0
