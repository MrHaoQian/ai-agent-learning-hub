# 会使用工具的 AI 智能体（Python）

[English 原文](README.md) · [程序提示中英对照](messages.zh-CN.md) · [中文首页](../../README.zh-CN.md)

这是一个精简的 AI 智能体，能使用兼容 OpenAI 接口的聊天模型调用本地工具。代码规模较小，便于从头到尾读懂整个过程。

## 功能

- 使用配置好的模型回答问题。
- 自行判断何时调用工具，并利用工具结果继续回答。
- 使用受限计算器和本地时间查询工具。
- 限制工具调用轮数并校验参数。
- 直接用 Python 实现智能体循环，便于观察每个步骤。

## 环境要求

- Python 3.10 或更高版本。
- 模型服务商提供的 API 密钥。服务须支持 OpenAI Chat Completions API 和工具调用。

## 环境配置

在本目录下创建虚拟环境。

```sh
python -m venv .venv
```

根据当前系统选择一条命令激活环境。

```sh
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

安装依赖。

```sh
python -m pip install -r requirements.txt
```

复制配置模板，创建本地环境文件。

```sh
# macOS / Linux
cp .env.example .env

# Windows PowerShell
Copy-Item .env.example .env
```

编辑 `.env`，填写 `OPENAI_API_KEY`。切勿提交包含真实密钥的 `.env` 文件。

## 运行

```sh
python main.py
```

可以试着问：

- 12345 乘以 678 等于多少？
- 现在几点了？
- 计算 (18 + 24) / 7，然后解释结果。

运行单元测试无需 API 密钥。

```sh
python -m unittest discover -s tests -v
```

## 配置项

| 变量 | 必填 | 默认值 | 含义 |
|---|---|---|---|
| OPENAI_API_KEY | 是 | 无 | 模型服务商提供的 API 密钥 |
| OPENAI_MODEL | 否 | gpt-4o-mini | 支持工具调用的聊天模型 |
| OPENAI_BASE_URL | 否 | 无 | 兼容接口的服务地址 |
| MAX_TOOL_ROUNDS | 否 | 5 | 每次用户提问允许调用工具的最大轮数 |

如果服务商使用其他模型名称，请设置 `OPENAI_MODEL`。使用兼容服务时，请设置 `OPENAI_BASE_URL`。

## 项目结构

```text
tool-using-agent/
├── main.py                  命令行入口
├── agent.py                 智能体循环
├── tools.py                 工具定义和执行
├── requirements.txt         依赖清单
├── .env.example             配置模板
└── tests/
    ├── test_tools.py        工具功能与参数校验
    ├── test_agent.py        智能体对话与错误处理
    └── test_numeric_limits.py  数值边界
```

## 智能体循环如何工作

1. 程序将用户消息和系统指令发送给模型。
2. 模型直接回答，或请求调用工具。
3. 程序校验工具名称和 JSON 参数。
4. 程序运行选定的本地工具，将结果追加到对话中。
5. 模型收到结果后继续处理，工具调用轮数受配置上限约束。

模型无法执行任意 Python 代码或命令行指令。程序只允许运行明确注册的两个工具。

## 安全注意事项

- 计算器解析受限的算术表达式语法树，不调用 `eval()`。
- 时间工具读取本地系统时钟，无需联网。
- 程序拒绝未知工具和格式错误的参数。
- 工具调用设有轮数上限，避免循环失控。
- API 密钥从环境变量加载，务必保密。

## 局限性

这个入门项目暂不支持持久记忆、浏览网页或多智能体调度。建议理解并测试基本循环后再添加这些能力。
