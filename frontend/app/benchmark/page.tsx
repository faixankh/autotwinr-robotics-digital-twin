import { Shell, Panel, MetricCard } from '@/components/Shell';

export default function BenchmarkPage() {
  return (
    <Shell>
      <div className="space-y-8">
        <div>
          <p className="text-sm font-semibold text-slate-500">FULL-STACK VALIDATION</p>
          <h1 className="text-4xl font-semibold tracking-tight text-slate-950">Benchmark Suite</h1>
          <p className="mt-3 max-w-3xl text-slate-600">3,500 deterministic missions across planners, scenarios, and sensor degradation profiles.</p>
        </div>
        <div className="grid gap-4 md:grid-cols-4">
          <MetricCard label="Missions" value="3,500" caption="scenario x planner x fault x seed" />
          <MetricCard label="Planners" value="7" caption="baseline to recovery-aware" />
          <MetricCard label="Fault profiles" value="10" caption="sensor and autonomy stressors" />
          <MetricCard label="Charts" value="40" caption="generated evidence assets" />
        </div>
        <Panel title="Planner degradation matrix"><img className="rounded-2xl border border-slate-200" src="/../results/charts/11_planner_degradation_matrix.png" alt="planner degradation matrix" /></Panel>
      </div>
    </Shell>
  );
}
