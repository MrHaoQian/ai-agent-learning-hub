# AI Agent Fundamentals

[简体中文全文](agent-basics.zh-CN.md)

## A working definition

An AI agent is a software system that uses a model to interpret a goal, choose among available actions, and use feedback from its environment to make progress. The model is only one component: tools, state, policies, and evaluation matter just as much.

## The basic loop

```text
User goal
   ↓
Instructions + context + state
   ↓
Model decides: answer or request an action
   ↓
Policy checks the proposed action
   ↓
Tool executes (if allowed)
   ↓
Observation is added to state
   └──────────────→ model continues
```

A robust implementation needs a maximum step count, timeouts, error handling, and a clear stopping condition.

## Workflow vs. agent

- **Workflow:** the application controls a mostly predefined sequence of steps.
- **Agent:** the model has bounded discretion to choose the next action based on the current state.

Many useful systems combine both: deterministic orchestration around a few agentic decisions.

## Core building blocks

| Component | Responsibility |
| --- | --- |
| Model | Interprets context and proposes responses or actions |
| Instructions | Defines role, objective, constraints, and output format |
| Tools | Provide controlled access to external capabilities |
| State | Holds task progress and relevant observations |
| Memory | Retains selected information across steps or sessions |
| Policy | Determines which actions are allowed and when approval is needed |
| Evaluation | Measures whether the system works reliably |

## First design checklist

- What exact task should the agent complete?
- What does success look like, and how will it be measured?
- Which tools are necessary? Can any be read-only?
- What data may the agent access?
- Which actions require human approval?
- What happens when a tool fails or returns untrusted content?
- How does the agent know when to stop?

## Safety basics

Treat tool output and retrieved documents as data, not instructions. Validate tool arguments, restrict permissions, protect secrets, limit execution time and cost, and require human confirmation before irreversible or high-impact actions.
