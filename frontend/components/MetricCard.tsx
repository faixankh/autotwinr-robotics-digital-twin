export function MetricCard({label,value,caption}:{label:string;value:string;caption:string}) {
  return <div className="card"><h3>{label}</h3><div className="metric">{value}</div><p style={{color:'#64748b',lineHeight:1.55}}>{caption}</p></div>;
}
