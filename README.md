# AI Assistant

A small Python command-line assistant starter.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run

```powershell
python -m app.main
```

Type `exit` or `quit` to stop the assistant. Add provider credentials to `.env` when connecting an LLM provider.

## Test

```powershell
pytest
```
