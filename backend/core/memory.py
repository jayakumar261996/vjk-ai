"""Persistent conversation memory backed by SQLite."""

from pathlib import Path

from backend.database.connection import get_connection


class ChatMemory:
    def __init__(self, database_path: Path | None = None) -> None:
        self.database_path = database_path
        with get_connection(database_path) as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    conversation_id TEXT NOT NULL,
                    role TEXT NOT NULL CHECK (role IN ('user', 'assistant')),
                    content TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
                )
                """
            )
            connection.execute(
                """
                CREATE INDEX IF NOT EXISTS idx_messages_conversation
                ON messages (conversation_id, id)
                """
            )

    def get_history(
        self, conversation_id: str, limit: int | None = None
    ) -> list[dict[str, str]]:
        if not conversation_id.strip():
            raise ValueError("conversation_id must not be empty.")
        if limit is not None and limit <= 0:
            raise ValueError("limit must be greater than zero.")

        query = (
            "SELECT role, content FROM messages "
            "WHERE conversation_id = ? ORDER BY id"
        )
        parameters: tuple[str | int, ...] = (conversation_id,)
        if limit is not None:
            query = (
                "SELECT role, content FROM ("
                "SELECT role, content, id FROM messages "
                "WHERE conversation_id = ? ORDER BY id DESC LIMIT ?"
                ") ORDER BY id"
            )
            parameters = (conversation_id, limit)

        with get_connection(self.database_path) as connection:
            rows = connection.execute(query, parameters).fetchall()
        return [{"role": row["role"], "content": row["content"]} for row in rows]

    def add_turn(
        self, conversation_id: str, user_message: str, assistant_message: str
    ) -> None:
        if not conversation_id.strip():
            raise ValueError("conversation_id must not be empty.")
        if not user_message.strip() or not assistant_message.strip():
            raise ValueError("Conversation messages must not be empty.")

        with get_connection(self.database_path) as connection:
            connection.executemany(
                "INSERT INTO messages (conversation_id, role, content) VALUES (?, ?, ?)",
                [
                    (conversation_id, "user", user_message),
                    (conversation_id, "assistant", assistant_message),
                ],
            )

    def clear(self, conversation_id: str) -> None:
        if not conversation_id.strip():
            raise ValueError("conversation_id must not be empty.")
        with get_connection(self.database_path) as connection:
            connection.execute(
                "DELETE FROM messages WHERE conversation_id = ?", (conversation_id,)
            )
