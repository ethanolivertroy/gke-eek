# Repository Guidelines

## Project Structure & Module Organization

- `app/` contains the sample AI workload. Python source lives in `app/src/gke_eek/`, with API routes in `main.py`, config in `config.py`, SQLAlchemy models in `models.py`, and service logic under `services/`.
- `app/src/gke_eek/templates/` and `app/src/gke_eek/static/` hold the HTML, CSS, and JavaScript for the lightweight UI.
- `tests/` contains pytest coverage for the app. Add new API and regression tests here.
- `infra/` contains the Terraform stack for GCP APIs, networking, GKE, IAM, and optional Helm deployment.
- `charts/gke-eek/` contains the Helm chart and scenario toggles for insecure cluster states.
- `docs/` contains deployment notes, validation steps, and scenario walkthroughs.

## Build, Test, and Development Commands

- `python3 -m venv .venv && .venv/bin/pip install -e 'app[dev]'`: create a local environment and install the app plus test dependencies.
- `make test`: run the app test suite with `PYTHONPATH=app/src`.
- `make app`: start the FastAPI app locally with live reload.
- `cd infra && terraform init && terraform plan`: initialize and review the GKE lab plan.
- `helm install gke-eek ./charts/gke-eek --namespace research-lab --create-namespace`: deploy the chart manually when not using Terraform-managed Helm.

## Coding Style & Naming Conventions

- Use 4-space indentation for Python and keep imports grouped standard-library, third-party, then local.
- Follow existing naming: `snake_case` for functions, modules, and variables; `PascalCase` for Pydantic and SQLAlchemy classes.
- Keep FastAPI handlers thin; put chat, tool, and LLM logic in `app/src/gke_eek/services/`.
- Match current YAML and Terraform style: lowercase keys, small reusable values blocks, and descriptive variable names.
- No formatter or linter is wired yet; keep changes consistent with existing files and avoid unrelated reformatting.

## Testing Guidelines

- Use `pytest` for app coverage. Name tests `test_<behavior>` and keep fixtures in `tests/conftest.py` or the test module when local.
- Add tests for new routes, scenario toggles, and failure cases that affect startup, secrets, or audit behavior.
- Run `make test` before opening a PR. If Terraform or Helm changes cannot be executed locally, note that in the PR.

## Commit & Pull Request Guidelines

- This repository has no committed history yet, so there is no inherited commit convention. Use short, imperative commit subjects, for example: `Add workload identity scenario toggle`.
- Keep commits focused by subsystem when possible: app, infra, chart, or docs.
- PRs should include a brief summary, test evidence, any manual validation steps, and screenshots only when UI output changes.

## Security & Configuration Tips

- Never commit real cloud credentials, API keys, or populated `terraform.tfvars`.
- Keep the lab disposable and non-production. Use mocked data and the `GKE_EEK_` environment variables for local overrides.
