# DocuMind — Week 1

A beginner-friendly terminal application that uses the Google Gemini API to summarize `.txt` documents.

## Features

- Calls Gemini from Python using the official `google-genai` SDK.
- Loads the API key from `.env` using `python-dotenv`.
- Summarizes text into three useful bullet points by default.
- Reads `.txt` files from a path entered in the terminal.
- Handles missing files, empty files, API errors, and missing keys with readable messages.
- Loops until the user types `quit`.

## Requirements

- Python 3.10 or newer
- A Google AI Studio Gemini API key
- Internet connection

## Setup

1. Clone or download this repository and open a terminal in its folder.
2. Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey).
5. Copy `.env.example` to a new file named `.env` and replace the placeholder with your key:

   ```text
   GEMINI_API_KEY=paste_your_key_here
   GEMINI_MODEL=gemini-3.8-flash
   ```

   Never commit or share `.env`. The `.gitignore` file excludes it from Git.

6. Run the app:

   ```bash
   python main.py
   ```

7. When prompted, enter a path to a text file, for example:

   ```text
   samples/article.txt
   ```

   Type `quit` to exit.

## Sample files

Three sample documents are included in `samples/` so you can test the app immediately.

## Optional summary length

The `summarize(text, length="medium")` function supports:
- `short`: concise 3-bullet summary
- `medium`: informative 3-bullet summary (default)
- `long`: detailed 5–7 bullet summary

## Security notes

- Keep API keys in `.env`, never directly in Python source code.
- Do not paste your API key into screenshots, LinkedIn posts, or public repositories.
- If a key was accidentally committed, deleting the file in a later commit is not enough: revoke the exposed key and remove it from Git history.

## Known limitations

- This Week 1 version reads plain `.txt` files only; PDF extraction and document Q&A are planned for later weeks.
- API availability and free-tier quotas are controlled by Google and may change.
- The model can make mistakes. Check important summaries against the original document.

## Week 1 project

**DocuMind: Document Q&A Tool with Retrieval**  
SkillMe Generative AI Internship — Week 1: Your First LLM API Call
