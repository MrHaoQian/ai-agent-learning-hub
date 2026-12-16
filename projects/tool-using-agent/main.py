"""Interactive command-line entry point."""

from dotenv import load_dotenv

from agent import Agent


def main():
    load_dotenv()
    try:
        agent = Agent()
    except (RuntimeError, ValueError) as exc:
        print(f"Configuration error: {exc}")
        return

    print("Tool-Using AI Agent")
    print("Type /reset to clear chat history, or /exit to quit.\n")

    while True:
        try:
            user_text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_text:
            continue
        if user_text.lower() in {"/exit", "exit", "quit"}:
            print("Goodbye!")
            break
        if user_text.lower() == "/reset":
            agent.reset()
            print("Conversation history cleared.\n")
            continue

        try:
            print(f"\nAgent: {agent.ask(user_text)}\n")
        except Exception as exc:
            print(f"\nRequest failed: {exc}\n")


if __name__ == "__main__":
    main()
