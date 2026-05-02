# Sample AI App

This application is intentionally small. It provides a realistic-enough enterprise AI workload for the GKE security lab without turning the repository into an AI framework project.

## Features

- Simple chat interface
- Seeded internal documents
- Mocked tool execution with audit trail
- Scenario-aware configuration banners
- Optional debug route to simulate exposed admin surfaces

## Local development

```bash
cd app
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
uvicorn gke_eek.main:app --reload
```

Then open `http://127.0.0.1:8000`.
