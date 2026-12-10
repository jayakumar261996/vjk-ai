import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from backend.config import Settings
from backend.core.agent import Agent


class AgentTests(unittest.TestCase):
    def test_agent_reuses_conversation_history_and_can_clear_it(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            settings = Settings(
                provider="gemini",
                gemini_api_key="dummy",
                gemini_model="test-model",
                ollama_base_url="http://localhost:11434",
                ollama_model="llama3.2",
                database_path=Path(temp_dir) / "memory.db",
                request_timeout=1,
            )
            provider = Mock()
            provider.generate.side_effect = ["First answer", "Second answer"]
            with patch("backend.core.agent.build_provider", return_value=provider):
                agent = Agent(settings)
                self.assertEqual(agent.ask("First question"), "First answer")
                self.assertEqual(agent.ask("Follow-up"), "Second answer")

                self.assertEqual(
                    provider.generate.call_args_list[1].args[0],
                    [
                        {"role": "user", "content": "First question"},
                        {"role": "assistant", "content": "First answer"},
                        {"role": "user", "content": "Follow-up"},
                    ],
                )
                agent.clear_memory()

            self.assertEqual(agent.memory.get_history(agent.conversation_id), [])


if __name__ == "__main__":
    unittest.main()
