import os
from dotenv import load_dotenv
from google import genai

# Load the GEMINI_API_KEY from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Error: GEMINI_API_KEY not found. Check your .env file.")
    exit(1)

client = genai.Client(api_key=api_key)


def summarize(text: str) -> str:
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"Summarise the following text in 3 clear, concise bullet points:\n\n{text}",
        )
        return response.text
    except Exception as e:
        return f"API Error: Could not generate summary. Check your API key or internet connection.\nDetails: {e}"


def main():
    print("=== Text Summarizer CLI ===")
    print("Enter the path to a .txt file to summarize, or type 'quit' to exit.\n")

    while True:
        file_path = input("File path (or 'quit'): ").strip().strip('"')

        if file_path.lower() == "quit":
            print("Goodbye!")
            break

        if not os.path.isfile(file_path):
            print(f"File not found: '{file_path}'. Please try again.\n")
            continue

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read().strip()
        except Exception as e:
            print(f"Could not read file: {e}\n")
            continue

        if not content:
            print("That file is empty.\n")
            continue

        print("\nSummarizing...")
        summary = summarize(content)
        print("\n--- Summary ---")
        print(summary)
        print("---------------\n")


if __name__ == "__main__":
    main()
