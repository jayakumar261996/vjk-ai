import io
import json
import unittest
from unittest.mock import patch

from backend.providers.gemini import GeminiProvider, ProviderError


class GeminiProviderTests(unittest.TestCase):
    def test_generate_sends_history_and_returns_text(self) -> None:
        payload = {
            "candidates": [
                {"content": {"parts": [{"text": "Hello "}, {"text": "there"}]}}
            ]
        }
        response = io.BytesIO(json.dumps(payload).encode("utf-8"))
        provider = GeminiProvider("test-key", "test-model")
        history = [{"role": "user", "content": "Hi"}]

        with patch("urllib.request.urlopen", return_value=response) as urlopen:
            answer = provider.generate(history)

        self.assertEqual(answer, "Hello there")
        request = urlopen.call_args.args[0]
        request_body = json.loads(request.data.decode("utf-8"))
        self.assertEqual(request_body["contents"][0]["parts"][0]["text"], "Hi")
        self.assertEqual(request.headers["X-goog-api-key"], "test-key")

    def test_missing_api_key_is_reported_without_network_call(self) -> None:
        provider = GeminiProvider(None, "test-model")

        with self.assertRaisesRegex(ProviderError, "GEMINI_API_KEY"):
            provider.generate([{"role": "user", "content": "Hi"}])


if __name__ == "__main__":
    unittest.main()
