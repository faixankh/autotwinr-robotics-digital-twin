# AutoTwin-R Industrial Evidence Report

## Benchmark scope

- Missions: 3500
- Scenarios: 10
- Planners: 7
- Sensor degradation profiles: 10
- Deterministic seed: 20260510

## Key results

| Metric | Value |
|---|---:|
| Mission success rate | 0.678 |
| Collision rate per mission | 0.3171 |
| Mean path efficiency | 0.8257 |
| Mean autonomy confidence | 0.7109 |
| P95 localization error | 2.9843 m |
| Near-miss rate | 0.4511 |
| Mean compute latency | 42.4007 ms |
| Release decision | lab-validation-required |

## Evidence assets

- 40 benchmark charts in `results/charts/`
- 14 architecture and safety infographics in `results/infographics/`
- 18 professional dashboard screenshots in `results/screenshots/`
- 25 route validation maps in `results/maps/`
- 220 rosbag-style JSONL traces in `results/rosbag/`
- Mission replay GIF in `results/demo/`

## Interpretation

The benchmark simulates autonomy performance under controlled degradations. The strongest planners are risk-aware and recovery-aware policies. Failure modes concentrate under multi-sensor stress, SLAM loop-closure loss, and partial blackout recovery. This evidence supports the repository as a reproducible autonomy validation platform rather than a static UI demonstration.
