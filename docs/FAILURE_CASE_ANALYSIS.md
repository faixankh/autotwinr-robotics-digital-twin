# Failure Case Analysis

The platform does not hide failures. It labels them and maps each class to evidence and corrective action.

| Failure | Meaning | Corrective action |
|---|---|---|
| Collision near dynamic obstacle | Local obstacle interaction failure | Increase local safety margin and dynamic tracking rate |
| Localization divergence | Pose confidence collapsed | Activate robust fusion and lower autonomy gate |
| Planner timeout | Route generation exceeded bound | Switch fallback planner or lower map resolution |
| Sensor blackout | Multiple sensors degraded simultaneously | Controlled stop and operator review |
| Recovery exhausted | Recovery policy failed to restore confidence | Replay scenario and adjust policy budget |
