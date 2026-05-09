from autotwinr.simulation.runner import run_benchmark

if __name__ == '__main__':
    summary = run_benchmark(rounds=3)
    print(summary)
