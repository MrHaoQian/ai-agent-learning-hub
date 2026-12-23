import json
import unittest
from types import SimpleNamespace as NS

from agent import Agent


# 模拟模型的回复，既可以直接返回文字，也可以请求调用工具。
def result(content=None, calls=None):
    return NS(choices=[NS(message=NS(content=content, tool_calls=calls or []))])


# 模拟一次带有调用 ID 和 JSON 参数的工具请求。
def call(name="calculate", args='{"expression":"2+3"}'):
    return NS(id="call_1", function=NS(name=name, arguments=args))


# 按预设顺序返回回复或抛出异常，离线复现多轮对话。
class ScriptedClient:
    def __init__(self, *responses):
        self.responses = iter(responses)
        self.requests = []
        self.chat = NS(completions=NS(create=self.create))

    def create(self, **kwargs):
        # 保存当次请求的消息快照，防止后续追加的工具结果影响断言。
        self.requests.append(list(kwargs["messages"]))
        response = next(self.responses)
        if isinstance(response, Exception):
            raise response
        return response


class AgentTests(unittest.TestCase):
    # 直接回答时，历史中依次记录系统、用户和助手消息。
    def test_plain_answer(self):
        agent = Agent(client=ScriptedClient(result("Hi")))
        self.assertEqual(agent.ask("Hello"), "Hi")
        self.assertEqual([m["role"] for m in agent.messages], ["system", "user", "assistant"])

    # 检查第二次发给模型的请求是否包含计算器返回的结果。
    def test_tool_result_consumed(self):
        client = ScriptedClient(result(calls=[call()]), result("5"))
        agent = Agent(client=client)
        self.assertEqual(agent.ask("2+3"), "5")
        self.assertEqual(json.loads(client.requests[1][-1]["content"]), {"ok": True, "result": "5"})

    # 参数无法解析为 JSON 时，应把失败状态反馈给模型。
    def test_invalid_arguments_are_reported(self):
        client = ScriptedClient(result(calls=[call(args="not-json")]), result("Invalid"))
        agent = Agent(client=client)
        self.assertEqual(agent.ask("calculate"), "Invalid")
        self.assertFalse(json.loads(client.requests[1][-1]["content"])["ok"])

    # 允许模型再次回答，但不能执行超过轮数上限的工具调用。
    def test_tool_limit(self):
        client = ScriptedClient(result(calls=[call()]), result(calls=[call()]))
        agent = Agent(client=client, max_tool_rounds=1)
        self.assertIn("limit", agent.ask("loop"))
        self.assertEqual(len(client.requests), 2)
        self.assertEqual(sum(m["role"] == "tool" for m in agent.messages), 1)

    # 模拟工具执行后模型服务中断，验证重试时不会带上失败轮次。
    def test_failure_rolls_back_entire_turn(self):
        client = ScriptedClient(result("First"), result(calls=[call()]), RuntimeError("unavailable"), result("Recovered"))
        agent = Agent(client=client)
        agent.ask("First question")
        baseline = agent.messages.copy()
        with self.assertRaisesRegex(RuntimeError, "unavailable"):
            agent.ask("Broken request")
        self.assertEqual(agent.messages, baseline)
        self.assertEqual(agent.ask("Retry"), "Recovered")
        self.assertNotIn("Broken request", [m.get("content") for m in client.requests[-1]])

    # 重置后只剩一条系统消息。
    def test_reset(self):
        agent = Agent(client=ScriptedClient(result("Hi")))
        agent.ask("Hello")
        agent.reset()
        self.assertEqual(len(agent.messages), 1)

    # 只包含空白字符的输入应在请求模型之前被拒绝。
    def test_blank_message_is_rejected(self):
        agent = Agent(client=ScriptedClient())
        with self.assertRaises(ValueError):
            agent.ask("  ")


if __name__ == "__main__":
    unittest.main()
