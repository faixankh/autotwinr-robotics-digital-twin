# API

| Endpoint | Method | Description |
|---|---|---|
| `/health` | GET | Service status |
| `/metrics` | GET | Prometheus-style metrics |
| `/api/v1/summary` | GET | Benchmark summary |
| `/api/v1/missions` | GET | Mission table |
| `/api/v1/assets` | GET | Evidence asset index |
| `/api/v1/benchmark/run` | POST | Runs a small deterministic benchmark; requires `x-api-key` |
