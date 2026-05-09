from pathlib import Path
from autotwinr.benchmark.full_stack import simulate_full_stack


def test_full_stack_benchmark_writes_summary(tmp_path: Path):
    summary = simulate_full_stack(tmp_path, seeds=1)
    assert summary['missions'] == 700
    assert 0 <= summary['success_rate'] <= 1
    assert (tmp_path / 'full_stack_mission_results.csv').exists()
    assert (tmp_path / 'full_stack_summary.json').exists()
