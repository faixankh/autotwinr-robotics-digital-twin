# Architecture

AutoTwin-R is organized as a deterministic autonomy digital twin.

1. Scenario generator creates occupancy maps and mission definitions.
2. Sensor twin injects LiDAR, camera, depth and IMU degradation.
3. Planning core compares A*, Dijkstra and RRT*.
4. Recovery policy triggers replanning, local backup, sensor fallback and controlled stop.
5. Evaluation layer computes mission success, path efficiency, collision rate, confidence, localization error and autonomy score.
6. Rosbag-style logger produces JSONL telemetry.
7. FastAPI exposes summaries and benchmark execution.
8. Next.js dashboard presents operational views and evidence.
