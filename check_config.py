
from backend.config import load_settings


def main():

    print("=" * 50)
    print("VJK AI - CONFIGURATION CHECK")
    print("=" * 50)

    try:
        settings = load_settings()

        print("\nAI Configuration:")
        print("Provider:", settings.provider)
        print("Gemini Model:", settings.gemini_model)
        print(
            "Gemini API Key:",
            "Configured"
            if settings.gemini_api_key
            else "Missing"
        )

        print("\nOllama Configuration:")
        print("URL:", settings.ollama_base_url)
        print("Model:", settings.ollama_model)

        print("\nDatabase Configuration:")
        print("Path:", settings.database_path)
        print(
            "Database Exists:",
            settings.database_path.exists()
        )

        print("\nRequest Configuration:")
        print(
            "Timeout:",
            settings.request_timeout,
            "seconds"
        )

        print("\n[PASS] Configuration loaded successfully.")

    except Exception as error:
        print("\n[FAIL]", error)


if __name__ == "__main__":
    main()
