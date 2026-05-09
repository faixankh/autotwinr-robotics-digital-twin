from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class MissionMetrics:
    success: bool
    path_efficiency: float
    collisions: int
    recovery_events: int
    confidence_score: float
    localization_error_m: float

    @property
    def autonomy_score(self) -> float:
        return round(100 * (
            0.37 * float(self.success)
            + 0.22 * self.path_efficiency
            + 0.19 * self.confidence_score
            + 0.12 * max(0.0, 1 - self.localization_error_m / 2.2)
            + 0.10 * max(0.0, 1 - self.collisions / 4)
        ), 2)

def release_gate(success_rate: float, collision_rate: float, confidence: float) -> str:
    if success_rate >= 0.86 and collision_rate <= 0.60 and confidence >= 0.62:
        return 'approved-for-shadow-autonomy-evaluation'
    if success_rate >= 0.78 and collision_rate <= 0.9:
        return 'rerun-with-expanded-stress-suite'
    return 'not-ready-for-release'
