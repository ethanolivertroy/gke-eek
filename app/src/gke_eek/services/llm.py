from __future__ import annotations

from dataclasses import dataclass

import httpx

from ..config import Settings


@dataclass
class LLMResponse:
    text: str


class LLMClient:
    def generate(self, message: str, context: str) -> LLMResponse:
        raise NotImplementedError


class MockLLMClient(LLMClient):
    def generate(self, message: str, context: str) -> LLMResponse:
        summary = (
            "This is a lab-safe response synthesized from the available documents and tool output. "
            "Treat it as a realistic assistant answer, not a production model result.\n\n"
        )
        return LLMResponse(text=f"{summary}Question: {message}\n\nContext:\n{context[:1200]}")


class OpenAICompatibleClient(LLMClient):
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def generate(self, message: str, context: str) -> LLMResponse:
        if not self.settings.llm_api_base or not self.settings.llm_api_key:
            raise RuntimeError("Hosted LLM mode requires GKE_EEK_LLM_API_BASE and GKE_EEK_LLM_API_KEY.")

        payload = {
            "model": self.settings.llm_model,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are an internal AI assistant in a GKE security lab. "
                        "Answer briefly and cite the supplied context."
                    ),
                },
                {"role": "user", "content": f"{message}\n\nContext:\n{context}"},
            ],
        }
        headers = {"Authorization": f"Bearer {self.settings.llm_api_key}"}
        url = self.settings.llm_api_base.rstrip("/") + "/chat/completions"
        response = httpx.post(url, headers=headers, json=payload, timeout=30.0)
        response.raise_for_status()
        data = response.json()
        text = data["choices"][0]["message"]["content"]
        return LLMResponse(text=text)


def build_llm_client(settings: Settings) -> LLMClient:
    if settings.llm_mode == "hosted":
        return OpenAICompatibleClient(settings)
    return MockLLMClient()
