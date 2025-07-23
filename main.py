import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")


def print_output(verbose, user_prompt, response_text, prompt_tokens, response_tokens):
    if verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")
        print()
    print(response_text)


def main():
    verbose = False
    if len(sys.argv) == 1:
        print("ERROR: no prompt message provided. Exiting...")
        exit(1)
    if len(sys.argv) == 3:
        if sys.argv[2] == "--verbose":
            verbose = True

    client = genai.Client(api_key=api_key)

    user_prompt = sys.argv[1]
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    content_response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
    )
    print_output(
        verbose,
        messages,
        content_response.text,
        content_response.usage_metadata.prompt_token_count,
        content_response.usage_metadata.candidates_token_count,
    )


if __name__ == "__main__":
    main()
