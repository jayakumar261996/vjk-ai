# """Application configuration loaded from environment variables and .env."""

# import os
# from dataclasses import dataclass
# from pathlib import Path

# from dotenv import load_dotenv

# PROJECT_ROOT = Path(__file__).resolve().parent.parent
# load_dotenv(PROJECT_ROOT / ".env")


# @dataclass(frozen=True)
# class Settings:
#     provider: str
#     gemini_api_key: str | None
#     gemini_model: str
#     ollama_base_url: str
#     ollama_model: str
#     database_path: Path
#     request_timeout: float


# def load_settings() -> Settings:
#     provider = os.getenv("AI_PROVIDER", "gemini").strip().lower()
#     if provider not in {"gemini", "ollama"}:
#         raise ValueError("AI_PROVIDER must be either 'gemini' or 'ollama'.")

#     timeout = float(os.getenv("AI_REQUEST_TIMEOUT", "60"))
#     if timeout <= 0:
#         raise ValueError("AI_REQUEST_TIMEOUT must be greater than zero.")

#     database_path = Path(
#         os.getenv("VJK_AI_DATABASE", str(PROJECT_ROOT / "data" / "vjk_ai.db"))
#     ).expanduser()

#     return Settings(
#         provider=provider,
#         gemini_api_key=os.getenv("GEMINI_API_KEY") or None,
#         gemini_model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
#         ollama_base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip(
#             "/"
#         ),
#         ollama_model=os.getenv("OLLAMA_MODEL", "llama3.2"),
#         database_path=database_path,
#         request_timeout=timeout,
#     )


"""Application configuration loaded from environment variables and .env."""

import os
import math
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")


@dataclass(frozen=True)
class Settings:

    provider: str
    gemini_api_key: str | None = field(repr=False)
    gemini_model: str
    ollama_base_url: str
    ollama_model: str
    database_path: Path
    request_timeout: float


def load_settings() -> Settings:

    # AI provider configuration
    provider = os.getenv(
        "AI_PROVIDER", "gemini"
    ).strip().lower()

    if provider not in {"gemini", "ollama"}:
        raise ValueError(
            "AI_PROVIDER must be either "
            "'gemini' or 'ollama'."
        )

    # Gemini API configuration
    gemini_api_key = os.getenv(
        "GEMINI_API_KEY", ""
    ).strip() or None

    gemini_model = os.getenv(
        "GEMINI_MODEL", "gemini-3.5-flash-lite"
    ).strip()

    if provider == "gemini" and not gemini_api_key:
        raise ValueError(
            "GEMINI_API_KEY is missing in .env."
        )

    if not gemini_model:
        raise ValueError(
            "GEMINI_MODEL cannot be empty."
        )

    # Ollama configuration
    ollama_base_url = os.getenv(
        "OLLAMA_BASE_URL",
        "http://127.0.0.1:11434"
    ).strip().rstrip("/")

    ollama_model = os.getenv(
        "OLLAMA_MODEL",
        "qwen2.5:0.5b"
    ).strip()

    # Request timeout configuration
    timeout = float(
        os.getenv("AI_REQUEST_TIMEOUT", "60")
    )

    if not math.isfinite(timeout) or timeout <= 0:
        raise ValueError(
            "AI_REQUEST_TIMEOUT must be a "
            "positive finite number."
        )

    # Database configuration
    database_path = Path(
        os.getenv(
            "VJK_AI_DATABASE",
            str(PROJECT_ROOT / "data" / "vjk_ai.db")
        )
    ).expanduser()

    if not database_path.is_absolute():
        database_path = PROJECT_ROOT / database_path

    database_path = database_path.resolve()

    # Create database directory if missing
    database_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    return Settings(
        provider=provider,
        gemini_api_key=gemini_api_key,
        gemini_model=gemini_model,
        ollama_base_url=ollama_base_url,
        ollama_model=ollama_model,
        database_path=database_path,
        request_timeout=timeout,
    )
