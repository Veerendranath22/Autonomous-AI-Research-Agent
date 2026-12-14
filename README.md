# Autonomous AI Research Agent

An autonomous multi-agent research system that plans a question, gathers information, validates sources, checks contradictions, and synthesizes a final answer.

## What it demonstrates

- Multi-agent task decomposition
- Source validation and credibility scoring
- Contradiction detection through a Devil's Advocate agent
- Synthesis with a confidence value
- Research traces and stress-testing documentation

## Agent flow

1. Director breaks the main question into sub-questions.
2. Researcher gathers findings from available sources.
3. Validator evaluates source credibility.
4. Devil's Advocate looks for contradictions and weak assumptions.
5. Synthesizer combines validated findings into a final response.

## Repository structure

- agents/ - agent implementations
- core/ - graph and shared state
- docs/ - architecture and stress-testing notes
- prompts/ - prompt templates
- main.py - example entry point
- logs/ - runtime trace location

## Configuration

Create a local .env file for any required credentials. Never commit real credentials. Use .env.example as the template.

## Running locally

1. Create and activate a Python virtual environment.
2. Install the dependencies listed in requirements.txt.
3. Add local environment variables to .env.
4. Run: python main.py

## Security note

This repository is intended for research and learning. Review tool permissions, validate external sources, and keep credentials outside version control.