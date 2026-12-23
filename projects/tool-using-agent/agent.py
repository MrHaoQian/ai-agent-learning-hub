"""A small, bounded tool-calling agent using the Chat Completions API."""

import json
import os

from tools import TOOL_DEFINITIONS, run_tool


SYSTEM_PROMPT = """You are a helpful AI assistant.
You may use the provided tools when they improve accuracy.
Use the calculator for arithmetic instead of mental calculation.
The current-time tool reports the machine's local time.
Never claim a tool ran unless you received its result.
If a tool fails, explain the problem honestly and continue when possible.
Keep answers clear and concise."""


class Agent:
    def __init__(self, client=None, model=None, max_tool_rounds=None):
        api_key = os.getenv("OPENAI_API_KEY")
        if client is None and not api_key:
            raise RuntimeError(
                "OPENAI_API_KEY is missing. Copy .env.example to .env and add your API key."
            )

        if client is None:
            from openai import OpenAI

            base_url = os.getenv("OPENAI_BASE_URL") or None
            client = OpenAI(api_key=api_key, base_url=base_url)

        self.client = client
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        configured_rounds = (int(os.getenv("MAX_TOOL_ROUNDS", "5"))
                             if max_tool_rounds is None else int(max_tool_rounds))
        self.max_tool_rounds = max(1, min(configured_rounds, 10))
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    def reset(self):
        """Clear conversation history while retaining system instructions."""
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    def ask(self, user_text):
        if not isinstance(user_text, str) or not user_text.strip():
            raise ValueError("Please enter a non-empty message.")

        # Commit only a complete turn to history. Failed model requests must not
        # leave orphan user messages or incomplete tool call chains.
        messages = self.messages.copy()
        messages.append({"role": "user", "content": user_text.strip()})

        tool_rounds = 0
        for _ in range(self.max_tool_rounds + 1):
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=TOOL_DEFINITIONS,
                tool_choice="auto",
            )
            message = response.choices[0].message

            if not message.tool_calls:
                answer = message.content or "(The model returned an empty response.)"
                messages.append({"role": "assistant", "content": answer})
                self.messages = messages
                return answer

            if tool_rounds >= self.max_tool_rounds:
                answer = "I stopped because the tool-call limit was reached. Please narrow the request and try again."
                messages.append({"role": "assistant", "content": answer})
                self.messages = messages
                return answer

            tool_rounds += 1
            assistant_message = {
                "role": "assistant",
                "content": message.content,
                "tool_calls": [
                    {
                        "id": call.id,
                        "type": "function",
                        "function": {
                            "name": call.function.name,
                            "arguments": call.function.arguments,
                        },
                    }
                    for call in message.tool_calls
                ],
            }
            messages.append(assistant_message)

            for call in message.tool_calls:
                try:
                    arguments = json.loads(call.function.arguments or "{}")
                    result = run_tool(call.function.name, arguments)
                    payload = {"ok": True, "result": result}
                except Exception as exc:
                    payload = {"ok": False, "error": str(exc)}

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": call.id,
                        "content": json.dumps(payload, ensure_ascii=False),
                    }
                )

        messages.append(
            {
                "role": "assistant",
                "content": "I stopped because the tool-call limit was reached. Please narrow the request and try again.",
            }
        )
        self.messages = messages
        return messages[-1]["content"]
