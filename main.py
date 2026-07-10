import argparse
import json
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

from call_function import call_function
from call_functions import available_functions
from prompts import system_prompt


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
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    resp = client.chat.completions.create(
        model="openrouter/free", messages=messages, tools=available_functions
    )

    if args.verbose:
        if resp.usage is None:
            raise RuntimeError("usage property is None")
        print(f"User prompt: {messages[0]['content']}")
        print(f"Prompt tokens: {resp.usage.prompt_tokens}")
        print(f"Response tokens: {resp.usage.completion_tokens}")

    message = resp.choices[0].message
    if message.tool_calls:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, args.verbose)
            if result_message["content"] == "":
                raise Exception("missing content from tool function call")
            if args.verbose:
                print(f"-> {result_message['content']}")

    print(f"Response:\n{resp.choices[0].message.content}")


if __name__ == "__main__":
    main()
