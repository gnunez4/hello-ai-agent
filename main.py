import os
import argparse
import sys
from prompts import system_prompt
from call_function import available_functions, call_function
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError('Gemini API key not found in environment variables')
    client = genai.Client(api_key=api_key)


    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    
    args = parser.parse_args()
    
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    for _ in range(20):
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages, 
            config=types.GenerateContentConfig(system_instruction=system_prompt,
                                            tools=[available_functions]),)
        
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        
        if not response.usage_metadata:
            raise RuntimeError('API request unsuccessful')
        
        if args.verbose:
            print(f'User prompt: {args.user_prompt}')
            print(f'Prompt tokens: {response.usage_metadata.prompt_token_count} \nResponse tokens: {response.usage_metadata.candidates_token_count}')
        
        function_results = []
        if response.function_calls:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, args.verbose)
                if not function_call_result.parts or function_call_result.parts[0].function_response == None or function_call_result.parts[0].function_response.response == None:
                    raise Exception
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(f'Response:\n{response.text}')
            return
    
    print(f'Maximum number of iterations reached without a final response, exiting to conserve tokens.')
    sys.exit(1)

if __name__ == "__main__":
    main()
