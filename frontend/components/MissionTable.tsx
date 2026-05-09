import { missions } from '@/lib/data';
export function MissionTable() {
  return <table className="table"><thead><tr><th>Scenario</th><th>Planner</th><th>Condition</th><th>Success</th><th>Score</th></tr></thead><tbody>{missions.slice(0,10).map((m:any)=><tr key={m.mission_id}><td>{m.scenario}</td><td>{m.planner}</td><td>{m.condition}</td><td>{m.success ? 'yes' : 'no'}</td><td>{m.autonomy_score}</td></tr>)}</tbody></table>;
}
