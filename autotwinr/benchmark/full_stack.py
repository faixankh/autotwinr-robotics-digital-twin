from __future__ import annotations
import csv, json, math, random
from pathlib import Path
from statistics import mean

SCENARIOS = [
    'warehouse_crossdock', 'hospital_corridor', 'disaster_response_maze', 'smart_factory_floor',
    'underground_parking', 'airport_service_corridor', 'retail_aisle_navigation', 'campus_delivery_loop',
    'construction_site_grid', 'tunnel_inspection_route'
]
PLANNERS = ['astar', 'dijkstra', 'rrt_star', 'risk_aware_astar', 'dstar_lite_proxy', 'hybrid_rrt_astar', 'mpc_recovery_planner']
CONDITIONS = ['nominal', 'lidar_dropout_25', 'lidar_dropout_50', 'camera_occlusion', 'imu_bias_drift', 'depth_speckle_noise', 'dynamic_obstacle_surge', 'slam_loop_closure_loss', 'multi_sensor_stress', 'partial_blackout_recovery']

SCENARIO_DIFFICULTY = {name: 0.15 + i * 0.055 for i, name in enumerate(SCENARIOS)}
PLANNER_GAIN = {
    'astar': 0.00, 'dijkstra': -0.03, 'rrt_star': -0.015, 'risk_aware_astar': 0.055,
    'dstar_lite_proxy': 0.075, 'hybrid_rrt_astar': 0.095, 'mpc_recovery_planner': 0.115
}
CONDITION_SEVERITY = {
    'nominal': 0.02, 'lidar_dropout_25': 0.18, 'lidar_dropout_50': 0.34,
    'camera_occlusion': 0.30, 'imu_bias_drift': 0.28, 'depth_speckle_noise': 0.26,
    'dynamic_obstacle_surge': 0.42, 'slam_loop_closure_loss': 0.45,
    'multi_sensor_stress': 0.58, 'partial_blackout_recovery': 0.66,
}


def simulate_full_stack(output_dir: str | Path = 'results/simulation', seeds: int = 5) -> dict:
    rng = random.Random(20260510)
    out = Path(output_dir); out.mkdir(parents=True, exist_ok=True)
    rows = []
    mission_id = 1
    for scenario in SCENARIOS:
        diff = SCENARIO_DIFFICULTY[scenario]
        for planner in PLANNERS:
            gain = PLANNER_GAIN[planner]
            for condition in CONDITIONS:
                sev = CONDITION_SEVERITY[condition]
                for seed in range(seeds):
                    n = random.Random(100000 + mission_id)
                    success_prob = max(0.05, min(0.995, 0.965 + gain - sev * 0.62 - diff * 0.23 + n.uniform(-0.035, 0.035)))
                    collisions = max(0, int(n.random() < (sev * 0.65 + diff * 0.18 - max(gain,0)*1.1)) + int(n.random() < (sev * 0.20)))
                    near_misses = max(0, int(n.expovariate(1 / max(0.10, sev * 2.8 + diff))))
                    recoveries = max(0, int(n.expovariate(1 / max(0.2, sev * 5.0 - max(gain,0)*2.3))))
                    replans = max(0, int(n.expovariate(1 / max(0.1, sev * 3.5 + diff * 2))))
                    localization_rmse = max(0.02, n.gauss(0.13 + sev * 1.35 + diff * 0.55 - max(gain,0)*0.52, 0.06))
                    p95_loc = localization_rmse * n.uniform(1.7, 2.8)
                    optimal_path = 60 + diff * 180 + n.uniform(-8, 8)
                    actual_path = optimal_path * (1 + sev * 0.45 + max(0, -gain) * 0.5 + replans * 0.018 + collisions * 0.11)
                    efficiency = max(0.35, min(1.0, optimal_path / actual_path))
                    mission_time = actual_path / max(0.35, 1.55 - sev * 0.55) + recoveries * 4.5 + replans * 2.4
                    compute_latency = max(3, n.gauss(18 + len(planner) * 0.9 + sev * 40 - max(gain,0)*20, 3))
                    sensor_conf = max(0.05, min(1.0, 0.98 - sev * 0.78 - diff * 0.12 + max(gain,0) * 0.38 + recoveries * 0.012 + n.uniform(-0.03,0.03)))
                    confidence = max(0.03, min(0.995, 0.28 * sensor_conf + 0.25 * efficiency + 0.27 * (1 - min(1, p95_loc / 3.5)) + 0.20 * (1 - min(1, collisions/3))))
                    success = int(n.random() < success_prob and collisions < 2 and confidence > 0.22)
                    failure = 'none'
                    if not success:
                        if collisions >= 2: failure = 'collision_or_near_collision'
                        elif p95_loc > 2.5: failure = 'localization_divergence'
                        elif sensor_conf < 0.32: failure = 'sensor_blackout'
                        else: failure = 'planner_timeout_or_recovery_failure'
                    autonomy_score = 100 * (0.34 * success + 0.20 * efficiency + 0.18 * confidence + 0.15 * max(0, 1 - collisions/3) + 0.13 * max(0, 1 - p95_loc/3.2))
                    row = {
                        'mission_id': f'MV-{mission_id:05d}', 'scenario': scenario, 'planner': planner, 'condition': condition,
                        'seed': seed, 'success': success, 'collision_count': collisions, 'near_misses': near_misses,
                        'recovery_events': recoveries, 'replans': replans, 'path_efficiency': round(efficiency,4),
                        'optimal_path_m': round(optimal_path,3), 'actual_path_m': round(actual_path,3), 'mission_time_s': round(mission_time,3),
                        'compute_latency_ms': round(compute_latency,3), 'sensor_confidence': round(sensor_conf,4),
                        'autonomy_confidence': round(confidence,4), 'localization_rmse_m': round(localization_rmse,4),
                        'localization_p95_m': round(p95_loc,4), 'autonomy_score': round(autonomy_score,3), 'failure_mode': failure,
                    }
                    rows.append(row); mission_id += 1
    csv_path = out / 'full_stack_mission_results.csv'
    with csv_path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader(); writer.writerows(rows)
    success_rate = mean(r['success'] for r in rows)
    collision_rate = mean(r['collision_count'] for r in rows)
    conf = mean(r['autonomy_confidence'] for r in rows)
    p95 = sorted(r['localization_p95_m'] for r in rows)[int(len(rows)*0.95)]
    near = mean(1 if r['near_misses'] > 0 else 0 for r in rows)
    summary = {
        'missions': len(rows), 'scenarios': len(SCENARIOS), 'planners': len(PLANNERS), 'conditions': len(CONDITIONS),
        'success_rate': round(success_rate,4), 'collision_rate_per_mission': round(collision_rate,4),
        'mean_path_efficiency': round(mean(r['path_efficiency'] for r in rows),4),
        'mean_autonomy_confidence': round(conf,4), 'p95_localization_error_m': round(p95,4), 'near_miss_rate': round(near,4),
        'mean_compute_latency_ms': round(mean(r['compute_latency_ms'] for r in rows),4),
        'release_decision': 'approved-for-shadow-autonomy-evaluation' if success_rate >= 0.86 and collision_rate <= 0.25 and conf >= 0.62 else 'lab-validation-required',
        'deterministic_seed': 20260510,
    }
    (out / 'full_stack_summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    (out / 'benchmark_manifest.json').write_text(json.dumps({'scenarios': SCENARIOS, 'planners': PLANNERS, 'conditions': CONDITIONS, 'seeds_per_cell': seeds}, indent=2), encoding='utf-8')
    return summary
