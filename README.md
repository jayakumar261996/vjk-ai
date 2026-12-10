# VJK AI

A command-line personal assistant with Gemini and local Ollama providers and
SQLite-backed conversation history.

See [PROJECT_GUIDE.md](PROJECT_GUIDE.md) for the folder structure, request
workflow, Windows setup, and command reference.
For local model setup and use, see [LOCAL_OLLAMA_GUIDE.md](LOCAL_OLLAMA_GUIDE.md).

## Setup

1. Create and activate a Python 3.10+ virtual environment.
2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env`. For Gemini, set `GEMINI_API_KEY`. For Ollama,
   set `AI_PROVIDER=ollama` and make sure Ollama is running with the selected
   model available.
4. Check the configuration and run the assistant:

   ```powershell
   python check_environment.py
   python run.py
   ```

The SQLite database is created automatically at `data/vjk_ai.db`. Override the
provider with `AI_PROVIDER`, and configure models, timeout, Ollama URL, or
database location with the variables shown in `.env.example`. The `clear`
command removes only the current CLI conversation's stored history.

## Tests

Run the unit tests without making external API calls:

```powershell
python -m unittest discover -s tests -v
```
