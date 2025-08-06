import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from config import MAX_ITERS, model_name, system_prompt
from functions.call_function import available_functions, call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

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

    for i in range(MAX_ITERS):
        try:
            final_response = generate_content(client, messages, verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                break
        except Exception as e:
            print(f"Error in generate_content: {e}")


def generate_content(client, messages, verbose):
    content_response = client.models.generate_content(
        model=model_name,
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    prompt_tokens = (content_response.usage_metadata.prompt_token_count,)
    response_tokens = (content_response.usage_metadata.candidates_token_count,)

    if verbose:
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}\n")

    if content_response.candidates:
        for candidate in content_response.candidates:
            messages.append(candidate.content)

    if not content_response.function_calls:
        return content_response.text

    function_responses = []
    for function_call_part in content_response.function_calls:
        function_call_result = call_function(function_call_part, verbose)
        response = function_call_result.parts[0].function_response.response
        if not response or not function_call_result.parts:
            raise Exception(
                f"Fatal: no response from the function {function_call_part.name}"
            )
        if verbose:
            print(f"-> {response}")

        function_responses.append(function_call_result.parts[0])

    if not function_responses:
        raise Exception("no function responses generated, exiting.")

    messages.append(types.Content(role="tool", parts=function_responses))


if __name__ == "__main__":
    main()
