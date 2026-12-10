"""Check local dependencies and required provider configuration."""

import importlib.util
import sys


def main() -> int:
    required_modules = ("dotenv", "psutil")
    missing = [
        module
        for module in required_modules
        if importlib.util.find_spec(module) is None
    ]
    if missing:
        print("Missing dependencies:", ", ".join(missing))
        print("Install them with: pip install -r requirements.txt")
        return 1

    from backend.config import load_settings
    from backend.core.memory import ChatMemory

    settings = load_settings()
    if settings.provider == "gemini" and not settings.gemini_api_key:
        print("GEMINI_API_KEY is missing from .env or the environment.")
        return 1

    ChatMemory(settings.database_path)
    print(f"Configuration OK (provider: {settings.provider}).")
    print(f"Database ready: {settings.database_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
