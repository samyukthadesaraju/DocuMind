
from pathlib import Path
from main import get_cached_summary, quiz_me
from prompts.text_processor import split_sections

text = Path("samples/week2_test.md").read_text(
    encoding="utf-8"
)

sections = split_sections(text)

summary = get_cached_summary(text)

quiz = quiz_me(summary)

print("\n========== DOCUMIND QUIZ ==========")
print(quiz)
