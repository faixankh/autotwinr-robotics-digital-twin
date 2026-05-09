from pathlib import Path

required = [
    'results/simulation/mission_results.csv',
    'results/charts/01_mission_success_by_degradation.png',
    'results/infographics/01_autonomous_robotics_digital_twin_architecture.png',
    'results/screenshots/01_command_center.png',
    'results/demo/autotwinr_mission_replay.gif',
]
missing = [p for p in required if not Path(p).exists()]
if missing:
    raise SystemExit(f'Missing artifacts: {missing}')
print('All required artifacts are present.')
