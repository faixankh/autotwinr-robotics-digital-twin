# Deployment

## Docker

```bash
docker compose up --build
```

## Backend only

```bash
uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
```

## Kubernetes

```bash
kubectl apply -f deploy/kubernetes/autotwinr.yaml
```
