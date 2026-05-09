# AutoTwin-R Evidence Report

AutoTwin-R is a deterministic robotics digital-twin benchmark for navigation, sensor degradation, recovery behavior, and autonomy readiness evaluation.

## Benchmark summary

| Metric | Value |
|---|---:|
| Missions evaluated | 180 |
| Scenarios | 6 |
| Sensor degradation profiles | 7 |
| Planners | astar, dijkstra, rrt_star |
| Mission success rate | 86.11% |
| Mean path efficiency | 81.65% |
| Collision rate / mission | 0.378 |
| Mean autonomy confidence | 64.71% |
| Release decision | approved-for-shadow-autonomy-evaluation |

## Evidence assets

- `results/charts/`: 20 benchmark charts.
- `results/infographics/`: 8 architecture and evaluation diagrams.
- `results/screenshots/`: 12 dashboard screenshots.
- `results/maps/`: generated route maps for each scenario.
- `results/rosbag/`: topic-style JSONL telemetry traces.
- `results/demo/autotwinr_mission_replay.gif`: digital-twin mission replay.

## Credibility note

The project uses deterministic synthetic simulation data. The benchmark proves robotics software architecture, evaluation design, and reproducible autonomy analysis. It does not claim certified hardware safety or real-world performance.
