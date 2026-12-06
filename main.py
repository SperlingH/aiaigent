import os
import argparse

from dotenv import load_dotenv
from openai import OpenAI


def args_parser():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="verbose output")
    return parser.parse_args()


def generate_content(client:OpenAI, messages:list):
    return client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            )


def main():
    args = args_parser()

    messages = [
        {"role": "user", "content": args.user_prompt},
    ]

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("no API key found")

    client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
            )

    response = generate_content(client, messages)

    if not response.usage:
        raise RuntimeError("response usage is empty, failed API request?")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: { response.usage.prompt_tokens }")
        print(f"Response tokens: {response.usage.completion_tokens}")
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
