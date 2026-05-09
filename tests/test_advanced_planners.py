from autotwinr.simulation.scenario import DEFAULT_SCENARIOS, build_world
from autotwinr.planning.advanced import risk_aware_astar, hybrid_rrt_astar, mpc_recovery_planner, evaluate_planner


def test_risk_aware_astar_produces_valid_path():
    world = build_world(DEFAULT_SCENARIOS[0], seed=77)
    path = risk_aware_astar(world)
    assert path[0] == world.start
    assert path[-1] == world.goal


def test_hybrid_rrt_astar_produces_valid_path():
    world = build_world(DEFAULT_SCENARIOS[1], seed=91)
    path = hybrid_rrt_astar(world, seed=10)
    assert path[0] == world.start
    assert path[-1] == world.goal


def test_mpc_recovery_planner_telemetry():
    world = build_world(DEFAULT_SCENARIOS[2], seed=12)
    path, telem = evaluate_planner(world, 'mpc_recovery_planner')
    assert path[0] == world.start
    assert path[-1] == world.goal
    assert telem.compute_ms >= 0
    assert telem.risk_cost >= 1
