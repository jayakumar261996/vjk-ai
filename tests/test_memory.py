import tempfile
import unittest
from pathlib import Path

from backend.core.memory import ChatMemory


class ChatMemoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temp_dir.name) / "memory.db"
        self.memory = ChatMemory(self.database_path)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_turns_are_persistent_and_isolated_by_conversation(self) -> None:
        self.memory.add_turn("first", "Hello", "Hi there")
        self.memory.add_turn("second", "Other chat", "Other answer")

        reopened = ChatMemory(self.database_path)
        self.assertEqual(
            reopened.get_history("first"),
            [
                {"role": "user", "content": "Hello"},
                {"role": "assistant", "content": "Hi there"},
            ],
        )
        self.assertEqual(len(reopened.get_history("second")), 2)

    def test_limit_returns_the_most_recent_messages_in_order(self) -> None:
        self.memory.add_turn("first", "One", "One reply")
        self.memory.add_turn("first", "Two", "Two reply")

        self.assertEqual(
            self.memory.get_history("first", limit=2),
            [
                {"role": "user", "content": "Two"},
                {"role": "assistant", "content": "Two reply"},
            ],
        )

    def test_clear_only_removes_the_selected_conversation(self) -> None:
        self.memory.add_turn("first", "Hello", "Hi")
        self.memory.add_turn("second", "Keep this", "Still here")

        self.memory.clear("first")

        self.assertEqual(self.memory.get_history("first"), [])
        self.assertEqual(len(self.memory.get_history("second")), 2)

    def test_rejects_empty_messages_and_invalid_limits(self) -> None:
        with self.assertRaises(ValueError):
            self.memory.add_turn("first", " ", "answer")
        with self.assertRaises(ValueError):
            self.memory.get_history("first", limit=0)


if __name__ == "__main__":
    unittest.main()
