from __future__ import annotations
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.core.security import require_api_key
from backend.app.services.results import read_summary, read_missions, read_failures, read_scenario_manifest, list_assets
from autotwinr.simulation.runner import run_benchmark
from autotwinr.benchmark.full_stack import simulate_full_stack

app = FastAPI(title='AutoTwin-R Autonomy Validation API', version='2.0.0')
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])

@app.get('/health')
def health() -> dict:
    return {'status': 'healthy', 'service': 'autotwinr-api', 'version': '2.0.0'}

@app.get('/metrics')
def metrics() -> str:
    summary = read_summary()
    return '\n'.join([
        f"autotwinr_missions_total {summary.get('missions', 0)}",
        f"autotwinr_success_rate {summary.get('success_rate', 0)}",
        f"autotwinr_collision_rate_per_mission {summary.get('collision_rate_per_mission', 0)}",
        f"autotwinr_autonomy_confidence_mean {summary.get('mean_autonomy_confidence', summary.get('mean_confidence', 0))}",
        f"autotwinr_p95_localization_error_m {summary.get('p95_localization_error_m', 0)}",
    ])

@app.get('/api/v1/summary')
def summary() -> dict:
    return read_summary()

@app.get('/api/v1/missions')
def missions(limit: int = 50) -> list[dict]:
    return read_missions(limit)

@app.get('/api/v1/failures')
def failures(limit: int = 100) -> list[dict]:
    return read_failures(limit)

@app.get('/api/v1/scenarios')
def scenarios() -> dict:
    return read_scenario_manifest()

@app.get('/api/v1/assets')
def assets() -> dict:
    return list_assets()

@app.post('/api/v1/benchmark/run', dependencies=[Depends(require_api_key)])
def run(rounds: int = 2) -> dict:
    return run_benchmark(rounds=rounds)

@app.post('/api/v1/benchmark/full-stack', dependencies=[Depends(require_api_key)])
def run_full_stack(seeds: int = 5) -> dict:
    return simulate_full_stack(seeds=seeds)
