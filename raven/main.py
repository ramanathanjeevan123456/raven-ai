
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("NVIDIA_API_KEY")

if not api_key:
    raise RuntimeError(
        "NVIDIA_API_KEY not found. Check your .env file."
    )

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key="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",
)

MODEL = "nvidia/nemotron-3.5-lightning-30b-a3b"


def ask_raven(question):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are RAVEN, a personal AI assistant. "
                    "Be helpful, intelligent, concise, and friendly. "
                    "You run on the user's computer, but you must "
                    "never claim to have performed an action unless "
                    "the local application confirms it."
                ),
            },
            {
                "role": "user",
                "content": question,
            },
        ],
        temperature=0.6,
        max_tokens=1024,
        stream=False,
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    print("RAVEN AI initialized.")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("RAVEN: Shutting down.")
            break

        if not question:
            continue

        try:
            answer = ask_raven(question)
            print(f"\nRAVEN: {answer}\n")

        except Exception as error:
            print(f"\nAPI error: {error}\n")
