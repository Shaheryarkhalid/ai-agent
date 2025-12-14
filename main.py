from logging import FATAL, fatal
from os import environ
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_files_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from functions.call_function import call_function


def main():
    load_dotenv()
    API_KEY = environ.get("GEMINI_API_KEY")
    argument_parser = argparse.ArgumentParser(description="ai-agent")
    argument_parser.add_argument("user_prompt", type=str, help="User Prompt")
    argument_parser.add_argument(
        "--verbose", action="store_true", help="Enable verbose output"
    )
    args = argument_parser.parse_args()
    gemini_client = genai.Client(api_key=API_KEY)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    function_call_responses = []
    available_function = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_files_content,
            schema_write_file,
            schema_run_python_file,
        ]
    )
    for i in range(0, 20):
        gemini_response = gemini_client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt, tools=[available_function]
            ),
        )
        if gemini_response.usage_metadata is None:
            raise RuntimeError("Network error.")
        if (
            not gemini_response.candidates
            or len(gemini_response.candidates) < 1
            or (not gemini_response.function_calls and not gemini_response.text)
        ):
            print("Task finished. Closing agent...")
            exit(0)
        if gemini_response.candidates:
            for candidate in gemini_response.candidates:
                messages.append(candidate.content)
        if args.verbose:
            print("User prompt: ", args.user_prompt)
            print("Prompt tokens: ", gemini_response.usage_metadata.prompt_token_count)
            print(
                "Response tokens: ",
                gemini_response.usage_metadata.candidates_token_count,
            )
        if gemini_response.text:
            print(gemini_response.text)
        if gemini_response.function_calls and len(gemini_response.function_calls) > 0:
            for function_call_part in gemini_response.function_calls:
                result = call_function(function_call_part, args.verbose)
                if not result or not result.parts[0].function_response.response:
                    raise Exception(
                        f"Error: Unknown result of the fuction call {function_call_part.name}\n{result}"
                    )
                # function_call_responses.append(result.parts[0])
                messages.append(types.Content(role="user", parts=result.parts))
                if args.verbose:
                    print(f"-> {result.parts[0].function_response.response}")


main()
