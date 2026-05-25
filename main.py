import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
import os


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("API key was not found!")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="Need user prompt as argument")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_proampt)])]

    response = client.models.generate_content(model="gemini-2.5-flash", contentAAAs=messages)
    if args.verbose is True:
        print("User prompt: " + args.user_prompt + "\n" + "Prompt tokens: " + str(response.usage_metadata.prompt_token_count) + "\n" + "Response tokens: " + str(response.usage_metadata.candidates_token_count))
    if response.usage_metadata is None:
        raise RuntimeError("API request likely failed (usage_metadata is None)")
    print(response.text)


if __name__ == "__main__":
    main()
