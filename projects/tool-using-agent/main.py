# 命令行入口：启动助手并持续读取用户输入。
"""Interactive command-line entry point."""

from dotenv import load_dotenv

from agent import Agent


def main():
    # 先加载本地 .env，随后 Agent 才能读取模型和密钥配置。
    load_dotenv()
    try:
        agent = Agent()
    except (RuntimeError, ValueError) as exc:
        print(f"Configuration error: {exc}")
        return

    print("Tool-Using AI Agent")
    print("Type /reset to clear chat history, or /exit to quit.\n")

    # 整个会话复用同一个 Agent，因此后续提问可以引用前面的对话。
    while True:
        try:
            user_text = input("You: ").strip()
        # 输入流结束或用户按下 Ctrl+C 时，正常结束会话。
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_text:
            continue
        # 在本地处理退出和重置命令，避免把命令发给模型。
        if user_text.lower() in {"/exit", "exit", "quit"}:
            print("Goodbye!")
            break
        if user_text.lower() == "/reset":
            agent.reset()
            print("Conversation history cleared.\n")
            continue

        try:
            print(f"\nAgent: {agent.ask(user_text)}\n")
        # 单次请求失败后仍然保留命令行，用户可以继续提问。
        except Exception as exc:
            print(f"\nRequest failed: {exc}\n")


if __name__ == "__main__":
    main()
