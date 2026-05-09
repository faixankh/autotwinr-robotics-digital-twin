from __future__ import annotations
import csv
import json
from pathlib import Path

RESULTS = Path('results')

def _json(path: Path) -> dict:
    return json.loads(path.read_text(encoding='utf-8'))

def read_summary() -> dict:
    advanced = RESULTS / 'simulation' / 'full_stack_summary.json'
    if advanced.exists():
        return _json(advanced)
    return _json(RESULTS / 'simulation' / 'benchmark_summary.json')

def read_missions(limit: int = 50) -> list[dict]:
    advanced = RESULTS / 'simulation' / 'full_stack_mission_results.csv'
    path = advanced if advanced.exists() else RESULTS / 'simulation' / 'mission_results.csv'
    with path.open(encoding='utf-8') as f:
        return list(csv.DictReader(f))[:limit]

def read_failures(limit: int = 100) -> list[dict]:
    rows = read_missions(limit=5000)
    return [r for r in rows if r.get('failure_mode', 'none') != 'none'][:limit]

def read_scenario_manifest() -> dict:
    path = RESULTS / 'simulation' / 'benchmark_manifest.json'
    if path.exists():
        return _json(path)
    return _json(RESULTS / 'simulation' / 'scenario_catalog.json')

def list_assets() -> dict:
    return {
        'charts': sorted(str(p) for p in (RESULTS / 'charts').glob('*.png')),
        'screenshots': sorted(str(p) for p in (RESULTS / 'screenshots').glob('*.png')),
        'infographics': sorted(str(p) for p in (RESULTS / 'infographics').glob('*.png')),
        'maps': sorted(str(p) for p in (RESULTS / 'maps').glob('*.png')),
        'reports': sorted(str(p) for p in (RESULTS / 'reports').glob('*')),
        'rosbag': sorted(str(p) for p in (RESULTS / 'rosbag').glob('*.jsonl'))[:50],
        'simulation': sorted(str(p) for p in (RESULTS / 'simulation').glob('*')),
    }
