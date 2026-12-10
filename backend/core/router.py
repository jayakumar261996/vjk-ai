"""Provider selection for the assistant."""

from backend.config import Settings
from backend.providers import GeminiProvider, OllamaProvider


def build_provider(settings: Settings) -> GeminiProvider | OllamaProvider:
    if settings.provider == "gemini":
        return GeminiProvider(
            settings.gemini_api_key,
            settings.gemini_model,
            settings.request_timeout,
        )
    if settings.provider == "ollama":
        return OllamaProvider(
            settings.ollama_base_url,
            settings.ollama_model,
            settings.request_timeout,
        )
    raise ValueError(f"Unsupported AI provider: {settings.provider}")
