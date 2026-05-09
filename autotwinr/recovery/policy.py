from __future__ import annotations
from dataclasses import dataclass

@dataclass
class RecoveryDecision:
    action: str
    reason: str
    confidence_after_action: float

class RecoveryPolicy:
    def __init__(self, stop_threshold: float = 0.38, replan_threshold: float = 0.62) -> None:
        self.stop_threshold = stop_threshold
        self.replan_threshold = replan_threshold

    def decide(self, confidence: float, localization_error: float, collision_risk: float) -> RecoveryDecision:
        if confidence < self.stop_threshold or localization_error > 2.0:
            return RecoveryDecision('controlled_stop', 'confidence or localization safety boundary exceeded', min(confidence + 0.12, 1.0))
        if collision_risk > 0.6:
            return RecoveryDecision('local_backup_and_replan', 'collision risk exceeded local safety threshold', min(confidence + 0.08, 1.0))
        if confidence < self.replan_threshold:
            return RecoveryDecision('global_replan_with_sensor_fallback', 'degraded confidence below replanning threshold', min(confidence + 0.06, 1.0))
        return RecoveryDecision('continue', 'confidence within autonomy envelope', confidence)
