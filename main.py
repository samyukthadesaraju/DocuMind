
import os
import time
from pathlib import Path

import hashlib
import json

from dotenv import load_dotenv
from google import genai
from google.genai import errors

from prompts.prompts import (
    create_summary_prompt,
    create_combined_summary_prompt,
    create_key_points_prompt,
    create_quiz_prompt
)

from prompts.text_processor import split_sections
from prompts.action_prompts import create_action_extraction_prompt
from prompts.flashcard_prompts import create_flashcard_prompt
from prompts.knowledge_gap_prompts import create_knowledge_gap_prompt
from prompts.comparison_prompts import create_comparison_prompt


# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


# Check API key
if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Please check your .env file."
    )


# Initialize Gemini client
client = genai.Client(api_key=API_KEY)



def summarize(text, length="medium"):
    """Generate a summary using the Gemini API."""

    if not text or not text.strip():
        raise ValueError("The document is empty.")

    if length not in ["short", "medium", "long"]:
        raise ValueError("Invalid summary length.")

    prompt = create_summary_prompt(text, length)

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            if not response.text:
                raise RuntimeError("Gemini returned an empty response.")

            return response.text.strip()

        except errors.APIError as exc:
            print(f"\nGemini API error: {exc.code}")
            print(exc.message)

            # Retry temporary server errors
            if exc.code in [429, 500, 503] and attempt < 2:
                wait_time = 2 ** (attempt + 1)
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
            else:
                raise RuntimeError(
                    "Gemini could not process your request. "
                    "Please try again later."
                ) from exc

        except (TimeoutError, ConnectionError) as exc:
            raise RuntimeError(
                "Network error. Please check your internet connection."
            ) from exc



def summarize_document(sections):
    """Summarize each section and combine the results."""

    if not sections:
        raise ValueError("No sections found in the document.")

    section_summaries = []

    # Stage 1: Summarize each section individually
    for i, section in enumerate(sections, start=1):
        print(f"Summarizing section {i}/{len(sections)}...")

        summary = summarize(section, length="medium")
        section_summaries.append(summary)

    # Stage 2: Combine all section summaries
    print("\nCombining section summaries...")

    prompt = create_combined_summary_prompt(section_summaries)

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text.strip()

    except errors.APIError as exc:
        raise RuntimeError(
            "Could not generate the combined summary."
        ) from exc


def key_points(text):
    """Extract 5-8 key points from document text."""

    if not text or not text.strip():
        raise ValueError("Document text cannot be empty.")

    prompt = create_key_points_prompt(text)

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text.strip()

    except errors.APIError as exc:
        raise RuntimeError(
            "Could not extract key points from the document."
        ) from exc


def quiz_me(text):
    """Generate revision questions with answers."""

    if not text or not text.strip():
        raise ValueError("Document text cannot be empty.")

    prompt = create_quiz_prompt(text)

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text.strip()

    except errors.APIError as exc:
        raise RuntimeError(
            "Could not generate quiz questions."
        ) from exc

    
def extract_actions(text):
    """Extract decisions, action items, and unresolved issues."""

    if not text or not text.strip():
        raise ValueError("Document text cannot be empty.")

    prompt = create_action_extraction_prompt(text)

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text.strip()

    except errors.APIError as exc:
        raise RuntimeError(
            "Could not extract decisions and action items."
        ) from exc


def generate_flashcards(text):
    """Generate study flashcards from a document."""

    if not text or not text.strip():
        raise ValueError("Document text cannot be empty.")

    prompt = create_flashcard_prompt(text)

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text.strip()

    except errors.APIError as exc:
        raise RuntimeError(
            "Could not generate flashcards."
        ) from exc


def detect_knowledge_gaps(text):
    """Identify missing, unclear, and unanswered information."""

    if not text or not text.strip():
        raise ValueError("Document text cannot be empty.")

    prompt = create_knowledge_gap_prompt(text)

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text.strip()

    except errors.APIError as exc:
        raise RuntimeError(
            "Could not detect knowledge gaps."
        ) from exc


def compare_documents(document_a, document_b):
    """Compare two documents and identify similarities and differences."""

    if not document_a or not document_a.strip():
        raise ValueError("Document A cannot be empty.")

    if not document_b or not document_b.strip():
        raise ValueError("Document B cannot be empty.")

    prompt = create_comparison_prompt(document_a, document_b)

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text.strip()

    except errors.APIError as exc:
        raise RuntimeError(
            "Could not compare the documents."
        ) from exc



def read_file(file_path):
    """Read text from a .txt document."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("File not found. Check the file path.")

    if not path.is_file():
        raise ValueError("The selected path is not a file.")

    if path.suffix.lower() not in [".txt", ".md"]:
        raise ValueError(
        "Unsupported file type. Please use .txt or .md files."
        )

    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(
            "Could not read this file. Please use a UTF-8 encoded text file."
        ) from exc

    if not text.strip():
        raise ValueError("The selected file is empty.")

    return text


CACHE_DIR = Path("cache")
CACHE_DIR.mkdir(exist_ok=True)


def get_cached_summary(text):
    """Return a cached summary or generate and save a new one."""

    cache_key = hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest()

    cache_file = CACHE_DIR / f"{cache_key}.json"

    if cache_file.exists():
        print("Using cached summary...")
        return json.loads(
            cache_file.read_text(encoding="utf-8")
        )["summary"]

    print("Generating new summary...")

    sections = split_sections(text)
    summary = summarize_document(sections)

    cache_file.write_text(
        json.dumps({"summary": summary}, indent=4),
        encoding="utf-8"
    )

    return summary



def main():
    """Run the DocuMind command-line application."""

    print("\n=============================================")
    print("                 DOCUMIND")
    print("       AI DOCUMENT INTELLIGENCE")
    print("=============================================")

    while True:
        print("\nWhat would you like to do?")
        print("---------------------------------------------")
        print("1.  Summarize document")
        print("2.  Extract key points")
        print("3.  Generate quiz")
        print("4.  Extract decisions and action items")
        print("5.  Generate flashcards")
        print("6.  Detect knowledge gaps")
        print("7.  Compare two documents")
        print("8.  Ask follow-up questions")
        print("9.  Exit")
        print("---------------------------------------------")

        try:
            choice = input("\nEnter your choice (1-9): ").strip()

            if choice == "9":
                print("\nThank you for using DocuMind!")
                break

            if choice not in [str(i) for i in range(1, 9)]:
                print("\nInvalid choice. Please select 1-9.")
                continue

            # Document comparison requires two files
            if choice == "7":
                path_a = input("\nEnter path for Document A: ").strip()
                path_b = input("Enter path for Document B: ").strip()

                if not path_a or not path_b:
                    print("\nPlease provide both file paths.")
                    continue

                document_a = read_file(path_a)
                document_b = read_file(path_b)

                print("\nComparing documents...")
                result = compare_documents(document_a, document_b)

                title = "DOCUMENT COMPARISON REPORT"

            else:
                file_path = input("\nEnter document path: ").strip()

                if not file_path:
                    print("\nPlease enter a file path.")
                    continue

                text = read_file(file_path)

                if choice == "1":
                    length = input(
                        "Choose summary length (short/medium/long): "
                    ).strip().lower()

                    if length not in ["short", "medium", "long"]:
                        print("\nInvalid summary length.")
                        continue

                    if length == "medium":
                        result = get_cached_summary(text)
                    else:
                        result = summarize(text, length)

                    title = "DOCUMENT SUMMARY"

                elif choice == "2":
                    print("\nExtracting key points...")
                    result = key_points(text)
                    title = "KEY POINTS"

                elif choice == "3":
                    print("\nGenerating quiz...")
                    result = quiz_me(text)
                    title = "REVISION QUIZ"

                elif choice == "4":
                    print("\nExtracting decisions and action items...")
                    result = extract_actions(text)
                    title = "ACTION & DECISION REPORT"

                elif choice == "5":
                    print("\nGenerating flashcards...")
                    result = generate_flashcards(text)
                    title = "STUDY FLASHCARDS"

                elif choice == "6":
                    print("\nAnalyzing knowledge gaps...")
                    result = detect_knowledge_gaps(text)
                    title = "KNOWLEDGE GAP ANALYSIS"

                elif choice == "8":
                    from conversation import Conversation

                    print("\nPreparing document context...")
                    summary = get_cached_summary(text)

                    conversation = Conversation(summary)

                    print("\nDocuMind is ready! Ask your questions.")
                    print("Type 'back' to return to the main menu.")

                    while True:
                        question = input("\nYou: ").strip()

                        if question.lower() == "back":
                            break

                        try:
                            answer = conversation.ask(question)
                            print(f"\nDocuMind: {answer}")

                        except RuntimeError as exc:
                            print(f"\nDocuMind error: {exc}")

                    continue

            print("\n=============================================")
            print(f"          DOCUMIND — {title}")
            print("=============================================\n")
            print(result)
            print("\n=============================================")

        except EOFError:
            print("\nInput stream closed. Exiting DocuMind.")
            break

        except KeyboardInterrupt:
            print("\n\nDocuMind stopped by user.")
            break

        except (FileNotFoundError, ValueError, RuntimeError) as exc:
            print(f"\nDocuMind error: {exc}")

        except Exception as exc:
            print(f"\nUnexpected error: {exc}")


if __name__ == "__main__":
    main()
