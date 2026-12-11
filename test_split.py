
from pathlib import Path
from prompts.text_processor import split_sections

text = Path("samples/week2_test.md").read_text(
    encoding="utf-8"
)

sections = split_sections(text)

print(f"Total sections: {len(sections)}")

for i, section in enumerate(sections, start=1):
    print(f"\n--- Section {i} ---")
    print(section)
