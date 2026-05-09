import json
from pathlib import Path

summary = json.loads(Path('results/simulation/benchmark_summary.json').read_text())
print(json.dumps(summary, indent=2))
