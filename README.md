# Enterprise IT Service Assistant

FastAPI-based assistant for enterprise IT service requests, with an agent, knowledge base and tool integrations (Ollama client included).

## Project layout

The application code lives in the `Enterprise_IT_Service_Assistant/` subfolder:

```
Enterprise_IT_Service_Assistant/
├── app/              # agent.py, knowledge.py, tools.py, config.py, main.py
├── data/             # Knowledge / reference data
├── static/           # Frontend assets
├── tests/            # Tests
├── requirements.txt
├── run.py            # Entry point
└── .env.example      # Copy to .env and fill in locally — never commit .env
```

## Run locally

```bash
git clone https://github.com/bharathgurujala/Enterprise_IT_Service_Assistant.git
cd Enterprise_IT_Service_Assistant/Enterprise_IT_Service_Assistant
pip install -r requirements.txt
cp .env.example .env   # then fill in your local values
python run.py
```

## Ollama prerequisite

The assistant calls a local Ollama server (default `http://localhost:11434`, set `OLLAMA_BASE_URL` in `.env` to change it). Install Ollama, start it, and pull the two default models before running the app:

```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

`CHAT_MODEL` and `EMBED_MODEL` in `.env` override these defaults.

## Run tests

The unit tests in `Enterprise_IT_Service_Assistant/tests/` cover the tool layer (asset and ticket lookup, support teams, incident drafts) and need no API key or running server:

```bash
cd Enterprise_IT_Service_Assistant
python -m unittest discover -s tests -v
```
