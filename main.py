import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from functions.call_function import call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

verbose_flag = False
if (len(sys.argv) > 1):
    user_prompt = sys.argv[1]
    if "--verbose" in sys.argv: verbose_flag = True
else:
    print("Please, provide a prompt.")
    sys.exit(1)

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
model_name = "gemini-2.0-flash-001"
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ]
)

client = genai.Client(api_key=api_key)
messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]
response = client.models.generate_content(
    model=model_name,
    contents = messages,
    config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
)

def main():
    if (verbose_flag):
        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.candidates_token_count
        
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")
    else:
        print(response.text)
    
    if (response.function_calls):
        for function_call_part in response.function_calls:
            result = call_function(function_call_part, verbose_flag)
            response_data = result.parts[0].function_response.response

            if not response_data:
                raise Exception("Error: !@#$")

            if response_data and verbose_flag:
                print(f"-> {result.parts[0].function_response.response}")

if __name__ == "__main__":
    main()
