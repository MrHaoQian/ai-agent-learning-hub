import json
import unittest
from types import SimpleNamespace as NS

from agent import Agent


def result(content=None, calls=None):
    return NS(choices=[NS(message=NS(content=content, tool_calls=calls or []))])


def call(name="calculate", args='{"expression":"2+3"}'):
    return NS(id="call_1", function=NS(name=name, arguments=args))


class ScriptedClient:
    def __init__(self, *responses):
        self.responses = iter(responses)
        self.requests = []
        self.chat = NS(completions=NS(create=self.create))

    def create(self, **kwargs):
        self.requests.append(list(kwargs["messages"]))
        response = next(self.responses)
        if isinstance(response, Exception):
            raise response
        return response


class AgentTests(unittest.TestCase):
    def test_plain_answer(self):
        agent = Agent(client=ScriptedClient(result("Hi")))
        self.assertEqual(agent.ask("Hello"), "Hi")
        self.assertEqual([m["role"] for m in agent.messages], ["system", "user", "assistant"])

    def test_tool_result_consumed(self):
        client = ScriptedClient(result(calls=[call()]), result("5"))
        agent = Agent(client=client)
        self.assertEqual(agent.ask("2+3"), "5")
        self.assertEqual(json.loads(client.requests[1][-1]["content"]), {"ok": True, "result": "5"})

    def test_invalid_arguments_are_reported(self):
        client = ScriptedClient(result(calls=[call(args="not-json")]), result("Invalid"))
        agent = Agent(client=client)
        self.assertEqual(agent.ask("calculate"), "Invalid")
        self.assertFalse(json.loads(client.requests[1][-1]["content"])["ok"])

    def test_tool_limit(self):
        client = ScriptedClient(result(calls=[call()]), result(calls=[call()]))
        agent = Agent(client=client, max_tool_rounds=1)
        self.assertIn("limit", agent.ask("loop"))
        self.assertEqual(len(client.requests), 2)
        self.assertEqual(sum(m["role"] == "tool" for m in agent.messages), 1)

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

    def test_reset(self):
        agent = Agent(client=ScriptedClient(result("Hi")))
        agent.ask("Hello")
        agent.reset()
        self.assertEqual(len(agent.messages), 1)

    def test_blank_message_is_rejected(self):
        agent = Agent(client=ScriptedClient())
        with self.assertRaises(ValueError):
            agent.ask("  ")


if __name__ == "__main__":
    unittest.main()
