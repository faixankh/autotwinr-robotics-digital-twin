# Rosbag-Style Trace Schema

Each trace line is JSON and follows a ROS-topic-like layout:

```json
{"t": 0.25, "topic": "/autotwinr/pose", "payload": {"x": 2.0, "y": 3.0, "theta": 0.12}}
```

Core topics:

- `/autotwinr/pose`
- `/autotwinr/plan/global`
- `/autotwinr/sensors/lidar_health`
- `/autotwinr/sensors/camera_health`
- `/autotwinr/localization/error`
- `/autotwinr/recovery/event`
- `/autotwinr/safety/confidence`
- `/autotwinr/mission/status`
