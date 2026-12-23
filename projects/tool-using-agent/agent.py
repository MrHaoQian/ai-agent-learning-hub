# 通过 Chat Completions 接口实现带工具调用轮数上限的智能体。
"""A small, bounded tool-calling agent using the Chat Completions API."""

import json
import os

from tools import TOOL_DEFINITIONS, run_tool


# 系统指令规定工具使用和回答方式。逐句译文见 messages.zh-CN.md。
SYSTEM_PROMPT = """You are a helpful AI assistant.
You may use the provided tools when they improve accuracy.
Use the calculator for arithmetic instead of mental calculation.
The current-time tool reports the machine's local time.
Never claim a tool ran unless you received its result.
If a tool fails, explain the problem honestly and continue when possible.
Keep answers clear and concise."""


class Agent:
    def __init__(self, client=None, model=None, max_tool_rounds=None):
        # 测试可传入模拟客户端，此时无需密钥，也不会初始化真实服务。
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
        # 构造参数优先于环境变量。轮数限制在 1～10 之间，默认值为 5。
        configured_rounds = (int(os.getenv("MAX_TOOL_ROUNDS", "5"))
                             if max_tool_rounds is None else int(max_tool_rounds))
        self.max_tool_rounds = max(1, min(configured_rounds, 10))
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    def reset(self):
        # 重置只清除对话记录，保留系统指令。
        """Clear conversation history while retaining system instructions."""
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    def ask(self, user_text):
        if not isinstance(user_text, str) or not user_text.strip():
            raise ValueError("Please enter a non-empty message.")

        # 本轮在副本中追加消息，完成后再保存。请求中断时，历史中不会留下未配对的工具消息。
        # Commit only a complete turn to history. Failed model requests must not
        # leave orphan user messages or incomplete tool call chains.
        messages = self.messages.copy()
        messages.append({"role": "user", "content": user_text.strip()})

        tool_rounds = 0
        # 最后一轮工具执行完毕后，仍给模型一次生成最终回答的机会。
        for _ in range(self.max_tool_rounds + 1):
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=TOOL_DEFINITIONS,
                # 由模型决定直接回答还是请求调用工具。
                tool_choice="auto",
            )
            message = response.choices[0].message

            if not message.tool_calls:
                answer = message.content or "(The model returned an empty response.)"
                messages.append({"role": "assistant", "content": answer})
                self.messages = messages
                return answer

            # 达到上限后拒绝新的工具请求，避免再次执行。
            if tool_rounds >= self.max_tool_rounds:
                answer = "I stopped because the tool-call limit was reached. Please narrow the request and try again."
                messages.append({"role": "assistant", "content": answer})
                self.messages = messages
                return answer

            # 一次模型回复可以请求多个工具，整批只算一轮。
            tool_rounds += 1
            # 先记录模型发出的调用请求，再用调用 ID 将每个工具结果与请求配对。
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
                    # 模型返回的参数是 JSON 文本，解析后由 run_tool 校验具体字段。
                    arguments = json.loads(call.function.arguments or "{}")
                    result = run_tool(call.function.name, arguments)
                    payload = {"ok": True, "result": result}
                except Exception as exc:
                    # 将单个工具的错误反馈给模型，继续处理同一批次中的其他调用。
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
