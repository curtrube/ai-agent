import argparse
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam


def main():
    print("Hello from ai-agent!")

    _ = load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("no api key found")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)

    if args.user_prompt == "":
        sys.exit("no user prompt provided")

    messages: list[ChatCompletionMessageParam] = [
        {"role": "user", "content": args.user_prompt}
    ]

    resp = client.chat.completions.create(model="openrouter/free", messages=messages)

    if args.verbose:
        if resp.usage is None:
            raise RuntimeError("usage property is None")
        print(f"User prompt: {messages[0]['content']}")
        print(f"Prompt tokens: {resp.usage.prompt_tokens}")
        print(f"Response tokens: {resp.usage.completion_tokens}")
    print(f"Response:\n{resp.choices[0].message.content}")


if __name__ == "__main__":
    main()
