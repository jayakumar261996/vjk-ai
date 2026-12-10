# VJK AI Project Guide

This guide describes the project layout, how a message flows through the code,
and how to install and run VJK AI on Windows.

## Folder structure

```text
vjk-ai/
├── backend/
│   ├── config.py                 # Loads settings from environment and .env
│   ├── core/
│   │   ├── agent.py              # Coordinates provider calls and memory
│   │   ├── memory.py             # Saves and retrieves chat history
│   │   └── router.py             # Chooses Gemini or Ollama
│   ├── database/
│   │   └── connection.py         # Opens and closes SQLite connections
│   ├── providers/
│   │   ├── gemini.py             # Gemini API client
│   │   └── ollama.py             # Local Ollama API client
│   └── tools/
│       └── system_info.py        # Read-only local system information helper
├── data/
│   └── vjk_ai.db                 # Created automatically for chat history
├── tests/
│   ├── test_agent.py
│   ├── test_gemini.py
│   ├── test_memory.py
│   └── test_ollama.py
├── .env                          # Local settings and API key; do not commit
├── .env.example                  # Template for local settings
├── .gitignore
├── agent.py                      # Compatibility launcher
├── check_config.py               # Displays loaded configuration status
├── check_environment.py          # Checks dependencies and initializes DB
├── requirements.txt              # Python packages to install
├── run.py                        # Main command-line entry point
└── README.md
```

The virtual environment (`.venv/`), Python cache folders, and the SQLite
database are local/generated files and are excluded from source control.

## Message workflow

1. `run.py` creates an `Agent` and reads a message from the command line.
2. `Agent` gets earlier messages for the conversation from `ChatMemory`.
3. `router.py` selects the configured provider:
   - `gemini.py` sends the conversation to Google's Gemini API.
   - `ollama.py` sends the conversation to the local Ollama server.
4. The provider returns a response. If the call succeeds, `Agent` saves both
   the user message and assistant response in SQLite.
5. The CLI prints the response. Enter `clear` to clear the current
   conversation, or `exit` to quit.

The command-line conversation uses the same conversation ID on later launches,
so saved history is available the next time it runs. The
`backend/tools/system_info.py` helper is available for local system details;
the current CLI does not invoke it automatically.

## Install and configure (Windows PowerShell)

From the project directory:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and configure a provider:

- **Gemini:** leave `AI_PROVIDER=gemini` and set `GEMINI_API_KEY` to your key.
- **Ollama:** set `AI_PROVIDER=ollama`, make sure Ollama is installed and
  running, and set `OLLAMA_MODEL` to a model available locally.

The optional settings and their defaults are listed in `.env.example`.
For detailed local-model installation, configuration, and troubleshooting, see
[LOCAL_OLLAMA_GUIDE.md](LOCAL_OLLAMA_GUIDE.md).

## Run

Check configuration and dependencies, then start the assistant:

```powershell
python check_config.py
python check_environment.py
python run.py
```

`python agent.py` is also supported as a compatibility command. The first run
creates `data/vjk_ai.db` automatically. The CLI accepts `clear` and `exit`
commands.

## Run tests

Tests use mocked provider responses and do not call the live Gemini or Ollama
services:

```powershell
python -m unittest discover -s tests -v
```
