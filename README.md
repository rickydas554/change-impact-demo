# Change Impact Demo

Sample FastAPI application with Kubernetes, Helm, and Terraform configurations for demonstrating pre-deployment change impact analysis.
## Local health checks

Start the sample service with `python src/app.py`, then check its health and metadata endpoints:

```sh
curl -fsS http://127.0.0.1:8000/health
curl -fsS http://127.0.0.1:8000/api/v1/info
```
