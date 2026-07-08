import os

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam


def main():
    print("Hello from ai-agent!")

    _ = load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("no api key found")

    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)

    messages: list[ChatCompletionMessageParam] = [
        {
            "role": "user",
            "content": "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
        }
    ]

    resp = client.chat.completions.create(model="openrouter/free", messages=messages)

    if resp.usage is None:
        raise RuntimeError("usage property is None")
    print(f"User Prompt: {messages[0]['content']}")
    print(f"Prompt tokens: {resp.usage.prompt_tokens}")
    print(f"Response tokens: {resp.usage.completion_tokens}")
    print(f"Response:\n{resp.choices[0].message.content}")


if __name__ == "__main__":
    main()
