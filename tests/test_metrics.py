from autotwinr.evaluation.metrics import MissionMetrics, release_gate


def test_autonomy_score_bounds():
    m = MissionMetrics(True, 0.91, 0, 1, 0.88, 0.3)
    assert 0 <= m.autonomy_score <= 100


def test_release_gate_promotes_good_benchmark():
    assert release_gate(0.9, 0.2, 0.8) == 'approved-for-shadow-autonomy-evaluation'
