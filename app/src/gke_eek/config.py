from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


APP_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA_DIR = APP_ROOT / "data"
DEFAULT_UPLOAD_DIR = APP_ROOT / "uploads"
DEFAULT_SEED_PATH = Path(__file__).resolve().parent / "data" / "seed_documents.json"


class Settings(BaseSettings):
    app_name: str = "GKE EEK AI Workbench"
    environment: str = "development"
    database_url: str = f"sqlite:///{DEFAULT_DATA_DIR / 'gke_eek.db'}"
    upload_dir: Path = DEFAULT_UPLOAD_DIR
    seed_documents_path: Path = DEFAULT_SEED_PATH
    llm_mode: str = "mock"
    llm_model: str = "mock-gpt"
    llm_api_base: str | None = None
    llm_api_key: str | None = None
    lab_scenario_profile: str = "baseline"
    admin_debug_enabled: bool = False
    enable_tool_execution: bool = True
    expose_secret_metadata: bool = False
    app_identity: str = "lab-ai-reader"
    service_tier: str = "internal"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="GKE_EEK_",
        extra="ignore",
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
