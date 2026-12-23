# AI Agent Learning Roadmap

[简体中文全文](roadmap.zh-CN.md)

A project-based path. Each stage should produce a small artifact you can explain, run, and evaluate.

## Stage 1 — Understand the agent loop
- Learn the roles of model, instructions, context, tools, and environment.
- Distinguish a deterministic workflow from an autonomous agent.
- Build a simple loop: receive task → decide → call tool → observe → respond.
- Deliverable: a command-line agent with one safe, read-only tool.

## Stage 2 — Tool use and structured outputs
- Define tools with explicit input schemas and descriptions.
- Validate arguments and handle timeouts, retries, and tool errors.
- Add allowlists and confirmation for consequential actions.
- Deliverable: an agent that calls two tools and handles invalid input.

## Stage 3 — State, memory, and knowledge
- Separate conversation state from durable memory.
- Learn embeddings, retrieval, chunking, and RAG evaluation.
- Track provenance and freshness of retrieved information.
- Deliverable: a document Q&A assistant with cited source passages.

## Stage 4 — Workflows and frameworks
- Model steps, branching, retries, checkpoints, and human approval.
- Explore LangGraph and other frameworks only after understanding the underlying patterns.
- Deliverable: a resumable research workflow with an approval step.

## Stage 5 — MCP and integrations
- Understand MCP clients, servers, tools, resources, and prompts.
- Connect an agent to a local test server.
- Apply least-privilege access and inspect tool outputs.
- Deliverable: an agent using one MCP server safely.

## Stage 6 — Multi-agent collaboration
- Compare manager/worker, handoff, and peer collaboration patterns.
- Define agent roles and bounded responsibilities.
- Measure coordination overhead against a single-agent baseline.
- Deliverable: a small multi-agent workflow with a shared task record.

## Stage 7 — Evaluation and production
- Build task-specific test cases and a repeatable evaluation set.
- Trace model calls, tool calls, latency, token usage, and failures.
- Test prompt injection, data leakage, and permission boundaries.
- Deliverable: an evaluated agent with documented limitations and deployment instructions.

## Suggested weekly cadence
1. Read one concept and summarize it in your own words.
2. Implement the smallest runnable example.
3. Add tests for success, failure, and edge cases.
4. Record what worked, what failed, and what you would change.
