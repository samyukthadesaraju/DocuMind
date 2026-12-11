
import re


def split_sections(text, max_chars=2000):
    """Split document text into meaningful sections."""

    if not text or not text.strip():
        raise ValueError("Document text cannot be empty.")

    # Check whether the document contains Markdown headings
    if re.search(r'(?m)^#{1,6}\s', text):
        sections = re.split(
            r'(?m)(?=^#{1,6}\s)',
            text
        )
    else:
        sections = re.split(r'\n\s*\n', text)

    result = []

    for section in sections:
        section = section.strip()

        if not section:
            continue

        while len(section) > max_chars:
            split_at = section.rfind(" ", 0, max_chars)

            if split_at == -1:
                split_at = max_chars

            result.append(section[:split_at].strip())
            section = section[split_at:].strip()

        if section:
            result.append(section)

    return result
