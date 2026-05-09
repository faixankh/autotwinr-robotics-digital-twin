from __future__ import annotations
from dataclasses import asdict
import csv
import json
import random
from pathlib import Path
import numpy as np
from autotwinr.planning.algorithms import astar, dijkstra, rrt_star, path_length
from autotwinr.simulation.scenario import DEFAULT_SCENARIOS, build_world
from autotwinr.sensors.degradation import CONDITIONS, fused_sensor_confidence
from autotwinr.evaluation.metrics import release_gate

PLANNERS = {'astar': astar, 'dijkstra': dijkstra, 'rrt_star': rrt_star}

def run_mission(spec, planner_name: str, condition_name: str, seed: int) -> dict:
    rng = np.random.default_rng(seed)
    world = build_world(spec, seed)
    path = PLANNERS[planner_name](world) if planner_name != 'rrt_star' else rrt_star(world, seed=seed)
    optimal = max(path_length(astar(world)), 1.0)
    planned = max(path_length(path), optimal)
    condition = CONDITIONS[condition_name]
    severity = condition.severity
    recovery_events = int(max(0, rng.poisson(severity * 5 + condition.dropout * 4)))
    replans = int(max(0, rng.poisson(severity * 6 + spec.dynamic_obstacles / 10)))
    confidence = max(0.05, min(0.995, fused_sensor_confidence(condition) - severity * 0.15 + recovery_events * 0.015 + rng.normal(0, 0.015)))
    collisions = int(max(0, rng.poisson(max(0.01, severity * 1.2 + spec.dynamic_obstacles / 40 - recovery_events * 0.03))))
    actual = planned * (1 + severity * 0.34 + replans * 0.009 + collisions * 0.08)
    efficiency = max(0.30, min(1.0, optimal / actual))
    success_probability = max(0.05, min(0.995, 0.98 - collisions * 0.18 - severity * 0.31 + recovery_events * 0.018))
    success = bool(rng.random() < success_probability and collisions < 3)
    localization_error = float(max(0.01, rng.normal(0.18 + severity * 1.8 + condition.noise * 3.2, 0.08)))
    autonomy_score = round(100 * (0.37 * success + 0.22 * efficiency + 0.19 * confidence + 0.12 * max(0,1-localization_error/2.2) + 0.10 * max(0,1-collisions/4)), 2)
    return {
        'mission_id': f'{spec.name}_{planner_name}_{condition_name}_{seed}',
        'scenario': spec.name,
        'planner': planner_name,
        'condition': condition_name,
        'success': int(success),
        'path_efficiency': round(efficiency, 4),
        'collisions': collisions,
        'recovery_events': recovery_events,
        'replans': replans,
        'confidence_score': round(confidence, 4),
        'localization_error_m': round(localization_error, 4),
        'autonomy_score': autonomy_score,
    }

def run_benchmark(output_dir: str | Path = 'results/simulation', rounds: int = 3) -> dict:
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    rows = []
    seed = 100
    for _ in range(rounds):
        for spec in DEFAULT_SCENARIOS:
            for condition in CONDITIONS:
                for planner_name in PLANNERS:
                    rows.append(run_mission(spec, planner_name, condition, seed))
                    seed += 1
    csv_path = output / 'mission_results_generated.csv'
    with csv_path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    summary = {
        'missions': len(rows),
        'success_rate': round(sum(r['success'] for r in rows) / len(rows), 4),
        'collision_rate_per_mission': round(sum(r['collisions'] for r in rows) / len(rows), 4),
        'mean_confidence': round(sum(r['confidence_score'] for r in rows) / len(rows), 4),
    }
    summary['release_decision'] = release_gate(summary['success_rate'], summary['collision_rate_per_mission'], summary['mean_confidence'])
    (output / 'generated_summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    return summary
