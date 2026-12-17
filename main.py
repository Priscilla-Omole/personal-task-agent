import os

from dotenv import load_dotenv
from agents import Runner

from database import init_db
from agent import task_agent


# Load environment variables
load_dotenv()


def main():

    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OpenAI API key not found.")

    # Initialise our database
    init_db()

    print("Personal Task Agent started!")
    print("Type 'exit' to stop.")

    while True:

        user_message = input("\nYou: ").strip()

        if user_message.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        if not user_message:
            continue

        try:
            result = Runner.run_sync(
                task_agent,
                user_message,
                max_turns=5
            )

            print("\nAssistant:", result.final_output)

        except Exception as error:
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()