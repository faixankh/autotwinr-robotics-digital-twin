from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class SensorCondition:
    name: str
    lidar: float
    camera: float
    imu: float
    depth: float
    noise: float
    dropout: float
    severity: float

CONDITIONS = {
    'nominal': SensorCondition('nominal', 0.99, 0.98, 0.98, 0.97, 0.02, 0.00, 0.02),
    'lidar_dropout': SensorCondition('lidar_dropout', 0.58, 0.96, 0.95, 0.94, 0.08, 0.24, 0.32),
    'camera_blur_low_light': SensorCondition('camera_blur_low_light', 0.92, 0.47, 0.95, 0.88, 0.09, 0.12, 0.38),
    'imu_bias_drift': SensorCondition('imu_bias_drift', 0.93, 0.90, 0.48, 0.88, 0.12, 0.08, 0.42),
    'depth_noise': SensorCondition('depth_noise', 0.86, 0.90, 0.91, 0.44, 0.14, 0.10, 0.40),
    'multi_sensor_stress': SensorCondition('multi_sensor_stress', 0.63, 0.55, 0.62, 0.50, 0.20, 0.30, 0.62),
    'partial_blackout_recovery': SensorCondition('partial_blackout_recovery', 0.42, 0.38, 0.72, 0.37, 0.24, 0.42, 0.74),
}

def fused_sensor_confidence(condition: SensorCondition) -> float:
    return 0.30 * condition.lidar + 0.22 * condition.camera + 0.23 * condition.imu + 0.25 * condition.depth
