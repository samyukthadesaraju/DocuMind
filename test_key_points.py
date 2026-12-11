
from pathlib import Path

from main import summarize_document, key_points
from prompts.text_processor import split_sections

text = Path("samples/week2_test.md").read_text(
    encoding="utf-8"
)

sections = split_sections(text)

summary = summarize_document(sections)

points = key_points(summary)

print("\n========== KEY POINTS ==========")
print(points)
