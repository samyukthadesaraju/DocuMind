
from pathlib import Path

from main import get_cached_summary, summarize_document
from prompts.text_processor import split_sections
from conversation import Conversation

text = Path("samples/week2_test.md").read_text(
    encoding="utf-8"
)

sections = split_sections(text)

summary = get_cached_summary(text)

chat = Conversation(summary)

print("\n========== DOCUMIND CHAT ==========")

while True:
    question = input("\nYou: ")

    if question.lower() == "quit":
        break

    answer = chat.ask(question)

    print("\nDocuMind:", answer)
