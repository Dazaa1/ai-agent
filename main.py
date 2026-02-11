import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function


load_dotenv()

api_key = os.environ.get('GEMINI_API_KEY')
if not api_key:
    raise RuntimeError("api key environment variable not set")

client = genai.Client(api_key=api_key)


parser = argparse.ArgumentParser(description="ChatBot")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]


def model_response(messages):
    try:
        response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
            temperature=0
        )
    )
        return response
    except Exception as e:
        raise RuntimeError(f"Error talking to the model: {e}")

for _ in range(20):
    response = model_response(messages)
    if response.candidates:
        for el in response.candidates:
            messages.append(el.content)
    if not response.candidates:
        raise RuntimeError("Model returned no candidates")
    if not response.usage_metadata:
        raise RuntimeError("Failed to get from the api")



    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    functions_calls_list = response.function_calls or []

    if not functions_calls_list:
        print(response.text)
        break

    else:
        results = []
        for el in functions_calls_list:
            functions_calls_result = call_function(el, verbose=args.verbose)
            if not functions_calls_result.parts:
                raise Exception("Error: empty parts list")
            if functions_calls_result.parts[0].function_response == None:
                raise Exception("Error: function response is None")
            if functions_calls_result.parts[0].function_response.response == None:
                raise Exception("Error: function response response is None")
            results.append(functions_calls_result.parts[0])
            resp = functions_calls_result.parts[0].function_response.response
            if args.verbose:
                print(f"-> {resp}")
        messages.append(types.Content(role="user", parts=results))

else:
    print("Max iterations reached without a final response.")
    raise SystemExit(1)