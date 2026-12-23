# 程序中的英文与中文对照

[中文使用说明](README.zh-CN.md) · [English README](README.md)

表中保留英文原文。花括号中的内容会在运行时替换为实际值。命令、工具名和参数名保持英文，便于在代码中查找。

## 命令行交互 · [main.py](main.py)

| English | 中文 |
|---|---|
| Tool-Using AI Agent | 会使用工具的 AI 智能体 |
| Type /reset to clear chat history, or /exit to quit. | 输入 `/reset` 清空聊天记录，输入 `/exit` 退出。 |
| You: | 你： |
| Agent: | 智能体： |
| Conversation history cleared. | 聊天记录已清空。 |
| Goodbye! | 再见！ |
| Configuration error: {exc} | 配置错误：{exc} |
| Request failed: {exc} | 请求失败：{exc} |

## 系统指令 · [agent.py](agent.py)

| English | 中文 |
|---|---|
| You are a helpful AI assistant. | 你是一个乐于助人的 AI 助手。 |
| You may use the provided tools when they improve accuracy. | 当工具有助于提高准确性时，可以使用提供的工具。 |
| Use the calculator for arithmetic instead of mental calculation. | 遇到算术问题时，请使用计算器，避免心算。 |
| The current-time tool reports the machine's local time. | 时间查询工具返回本机的当地时间。 |
| Never claim a tool ran unless you received its result. | 只有收到工具返回的结果后，才能声称工具已运行。 |
| If a tool fails, explain the problem honestly and continue when possible. | 如果工具执行失败，请如实说明问题，并在条件允许时继续处理。 |
| Keep answers clear and concise. | 回答要清晰简洁。 |

## 配置与对话提示 · [agent.py](agent.py)

| English | 中文 |
|---|---|
| OPENAI_API_KEY is missing. Copy .env.example to .env and add your API key. | 缺少 OPENAI_API_KEY。请将 `.env.example` 复制为 `.env`，并填入 API 密钥。 |
| Please enter a non-empty message. | 请输入非空消息。 |
| (The model returned an empty response.) | （模型返回了空回复。） |
| I stopped because the tool-call limit was reached. Please narrow the request and try again. | 已达到工具调用轮数上限，处理已停止。请缩小任务范围后重试。 |

## 工具描述 · [tools.py](tools.py)

| English | 中文 |
|---|---|
| Evaluate a basic arithmetic expression. Use this for exact arithmetic. | 计算基本算术表达式。需要准确计算时使用此工具。 |
| Arithmetic expression, for example (18 + 24) / 7 | 算术表达式，例如 (18 + 24) / 7。 |
| Get the current local date and time of the machine running this program. | 获取运行本程序的计算机当前的本地日期和时间。 |

## 工具错误 · [tools.py](tools.py)

| English | 中文 |
|---|---|
| Only real numbers are supported. | 仅支持实数。 |
| Non-finite numbers are not supported. | 不支持无穷大或 NaN 等非有限数值。 |
| Result is too large. | 结果的绝对值过大。 |
| Exponent is too large (maximum absolute value: 10). | 指数过大，绝对值不能超过 10。 |
| Only numbers and basic arithmetic operators are allowed. | 只允许数字和基本算术运算符。 |
| Expression must be a non-empty string. | 表达式必须是非空字符串。 |
| Expression is too long. | 表达式过长。 |
| Invalid arithmetic expression: {exc} | 无效的算术表达式：{exc} |
| Tool arguments must be a JSON object. | 工具参数必须是一个 JSON 对象。 |
| calculate expects exactly one argument: expression. | calculate 必须且只能接收一个参数 expression。 |
| get_current_time takes no arguments. | get_current_time 不接受任何参数。 |
| Unknown tool: {name} | 未知工具：{name} |
