import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API Key Not Found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="AI-Agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    user_prompt = args.user_prompt

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    generate_content(client, messages, args.verbose)

def generate_content(client, messages, verbose):
    all_function_responses = []

    for step in range(20):
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
                temperature=0,
            )
        )

        if not response.usage_metadata:
            raise RuntimeError("Failed API request")

        if verbose:
            prompt_token_count = response.usage_metadata.prompt_token_count
            candidates_token_count = response.usage_metadata.candidates_token_count
            print(f"Prompt tokens: {prompt_token_count}")
            print(f"Response tokens: {candidates_token_count}")

        if not response.candidates:
            raise RuntimeError("No candidates returned by model")

        for candidate in response.candidates:
            messages.append(candidate.content)

        if not response.function_calls:
            print("Response:")
            print(response.text)
            return

        tool_parts = []
        function_responses = []

        for function_call in response.function_calls:
            result = call_function(function_call, verbose)

            if (
                not result.parts
                or not result.parts[0].function_response
                or not result.parts[0].function_response.response
            ):
                raise RuntimeError(f"Empty function response for {function_call.name}")

            if verbose:
                print(f"-> {result.parts[0].function_response.response}")

            function_responses.append(result.parts[0])
            tool_parts.append(result.parts[0])
            all_function_responses.append(result.parts[0])

        messages.append(
            types.Content(
                role="user",
                parts=function_responses
            )
        )

    raise RuntimeError("Max iterations (20) reached without final model response")

if __name__ == "__main__":
    main()

