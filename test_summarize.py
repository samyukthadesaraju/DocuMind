
from pathlib import Path

from main import summarize_document
from prompts.text_processor import split_sections

text = Path("samples/week2_test.md").read_text(
    encoding="utf-8"
)

sections = split_sections(text)

print(f"Found {len(sections)} sections.")

final_summary = summarize_document(sections)

print("\n========== FINAL SUMMARY ==========")
print(final_summary)
