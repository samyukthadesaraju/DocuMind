
from main import client, MODEL_NAME
import time
from google.genai import errors
from httpx2 import TimeoutException


class Conversation:
    """Handle follow-up questions about a document."""

    def __init__(self, summary):
        if not summary or not summary.strip():
            raise ValueError("Summary cannot be empty.")

        self.summary = summary
        self.history = []

    def ask(self, question):
        """Answer a follow-up question using document context."""

        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        prompt = f"""
        You are DocuMind, an intelligent document assistant.

        Answer the user's question using the document summary
        and conversation history provided below.

        IMPORTANT:
        - Use only information supported by the document summary.
        - Do not invent facts.
        - If the answer is not available, say so clearly.
        - Keep the answer easy to understand.

        DOCUMENT SUMMARY:
        {self.summary}

        CONVERSATION HISTORY:
        {self.history}

        USER QUESTION:
        {question}
        """

        
        for attempt in range(3):
            try:
                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=prompt
                )

                if not response.text:
                    raise RuntimeError(
                        "Gemini returned an empty response."
                    )

                answer = response.text.strip()

                self.history.append({
                    "question": question,
                    "answer": answer
                })

                return answer

            except (TimeoutException, TimeoutError, ConnectionError) as exc:
                if attempt < 2:
                    wait_time = 2 ** (attempt + 1)
                    print(
                        f"Connection timed out. "
                        f"Retrying in {wait_time} seconds..."
                    )
                    time.sleep(wait_time)
                else:
                    raise RuntimeError(
                        "Gemini is taking too long to respond. "
                        "Please try again."
                    ) from exc

            except errors.APIError as exc:
                raise RuntimeError(
                    f"Gemini API error: {exc.message}"
                ) from exc

