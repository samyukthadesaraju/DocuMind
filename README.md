# DocuMind — AI-Powered Document Intelligence Platform

DocuMind is an AI-powered document intelligence platform built with Python and Google's Gemini API. It transforms document content into structured insights, learning resources, and interactive conversations through an easy-to-use command-line interface.

Originally developed as a document summarization tool, DocuMind has evolved to support multiple document analysis and information extraction tasks.

## Features

### 1. Multi-Section Document Summarization
- Generates short, medium, and long summaries.
- Splits longer documents into manageable sections.
- Summarizes individual sections and combines them into a unified summary.
- Implements summary caching to reduce repeated API calls.

### 2. Key Point Extraction
- Extracts 5–8 important points from a document.
- Presents essential information in a concise format.

### 3. Quiz Generation
- Generates 3–5 questions with answers based on document content.
- Useful for revision and self-assessment.

### 4. Action & Decision Extraction
- Identifies important decisions and action items.
- Extracts assigned owners and deadlines where available.
- Highlights unresolved issues.

### 5. Flashcard Generation
- Converts document content into question-and-answer flashcards.
- Helps users revise and retain important information.

### 6. Knowledge Gap Detection
- Identifies missing, unclear, or unanswered information.
- Helps highlight areas that may require further clarification.

### 7. Document Comparison
- Compares two documents.
- Identifies similarities, differences, and potential contradictions.

### 8. Conversational Document Q&A
- Supports follow-up questions about document content.
- Maintains conversation history for contextual responses.
- Currently uses the document summary as conversational context.

## Tech Stack

- **Language:** Python
- **LLM:** Google Gemini API
- **SDK:** `google-genai`
- **Environment Management:** `python-dotenv`
- **Caching:** Local JSON files
- **Version Control:** Git and GitHub

## Requirements

- Python 3.10 or newer
- Google AI Studio Gemini API key
- Internet connection

## Setup

1. Clone or download this repository and open a terminal in its folder.

2. Create and activate a virtual environment.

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

3. Install dependencies.

   ```bash
   pip install -r requirements.txt
   ```

4. Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey).

5. Create a `.env` file in the project root using `.env.example` as a reference.

   Add your API key and model configuration:

   ```text
   GEMINI_API_KEY=paste_your_key_here
   GEMINI_MODEL=gemini-3.5-flash-lite
   ```

   Never commit or share your `.env` file. The `.gitignore` file excludes it from Git.

## How to Run

Start the application from the project root:

```bash
python main.py
```

DocuMind displays an interactive menu with the available document intelligence features.

Enter the path to a `.txt` or `.md` file when prompted.

For example:

```text
samples/week2_test.md
```

Follow the menu instructions to select a feature.

Choose the exit option or use the application's exit instructions to close DocuMind.

## Project Structure

```text
DocuMind/
│
├── prompts/
│   ├── prompts.py
│   ├── text_processor.py
│   ├── action_prompts.py
│   ├── flashcard_prompts.py
│   ├── knowledge_gap_prompts.py
│   └── comparison_prompts.py
│
├── samples/
│   ├── article.txt
│   ├── meeting_notes.txt
│   ├── research.txt
│   ├── week2_test.md
│   └── action_items_demo.txt
│
├── cache/
│
├── main.py
├── conversation.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

- `main.py` — Core application logic and interactive command-line interface.
- `conversation.py` — Handles follow-up questions and conversation history.
- `prompts/` — Contains reusable, task-specific prompt templates and document processing logic.
- `samples/` — Sample documents for testing the application.
- `cache/` — Stores generated summaries to avoid unnecessary repeated API calls.

## Testing

Individual test scripts are included to validate the application's features, including:

- Document summarization and section splitting
- Key point and quiz generation
- Conversational Q&A
- Action and decision extraction
- Flashcard generation
- Knowledge gap detection
- Document comparison

Run an individual test script using:

```bash
python test_summarize.py
```

Replace the filename with the test you want to run.

## Security Notes

- Keep API keys in `.env`, never directly in Python source code.
- Do not commit or share API keys.
- Never expose API keys in screenshots, LinkedIn posts, or public repositories.
- If a key is accidentally committed, revoke it and remove it from Git history. Deleting the file in a later commit is not sufficient.

## Known Limitations

- Currently supports `.txt` and `.md` documents.
- PDF and other document format extraction are not implemented yet.
- Conversational Q&A currently uses a generated summary as context rather than retrieving relevant passages from the original document.
- API availability, model behaviour, and free-tier quotas are controlled by Google and may change.
- AI-generated outputs can contain inaccuracies. Important information should always be verified against the original documents.

## Future Scope

- Implement Retrieval-Augmented Generation (RAG) for context-aware document question answering.
- Introduce embedding-based semantic search and relevant document chunk retrieval.
- Expand support to PDF and other document formats.
- Explore a graphical user interface for a more accessible user experience.

## Project Information

**DocuMind — AI-Powered Document Intelligence Platform**

Developed as part of the **SkillMe Generative AI Internship**.

**Developer:** Samyuktha Desaraju

**GitHub:** [DocuMind Repository](https://github.com/samyukthadesaraju/DocuMind)

---

*Built incrementally, one milestone at a time.*