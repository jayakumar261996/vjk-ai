# VJK AI

A local-first personal AI assistant with a command-line interface, Gemini and
Ollama providers, and SQLite-backed conversation history.

## Project goals

- Run language models locally with Ollama.
- Keep persistent conversation memory in SQLite.
- Build extensible AI agents and tools.
- Explore coding and document-analysis assistance.

These are project goals; the current implementation is a CLI assistant. The
Ollama provider sends prompts to the Ollama server configured on your machine.

## Setup

1. Create and activate a Python 3.10+ virtual environment.
2. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env`. For Gemini, set `GEMINI_API_KEY`. For local
   Ollama, set `AI_PROVIDER=ollama` and make sure Ollama is running with the
   selected model available.
4. Check the configuration and run the assistant:

   ```powershell
   python check_config.py
   python check_environment.py
   python run.py
   ```

The SQLite database is created automatically at `data/vjk_ai.db`. The `clear`
command removes the current CLI conversation's stored history; `exit` quits.

For folder structure, request workflow, and Windows commands, see
[PROJECT_GUIDE.md](PROJECT_GUIDE.md). For running a model locally with Ollama,
see [LOCAL_OLLAMA_GUIDE.md](LOCAL_OLLAMA_GUIDE.md).

## Tests

Run the unit tests without making external API calls:

```powershell
python -m unittest discover -s tests -v
```
