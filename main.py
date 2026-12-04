
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import errors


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


def create_prompt(text, length):
    """Create a prompt based on the selected summary length."""

    if length == "short":
        instructions = """
        Write a concise summary in 2-3 sentences.
        Include only the most important information.
        Do not add a separate key takeaways section.
        Keep the response under 60 words.
        """

    elif length == "medium":
        instructions = """
        Write a clear summary using 4-6 bullet points.
        Cover the main ideas and important supporting details.
        Keep the response under 150 words.
        Do not repeat information.
        """

    else:
        instructions = """
        Write a detailed and well-organized summary.
        Include:
        1. An overview of the document.
        2. The main ideas and supporting details.
        3. Important findings or arguments.
        4. Key takeaways.

        Use headings and bullet points where appropriate.
        Keep the response under 350 words.
        """

    return f"""
    You are DocuMind, an intelligent document summarization assistant.

    Summarize the following document according to these instructions:

    {instructions}

    IMPORTANT:
    - Only use information from the supplied document.
    - Do not invent facts or add outside information.
    - Make the summary easy to understand.

    DOCUMENT:
    {text}
    """


def summarize(text, length="medium"):
    """Generate a summary using the Gemini API."""

    if not text or not text.strip():
        raise ValueError("The document is empty.")

    if length not in ["short", "medium", "long"]:
        raise ValueError("Invalid summary length.")

    prompt = create_prompt(text, length)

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


def read_file(file_path):
    """Read text from a .txt document."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("File not found. Check the file path.")

    if not path.is_file():
        raise ValueError("The selected path is not a file.")

    if path.suffix.lower() != ".txt":
        raise ValueError("Only .txt files are supported in Week 1.")

    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(
            "Could not read this file. Please use a UTF-8 encoded text file."
        ) from exc

    if not text.strip():
        raise ValueError("The selected file is empty.")

    return text


def main():
    """Run the DocuMind command-line application."""

    print("\n=============================================")
    print("                 DOCUMIND")
    print("          AI Document Summarizer")
    print("=============================================")

    print("\nSummary modes: short | medium | long")
    print("Type 'quit' to exit.")

    while True:
        try:
            file_path = input("\nEnter file path: ").strip()

            if not file_path:
                print("Please enter a file path.")
                continue

            if file_path.lower() == "quit":
                print("\nThank you for using DocuMind!")
                break

            text = read_file(file_path)

            length = input(
                "Choose summary length (short/medium/long): "
            ).strip().lower()

            if length == "quit":
                print("\nThank you for using DocuMind!")
                break

            if length not in ["short", "medium", "long"]:
                print("Invalid choice. Choose short, medium, or long.")
                continue

            print("\nAnalyzing document...")

            summary = summarize(text, length)

            print("\n=============================================")
            print("              DOCUMIND SUMMARY")
            print("=============================================\n")
            print(summary)
            print("\n=============================================")

        except EOFError:
            print("\n\nInput stream closed. Exiting DocuMind.")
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
