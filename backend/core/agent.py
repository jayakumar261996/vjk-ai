"""Assistant orchestration."""

from backend.config import Settings, load_settings
from backend.core.memory import ChatMemory
from backend.core.router import build_provider
from backend.providers import GeminiProvider, OllamaProvider


class Agent:
    def __init__(
        self,
        settings: Settings | None = None,
        conversation_id: str | None = None,
    ) -> None:
        self.settings = settings or load_settings()
        self.conversation_id = (
            conversation_id if conversation_id is not None else "default"
        )
        self.memory = ChatMemory(self.settings.database_path)
        self.provider: GeminiProvider | OllamaProvider = build_provider(self.settings)

    def ask(self, message: str) -> str:
        user_message = message.strip()
        if not user_message:
            raise ValueError("Message must not be empty.")

        history = self.memory.get_history(self.conversation_id)
        answer = self.provider.generate(
            history + [{"role": "user", "content": user_message}]
        )
        self.memory.add_turn(self.conversation_id, user_message, answer)
        return answer

    def clear_memory(self) -> None:
        self.memory.clear(self.conversation_id)
