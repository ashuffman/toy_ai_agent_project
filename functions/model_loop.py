import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions
from functions.call_function import call_function
import sys

def model_loop(client, messages, prompt, verbose=False):
    for _ in range(20):
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt
                )
        )

        if len(response.candidates) > 0:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if response.usage_metadata == None:
            raise RuntimeError('no metadata found - api call failure likely')
        else:
            if verbose:
                print("User prompt: "+str(prompt))
                print("Prompt tokens: "+str(response.usage_metadata.prompt_token_count))
                print("Response tokens: "+str(response.usage_metadata.candidates_token_count))
        if response.function_calls != None:
            function_call_results_list = []
            for call in response.function_calls:
                function_call_result = call_function(call, verbose)
                if len(function_call_result.parts) == 0:
                    raise Exception("Error: Parts list should not be empty")
                if function_call_result.parts[0].function_response == None:
                    raise Exception("Error: No function response found")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception("Error: Function response is empty")
                function_call_results_list.append(function_call_result.parts[0])
                if verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
        else:    
            print("Response: \n"+response.text)
            return

        messages.append(types.Content(role="user", parts=function_call_results_list))

    print("Error: maximum iterations exceeded")
    sys.exit(1)