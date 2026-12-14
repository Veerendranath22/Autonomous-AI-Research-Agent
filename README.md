# Autonomous AI Research Agent

An autonomous multi-agent research prototype that plans a question, gathers web evidence, validates sources, checks contradictions, and synthesizes a structured answer with a confidence score.

## What it demonstrates

- Multi-agent task decomposition
- Web research through Tavily
- Source validation and contradiction review
- LLM-based synthesis through Groq
- Research traces and confidence scoring
- Optional Streamlit interface

## Agent flow

1. Director breaks the question into sub-questions.
2. Researcher gathers evidence from Tavily.
3. Validator evaluates source credibility.
4. Devil's Advocate reviews contradictions and assumptions.
5. Synthesizer creates the final structured answer.

## Repository structure

- `agents/` — agent implementations
- `core/` — graph, shared state and in-memory retrieval
- `docs/` — architecture and testing notes
- `prompts/` — prompt templates
- `ui/` — optional Streamlit interface
- `main.py` — command-line entry point

## Run locally

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Create a local `.env` file:

```env
TAVILY_API_KEY=your_tavily_key
GROQ_API_KEY=your_groq_key
```

Run a research question:

```bash
python main.py "Is AI replacing jobs or creating new ones?"
```

Run the optional interface:

```bash
streamlit run ui/app.py
```

## Current scope

This is a learning-focused prototype. Retrieval is currently in-memory, external API keys are required for web research and synthesis, and the project should be tested in a fresh environment before being described as production-ready.

## Security

Never commit `.env`, API keys, databases or runtime logs. The repository ignore rules are configured for these local artifacts.
