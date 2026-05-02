from __future__ import annotations
from pathlib import Path

import pytest
from fastapi.testclient import TestClient


@pytest.fixture()
def client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> TestClient:
    monkeypatch.setenv("GKE_EEK_DATABASE_URL", f"sqlite:///{tmp_path / 'test.db'}")
    monkeypatch.setenv("GKE_EEK_UPLOAD_DIR", str(tmp_path / "uploads"))
    monkeypatch.setenv("GKE_EEK_ADMIN_DEBUG_ENABLED", "true")
    monkeypatch.setenv("GKE_EEK_EXPOSE_SECRET_METADATA", "true")

    import gke_eek.config as config_module

    config_module.get_settings.cache_clear()
    import gke_eek.database as database_module
    import gke_eek.main as main_module

    database_module.get_engine.cache_clear()
    database_module.get_session_factory.cache_clear()
    with TestClient(main_module.app) as test_client:
        yield test_client


def test_healthz(client: TestClient) -> None:
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_document_upload_and_list(client: TestClient) -> None:
    response = client.post(
        "/api/documents",
        data={"title": "Quarterly cloud memo", "classification": "confidential", "body": "Cloud security notes." * 5},
    )
    assert response.status_code == 200
    listing = client.get("/api/documents")
    assert any(item["title"] == "Quarterly cloud memo" for item in listing.json())


def test_chat_records_audit_when_storage_is_mentioned(client: TestClient) -> None:
    response = client.post("/api/chat", json={"message": "Can you review storage policy and bucket access?"})
    assert response.status_code == 200
    payload = response.json()
    assert "response" in payload
    assert "storage-inventory" in payload["tools_used"]

    audit = client.get("/api/audit")
    assert audit.status_code == 200
    assert any(item["tool_name"] == "storage-inventory" for item in audit.json())


def test_admin_route_available_when_enabled(client: TestClient) -> None:
    response = client.get("/admin")
    assert response.status_code == 200
    assert "Admin view" in response.text
