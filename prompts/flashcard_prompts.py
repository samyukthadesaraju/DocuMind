
def create_flashcard_prompt(text):
    """Create a prompt to generate study flashcards."""

    return f"""
    You are DocuMind, an intelligent study assistant.

    Create 5-10 useful question-and-answer flashcards
    based on the document below.

    REQUIREMENTS:
    - Each flashcard must test one important concept.
    - Include a mix of factual and conceptual questions.
    - Keep questions clear and answers concise.
    - Focus on important definitions, concepts, processes,
      and relationships.
    - Avoid duplicate or repetitive questions.
    - Use only information from the document.
    - Do not invent facts or introduce outside information.

    FORMAT:

    Flashcard 1
    Q: [Question]
    A: [Answer]

    Flashcard 2
    Q: [Question]
    A: [Answer]

    Continue until all flashcards are generated.

    DOCUMENT:
    {text}
    """
