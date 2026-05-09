from __future__ import annotations
from dataclasses import dataclass
import math
import numpy as np

@dataclass
class LocalizationRun:
    method: str
    rmse_m: float
    p95_error_m: float
    lost_track_events: int
    consistency_score: float


def simulate_localization(condition_severity: float, dynamic_obstacles: int, seed: int = 7) -> list[LocalizationRun]:
    rng = np.random.default_rng(seed)
    methods = {
        'wheel_odometry': (0.62, 0.38),
        'ekf_lidar_imu': (0.28, 0.18),
        'particle_filter': (0.22, 0.22),
        'graph_slam_proxy': (0.16, 0.13),
    }
    runs = []
    for name, (base, noise) in methods.items():
        err = abs(rng.normal(base + condition_severity * 1.9 + dynamic_obstacles / 140, noise))
        p95 = err * rng.uniform(1.8, 2.5)
        lost = int(max(0, rng.poisson(condition_severity * 1.7 + dynamic_obstacles / 70 - (0.8 if name == 'graph_slam_proxy' else 0.0))))
        consistency = max(0.0, min(1.0, 1.0 - err / 3.2 - lost * 0.08))
        runs.append(LocalizationRun(name, round(float(err),4), round(float(p95),4), lost, round(float(consistency),4)))
    return runs
