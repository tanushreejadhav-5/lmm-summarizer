# LLM Text Summarizer CLI

A simple command-line tool built with Python and the Google Gemini API (`gemini-3.5-flash-lite`) that reads `.txt` files and returns a 3-bullet-point summary.

## Setup

1. **Get a free Gemini API key** from [Google AI Studio](https://aistudio.google.com/).
2. **Install dependencies:**
   ```bash
   pip install google-genai python-dotenv
   ```
3. **Add your API key:** Create a `.env` file in the project root and add:
   ```text
   GEMINI_API_KEY=your_api_key_here
   ```

## Usage

Run the script from your terminal:
```bash
python summarizer.py
```
Enter the path to any `.txt` file when prompted, or type `quit` to exit.
