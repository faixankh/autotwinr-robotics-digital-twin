from autotwinr.simulation.scenario import DEFAULT_SCENARIOS, build_world
from autotwinr.planning.algorithms import astar, dijkstra, rrt_star, path_length


def test_astar_finds_valid_path():
    world = build_world(DEFAULT_SCENARIOS[0], seed=123)
    path = astar(world)
    assert path[0] == world.start
    assert path[-1] == world.goal
    assert path_length(path) > 0


def test_dijkstra_finds_valid_path():
    world = build_world(DEFAULT_SCENARIOS[1], seed=123)
    path = dijkstra(world)
    assert path[0] == world.start
    assert path[-1] == world.goal


def test_rrt_star_returns_path_or_fallback():
    world = build_world(DEFAULT_SCENARIOS[2], seed=123)
    path = rrt_star(world, seed=5, iterations=250)
    assert path[0] == world.start
    assert path[-1] == world.goal
