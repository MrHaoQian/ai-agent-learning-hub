# AI Agent Learning Hub

[简体中文全文](README.zh-CN.md)

> A practical, structured learning hub for building AI agents — from fundamentals to production-ready systems.

[简体中文](#中文说明) | [English](#english)

## What is this?

This repository collects clear notes, runnable examples, architecture patterns, and hands-on projects for learning and building AI agents. It is designed to evolve alongside the rapidly changing agent ecosystem.

## Learning path

1. **Foundations** — LLMs, tool calling, structured outputs, planning, memory, and agent loops.
2. **Single-agent systems** — Build agents that reason, use tools, observe results, and recover from errors.
3. **Frameworks** — Explore LangGraph, LlamaIndex, AutoGen, and CrewAI; understand when a framework is useful.
4. **Knowledge & memory** — RAG, embeddings, vector search, short-term and long-term memory.
5. **Protocols & tools** — MCP, API integrations, browser/computer tools, and safe tool execution.
6. **Multi-agent systems** — Delegation, coordination, shared state, and evaluation.
7. **Production** — Testing, tracing, observability, security, cost and latency control, deployment.

## Repository structure

```text
.
├── docs/
│   ├── fundamentals/       # Core concepts and design patterns
│   ├── frameworks/         # Framework notes and comparisons
│   ├── mcp/                # Model Context Protocol
│   └── roadmap.md          # Suggested learning sequence
├── examples/
│   ├── python/             # Minimal runnable examples
│   └── workflows/          # Agent workflow patterns
├── projects/               # End-to-end practice projects
├── resources/              # Curated papers, docs, and references
└── README.md
```

## Quick start

You can start without installing anything:

1. Read [Agent fundamentals](docs/fundamentals/agent-basics.md).
2. Follow the [learning roadmap](docs/roadmap.md).
3. Pick a small task and define the agent's tools, inputs, outputs, and success criteria.
4. Implement the smallest useful loop, then add memory, planning, and multi-agent coordination only when needed.

For Python examples, use Python 3.10+ and create an isolated environment:

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
```

## Core design principles

- **Start simple:** prefer deterministic workflows before adding autonomous behavior.
- **Keep tools explicit:** define schemas, permissions, timeouts, and error handling.
- **Make behavior observable:** log tool calls, decisions, latency, and failures.
- **Evaluate continuously:** use representative tasks and measurable success criteria.
- **Design for safety:** apply least privilege, validate inputs, and require confirmation for consequential actions.
- **Protect secrets:** keep API keys in environment variables or a secret manager; never commit them.

## Contributing

Issues and pull requests are welcome. Good contributions include:
- Clear explanations with references.
- Small examples that can be run and tested.
- Framework comparisons based on concrete criteria.
- Evaluation datasets and reproducible experiments.

Please avoid committing credentials, personal data, or proprietary material.

## 中文说明

这是一个面向实践的 AI Agent 学习与开发知识库，覆盖基础概念、单智能体、多智能体、主流框架、MCP、RAG、工具调用、评估与生产部署。

建议按照学习路线循序渐进：先理解 Agent 的基本循环，再构建单 Agent，之后学习工具、记忆、工作流和多 Agent。不要为了使用框架而使用框架；优先选择最简单、可测试、可观测的方案。

## License

No license has been added yet. Until a license is chosen, default copyright restrictions apply.

## First runnable project

Start with the [Tool-Using AI Agent](projects/tool-using-agent/README.md): a Python CLI agent powered by an OpenAI-compatible model, with safe calculator and local-time tools, bounded tool calls, and unit tests.
