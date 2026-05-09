from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class SafetyDecision:
    decision: str
    confidence: float
    rationale: list[str]


def autonomy_release_gate(success_rate: float, collision_rate: float, confidence: float, p95_localization_error: float, near_miss_rate: float) -> SafetyDecision:
    rationale = []
    if success_rate < 0.86:
        rationale.append('mission success below shadow-evaluation threshold')
    if collision_rate > 0.22:
        rationale.append('collision rate above release threshold')
    if confidence < 0.62:
        rationale.append('autonomy confidence below operational threshold')
    if p95_localization_error > 2.2:
        rationale.append('localization tail risk above tolerance')
    if near_miss_rate > 0.40:
        rationale.append('near-miss rate requires recovery-policy tuning')
    if not rationale:
        return SafetyDecision('approved-for-shadow-autonomy-evaluation', round(min(0.98, 0.70 + success_rate * 0.21), 4), ['all safety release constraints satisfied'])
    if success_rate > 0.78 and collision_rate < 0.35:
        return SafetyDecision('approved-for-lab-only-validation', round(max(0.35, confidence - 0.1), 4), rationale)
    return SafetyDecision('blocked-pending-failure-analysis', round(max(0.12, confidence - 0.25), 4), rationale)
