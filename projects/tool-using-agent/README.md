# Tool-Using AI Agent (Python)

[简体中文全文](README.zh-CN.md)

A minimal but real AI agent that uses an OpenAI-compatible chat model and calls local tools. It is intentionally small enough to understand end to end.

## What it can do

- Answer questions using a configured OpenAI model.
- Decide when to call tools and consume their results.
- Use a safe calculator and local current-time tool.
- Limit tool-call rounds and validate tool arguments.
- Run without any framework so the agent loop stays visible.

## Requirements

- Python 3.10+
- An API key for a model provider that supports the OpenAI Chat Completions API and tool calling.

## Setup

From this directory:

    python -m venv .venv

Activate it:

    # macOS / Linux
    source .venv/bin/activate

    # Windows PowerShell
    .venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

Create your local environment file:

    cp .env.example .env

On Windows PowerShell:

    Copy-Item .env.example .env

Edit .env and set OPENAI_API_KEY. Never commit your real .env file.

## Run

    python main.py

Try asking:
- What is 12345 multiplied by 678?
- What time is it now?
- Calculate (18 + 24) / 7, then explain the result.

Run tests without an API key:

    python -m unittest discover -s tests -v

## Configuration

| Variable | Required | Default | Meaning |
| --- | --- | --- | --- |
| OPENAI_API_KEY | Yes | — | Provider API key |
| OPENAI_MODEL | No | gpt-4o-mini | Chat model with tool-calling support |
| OPENAI_BASE_URL | No | — | Optional compatible API endpoint |
| MAX_TOOL_ROUNDS | No | 5 | Maximum tool-call rounds per user turn |

If your provider uses a different model name, set OPENAI_MODEL accordingly. For a compatible endpoint, set OPENAI_BASE_URL.

## Project structure

    tool-using-agent/
    ├── main.py
    ├── agent.py
    ├── tools.py
    ├── requirements.txt
    ├── .env.example
    └── tests/
        └── test_tools.py

## How the agent loop works

1. The user message and system instructions are sent to the model.
2. The model either returns a normal answer or requests a tool call.
3. The application validates the tool name and JSON arguments.
4. The selected local tool runs and its result is appended to the conversation.
5. The model receives the tool result and continues, up to the configured limit.

The model does not execute Python or arbitrary shell commands. Only the two explicitly registered tools can run.

## Safety notes

- The calculator parses a restricted arithmetic expression tree; it does not use eval.
- The time tool reads the local system clock and does not access the network.
- Unknown tools and malformed arguments are rejected.
- Tool rounds are capped to prevent runaway loops.
- API keys are loaded from environment variables and must remain private.

## Limitations

This starter project has no persistent memory, web browsing, or multi-agent orchestration. Add those only after the basic loop is understood and tested.
