# Industrial Validation Protocol

This repository now separates three layers of evidence:

1. **Digital twin simulation evidence** - deterministic mission runs across planners, environments, and sensor degradation conditions.
2. **Autonomy stack evidence** - planner efficiency, localization proxy, recovery events, mission confidence, and failure taxonomy.
3. **Release-governance evidence** - benchmark gates, traceability, rosbag-style logs, and reproducibility manifests.

The project intentionally uses deterministic Python simulation instead of requiring ROS 2/Gazebo on every reviewer machine. The architecture mirrors ROS-style topics and rosbag-style event logs so the same validation logic can be ported to ROS 2.

## Validation matrix

- 10 environments
- 7 planning policies
- 10 sensor-degradation profiles
- 5 deterministic seeds per cell
- 3,500 mission records in the full benchmark table

## Safety gates

A candidate planner/scenario profile is promoted only when mission success, collision rate, autonomy confidence, near-miss rate, and localization tail risk satisfy the release policy.
