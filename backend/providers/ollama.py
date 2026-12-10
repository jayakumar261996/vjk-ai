"""Local Ollama chat provider."""

import json
import urllib.error
import urllib.request
from typing import Any

from backend.providers.gemini import ProviderError


class OllamaProvider:
    def __init__(
        self, base_url: str, model: str, timeout: float = 60
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout

    def generate(self, history: list[dict[str, str]]) -> str:
        messages = [
            {"role": "system", "content": "You are VJK AI, a helpful personal assistant."}
        ]
        messages.extend(
            {"role": item["role"], "content": item["content"]} for item in history
        )
        request = urllib.request.Request(
            f"{self.base_url}/api/chat",
            data=json.dumps(
                {"model": self.model, "messages": messages, "stream": False}
            ).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                result: Any = json.load(response)
        except urllib.error.HTTPError as error:
            details = error.read().decode("utf-8", errors="replace")
            raise ProviderError(
                f"Ollama returned HTTP {error.code}: {details}"
            ) from error
        except urllib.error.URLError as error:
            raise ProviderError(
                f"Could not connect to Ollama at {self.base_url}: {error.reason}"
            ) from error
        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            raise ProviderError("Ollama returned an invalid JSON response.") from error

        try:
            answer = result["message"]["content"]
        except (KeyError, TypeError) as error:
            raise ProviderError("Ollama response did not contain a message.") from error
        if not isinstance(answer, str) or not answer.strip():
            raise ProviderError("Ollama returned an empty response.")
        return answer
