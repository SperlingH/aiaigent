import os
import sys
import argparse

from call_function import available_functions, call_function
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt

load_dotenv()

def args_parser():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="verbose output")
    return parser.parse_args()


def generate_content(client:OpenAI, messages:list):
    return client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            #temperature=0,
            tools=available_functions, # type: ignore
            )

def get_api_key():
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("no API key found")
    return api_key


def main():
    args = args_parser()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=get_api_key(),
            )

    for _ in range(20):
        response = generate_content(client, messages)
        if not response.usage:
            raise RuntimeError("response usage is empty, failed API request?")
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: { response.usage.prompt_tokens }")
            print(f"Response tokens: {response.usage.completion_tokens}")

        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, args.verbose)
                if args.verbose:
                    print(f"-> {result_message['content']}")
                messages.append(result_message)
        else:
            print("No more tool call")
            print(message.content)
            break
    else:
        sys.stderr.write("reached the maximum number of iterations without a final response\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
