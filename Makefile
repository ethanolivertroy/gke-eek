PYTHON ?= python3
RUN_PYTHON := $(if $(wildcard .venv/bin/python),.venv/bin/python,$(PYTHON))

.PHONY: test app

test:
	PYTHONPATH=app/src $(RUN_PYTHON) -m pytest tests/test_app.py

app:
	PYTHONPATH=app/src $(RUN_PYTHON) -m uvicorn gke_eek.main:app --reload
