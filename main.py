import os
import sys
from dotenv import load_dotenv
from google import genai


def generate_content(client, model, contents, verbose=False):
	response = client.models.generate_content(
		model="gemini-2.0-flash-001",
		contents=contents,
	)

	if verbose:
		print("Prompt tokens:", response.usage_metadata.prompt_token_count)
		print("Response tokens:", response.usage_metadata.candidates_token_count)

	return response


def main():
	load_dotenv()

	verbose = "--verbose" in sys.argv
	args = []
	for arg in sys.argv[1:]:
		if not arg.startswith("--"):
			args.append(arg)

	if not args:
		print("AI Code Assistant")
		print('\nUsage: python main.py "your prompt here" [--verbose]')
		print('Example: python main.py "How do I build a calculator app?"')
		sys.exit(1)
	user_prompt = " ".join(args)

	if verbose:
		print(f"User prompt: {user_prompt}\n")


	api_key = os.environ.get("GEMINI_API_KEY")
	client = genai.Client(api_key=api_key)

	response = generate_content(
		client, "gemini-2.0-flash-001",
		user_prompt,
		verbose,
	)


	print(response.text)



if __name__ == "__main__":
    main()
