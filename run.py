"""Run the VJK AI command-line assistant."""

from backend.core.agent import Agent
from backend.providers import ProviderError


def main() -> None:
    agent = Agent()
    print("=" * 45)
    print("       VJK AI - PERSONAL ASSISTANT")
    print("=" * 45)
    print("Type 'exit' to quit.")
    print("Type 'clear' to reset this conversation.")

    while True:
        try:
            message = input("\nYou: ").strip()
        except EOFError:
            print("\nVJK AI: Goodbye!")
            break
        except KeyboardInterrupt:
            print("\nVJK AI: Goodbye!")
            break

        if message.lower() in {"exit", "quit"}:
            print("VJK AI: Goodbye!")
            break
        if message.lower() == "clear":
            agent.clear_memory()
            print("VJK AI: Conversation cleared.")
            continue
        if not message:
            continue

        try:
            print("\nVJK AI:", agent.ask(message))
        except ProviderError as error:
            print(f"\nVJK AI: {error}")


if __name__ == "__main__":
    main()
