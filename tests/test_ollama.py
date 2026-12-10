import io
import json
import unittest
from unittest.mock import patch

from backend.providers.ollama import OllamaProvider


class OllamaProviderTests(unittest.TestCase):
    def test_generate_sends_chat_history_and_returns_text(self) -> None:
        response = io.BytesIO(
            json.dumps({"message": {"content": "Local answer"}}).encode("utf-8")
        )
        provider = OllamaProvider("http://localhost:11434/", "test-model")
        history = [
            {"role": "user", "content": "Hi"},
            {"role": "assistant", "content": "Hello"},
        ]

        with patch("urllib.request.urlopen", return_value=response) as urlopen:
            answer = provider.generate(history)

        self.assertEqual(answer, "Local answer")
        request = urlopen.call_args.args[0]
        self.assertEqual(request.full_url, "http://localhost:11434/api/chat")
        body = json.loads(request.data.decode("utf-8"))
        self.assertEqual(body["model"], "test-model")
        self.assertEqual(body["messages"][1:], history)
        self.assertFalse(body["stream"])


if __name__ == "__main__":
    unittest.main()
