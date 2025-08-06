import os
import sys
# import types
from google import genai
from google.genai import types
from dotenv import load_dotenv

from config import system_prompt
from call_function import call_function, available_functions

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def main():
    if len(sys.argv) > 1:
        messages = [
            types.Content(role="user", parts=[types.Part(text=sys.argv[1])]),
        ]
        # print(sys.argv[1])
        response = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            ),
        )
        
        if len(sys.argv) >= 3 and sys.argv[2] == "--verbose":
            print(f"User prompt: {sys.argv[1]}")
            print("Prompt tokens: " + '{' + f"{response.usage_metadata.prompt_token_count}" + '}')
            print("Response tokens: " + '{' + f"{response.usage_metadata.candidates_token_count}" + '}')

        if len(response.function_calls) > 0:
            function_call_part = response.function_calls[0]
            print(f"Calling function: {function_call_part.name}({function_call_part.args})")
        else:
            print(response.text)

        exit(0)
    else:
        print("No argument provided. Please provide a prompt as an argument.") 
        exit(1)
    
    # # print("Hello from aiagent!")
    # print(response.text)

    # print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    # print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    

if __name__ == "__main__":
    main()
