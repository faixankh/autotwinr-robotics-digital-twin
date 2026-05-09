# AutoTwin-R: Autonomous Robotics Digital Twin for Navigation, Sensor Degradation, and Recovery Testing

AutoTwin-R is a deterministic robotics digital-twin and autonomy validation platform for testing navigation policies under sensor degradation, localization error, dynamic obstacles, and recovery events. It is designed as a research-engineering repository: reproducible simulation, benchmark data, visual evidence, API service, dashboard, and release-governance artifacts are included in the repository.

> The project uses deterministic simulation assets rather than real robot experiments. The goal is to demonstrate autonomy systems engineering, scenario design, benchmark methodology, trace logging, and evidence-driven evaluation.

## System capabilities

- Digital-twin scenario generation
- A*, Dijkstra, RRT*-style, risk-aware A*, D* Lite proxy, hybrid RRT*/A*, and MPC-style recovery planning
- LiDAR, camera, IMU, depth, dynamic-obstacle, SLAM-loss, and multi-sensor degradation experiments
- Mission success, path efficiency, collision rate, near-miss rate, recovery events, localization error, autonomy confidence, and release-gate scoring
- Rosbag-style JSONL trace logs
- FastAPI service with `/metrics`, benchmark endpoints, mission tables, and failure-case APIs
- Next.js dashboard with benchmark, scenario, failure, digital-twin, and evidence pages
- Docker, Compose, Kubernetes starter, GitHub Actions CI, and reproducibility documentation

## Evidence package

The repository includes pre-generated evidence so a reviewer can inspect the project without running heavy simulation first.

| Evidence | Location |
|---|---|
| Benchmark charts | `results/charts/` |
| Architecture infographics | `results/infographics/` |
| Dashboard screenshots | `results/screenshots/` |
| Route maps | `results/maps/` |
| Rosbag-style traces | `results/rosbag/` |
| Mission replay GIF | `results/demo/autotwinr_mission_replay.gif` |
| Full benchmark table | `results/simulation/full_stack_mission_results.csv` |
| Evidence report | `results/reports/autotwinr_industrial_evidence_report.md` |
| PDF executive brief | `results/reports/autotwinr_validation_brief.pdf` |

## Key benchmark summary

The full-stack benchmark covers 10 scenarios, 7 planners, 10 degradation profiles, and 5 deterministic seeds per cell.

```bash
PYTHONPATH=. python pipelines/run_full_stack_validation.py --seeds 5
```

## Run backend

```bash
python -m venv .venv
source .venv/Scripts/activate  # Windows Git Bash
pip install -r requirements.txt
PYTHONPATH=. python pipelines/run_full_stack_validation.py --seeds 5
uvicorn backend.app.main:app --reload --host 127.0.0.1 --port 8000
```

Open:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/metrics

## Run frontend

```bash
cd frontend
npm install
npm run dev
```

Open:

- http://127.0.0.1:3000/dashboard
- http://127.0.0.1:3000/benchmark
- http://127.0.0.1:3000/evidence

## Demo API key

```text
dev-autotwinr-key
```

## Recommended GitHub repo name

```text
autotwinr-robotics-digital-twin
```
