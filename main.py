import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

model = "gemini-2.5-flash"


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)


    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        if execute_request(client, messages, args.verbose):
            for m in messages:
                print(m)
            sys.exit(0)
   
    print("Error: Maximum iterations without answer.")
    sys.exit(1)



def execute_request(client, messages, verbose):

    response = client.models.generate_content(
            model=model,
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt
            ),
    )

    if response.usage_metadata is None:
        raise RuntimeError("Failed API request?")

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


    if response.candidates is not None:
        for candidate in response.candidates:
            messages.append(candidate.content)

    function_results = []
    if response.function_calls is not None:
        for fc in response.function_calls:
            function_call_result = call_function(fc, verbose)
            if not function_call_result.parts:
                raise Exception('Error: result of calling function has empty "parts" list')

            if function_call_result.parts[0].function_response is None:
                raise Exception('Error: result of calling function response is None')

            if function_call_result.parts[0].function_response.response is None:
                raise Exception('Error: no response')

            function_results.append(function_call_result.parts[0])

            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

    else:
        print("Reponse:")
        print(response.text)
        return True

    if function_results:
        messages.append(types.Content(role="user", parts=function_results))

    return False




if __name__ == "__main__":
    main()
