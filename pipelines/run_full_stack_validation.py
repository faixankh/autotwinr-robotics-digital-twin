from __future__ import annotations
import argparse, json
from autotwinr.benchmark.full_stack import simulate_full_stack

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run the deterministic AutoTwin-R autonomy validation benchmark suite.')
    parser.add_argument('--seeds', type=int, default=5, help='Seeds per scenario/planner/condition cell.')
    parser.add_argument('--output-dir', default='results/simulation')
    args = parser.parse_args()
    summary = simulate_full_stack(args.output_dir, seeds=args.seeds)
    print(json.dumps(summary, indent=2))
