import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

verbose_flag = None
if (len(sys.argv) > 1):
    user_prompt = sys.argv[1]
    if "--verbose" in sys.argv: verbose_flag = True
else:
    print("Please, provide a prompt.")
    sys.exit(1)


client = genai.Client(api_key=api_key)
messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]
response = client.models.generate_content(
    model="gemini-2.0-flash-001",
    contents = messages,
)

def main():
    print("Hello from toy-agent!")
    if (verbose_flag):
        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.candidates_token_count
        
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")
    else:
        print(response.text)


if __name__ == "__main__":
    main()
