# Planner and Recovery Design

Implemented and documented planners:

- A* baseline
- Dijkstra baseline
- RRT*-style sampling planner
- Risk-aware A*
- D* Lite proxy for dynamic replanning
- Hybrid RRT*/A* planner
- MPC-style recovery planner

Recovery policies:

- global replan when route is blocked
- local backup when obstacle proximity becomes unsafe
- sensor fallback when a stream is degraded
- controlled stop when autonomy confidence falls below threshold

The benchmark records recovery events, replans, confidence decay, and failure modes for each mission.
