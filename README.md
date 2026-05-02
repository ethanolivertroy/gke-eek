# gke-eek

`gke-eek` is a deliberately misconfigured GKE lab for cloud and Kubernetes security research. The repo provisions an isolated Google Kubernetes Engine environment, deploys a simple AI sample app, and documents scenario-driven exercises focused on IAM, workload identity, RBAC, network policy, admin exposure, and secret handling.

The AI workload is intentionally simple. It exists to make the lab feel like a modern internal deployment without turning the project into an AI framework exercise.

## Repository layout

- `app/`: FastAPI sample AI app with document upload, chat, audit trail, and optional debug surface.
- `tests/`: pytest coverage for the app's HTTP and debug flows.
- `infra/`: Terraform for project APIs, network, GKE, storage, IAM, and optional chart deployment.
- `charts/`: Helm chart with insecure-by-design scenario toggles for the app deployment.
- `docs/`: Deployment notes, validation flow, and scenario guides.
- `Makefile`: Quick local commands for app startup and test execution.

## Core scenarios

1. Overprivileged workload identity exposes cloud data.
2. Public admin exposure widens access to internal app controls.
3. Weak Kubernetes RBAC expands blast radius after workload compromise.
4. Insecure secret handling leaks provider or database credentials.
5. Missing network policy makes east-west movement easier.

## Quick start

```bash
python3 -m venv .venv
.venv/bin/pip install -e 'app[dev]'
make test
make app
```

## Safety model

- This repo is for isolated, disposable, non-production research environments only.
- The app defaults to a mock LLM adapter so it runs without external services.
- SQLite is used locally so the sample workload starts without extra infrastructure.
- External integrations are mocked or seeded.

## Next steps

1. Review [deployment guidance](/Users/ethantroy/Git/Github/gke-eek/docs/deployment.md).
2. Review [lab documentation](/Users/ethantroy/Git/Github/gke-eek/docs/README.md).
3. Configure Terraform variables for your GCP project.
4. Provision the GKE lab and deploy the chart.
5. Run one scenario at a time and validate the expected evidence.
