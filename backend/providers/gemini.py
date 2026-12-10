"""Google Gemini generateContent provider."""

import json
import urllib.error
import urllib.request
from typing import Any


class ProviderError(RuntimeError):
    """Raised when a model provider cannot return a response."""


class GeminiProvider:
    def __init__(self, api_key: str | None, model: str, timeout: float = 60) -> None:
        self.api_key = api_key
        self.model = model
        self.timeout = timeout

    def generate(self, history: list[dict[str, str]]) -> str:
        if not self.api_key:
            raise ProviderError(
                "Missing GEMINI_API_KEY. Add it to the .env file or environment."
            )

        contents = [
            {
                "role": "model" if item["role"] == "assistant" else item["role"],
                "parts": [{"text": item["content"]}],
            }
            for item in history
        ]
        payload = {
            "systemInstruction": {
                "parts": [
                    {
                        "text": (
                            "You are VJK AI, a helpful personal assistant. "
                            "Answer clearly and accurately, and say when uncertain."
                        )
                    }
                ]
            },
            "contents": contents,
            "generationConfig": {"temperature": 0.7, "maxOutputTokens": 1024},
        }
        request = urllib.request.Request(
            (
                "https://generativelanguage.googleapis.com/v1beta/models/"
                f"{self.model}:generateContent"
            ),
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": self.api_key,
            },
            method="POST",
        )

        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                result: Any = json.load(response)
        except urllib.error.HTTPError as error:
            details = error.read().decode("utf-8", errors="replace")
            raise ProviderError(
                f"Gemini API returned HTTP {error.code}: {details}"
            ) from error
        except urllib.error.URLError as error:
            raise ProviderError(f"Could not connect to Gemini: {error.reason}") from error
        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            raise ProviderError("Gemini returned an invalid JSON response.") from error

        try:
            candidate = result["candidates"][0]
            parts = candidate["content"]["parts"]
            answer = "".join(part.get("text", "") for part in parts)
        except (KeyError, IndexError, TypeError) as error:
            feedback = result.get("promptFeedback", {}) if isinstance(result, dict) else {}
            detail = (
                feedback.get("blockReason", "no response")
                if isinstance(feedback, dict)
                else "no response"
            )
            raise ProviderError(f"Gemini response contained {detail}.") from error

        if not answer.strip():
            raise ProviderError("Gemini returned an empty response.")
        return answer
