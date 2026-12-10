"""SQLite connection setup."""

import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Generator

from backend.config import load_settings


@contextmanager
def get_connection(
    database_path: Path | None = None,
) -> Generator[sqlite3.Connection, None, None]:
    path = database_path or load_settings().database_path
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        with connection:
            yield connection
    finally:
        connection.close()
