
import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
env_path = Path(__file__).with_name(".env")
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("CRYPT ERROR: API key not found!")

print("CRYPT: API key loaded successfully!")

client = OpenAI(api_key=api_key)

MODEL = os.getenv("MODEL_NAME", "gpt-5.5")

history = []

SYSTEM_PROMPT = """
You are CRYPT, an intelligent AI assistant.

You are helpful, knowledgeable, friendly and concise.
You specialize in programming, technology, science and general knowledge.
Your name is CRYPT.
"""


def chat(user_input):
    history.append({
        "role": "user",
        "content": user_input
    })

    try:
        stream = client.responses.create(
            model=MODEL,
            instructions=SYSTEM_PROMPT,
            input=history,
            stream=True
        )

        print("\nCRYPT: ", end="", flush=True)

        answer = ""

        for event in stream:
            if event.type == "response.output_text.delta":
                print(event.delta, end="", flush=True)
                answer += event.delta

        print("\n")

        history.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as error:
        print(f"\nCRYPT ERROR: Just for Learning purpose: \n No actual token to run the program: {error}")
        history.pop()


def main():
    print("\n" + "=" * 45)
    print("              CRYPT AI")
    print("=" * 45)
    print("Your personal AI terminal assistant.")
    print("Type /exit to quit.")
    print("Type /clear to clear conversation history.")
    print("=" * 45)

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if not user_input:
                continue

            if user_input.lower() == "/exit":
                print("\nCRYPT: Shutting down. Goodbye!")
                break

            if user_input.lower() == "/clear":
                history.clear()
                print("\nCRYPT: Conversation cleared!")
                continue

            chat(user_input)

        except KeyboardInterrupt:
            print("\nCRYPT: Goodbye!")
            break


if __name__ == "__main__":
    main()

