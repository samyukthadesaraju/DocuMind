
def create_summary_prompt(text, length="medium"):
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

    elif length == "long":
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

    else:
        raise ValueError("Invalid summary length.")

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


def create_combined_summary_prompt(section_summaries):
    """Create a prompt to combine individual section summaries."""

    summaries = "\n\n".join(
        section_summaries
    )

    return f"""
    You are DocuMind, an intelligent document summarization assistant.

    You are given summaries of different sections of a document.

    Your task is to combine them into one coherent summary.

    IMPORTANT:
    - Preserve all important information.
    - Remove repetitive points.
    - Maintain the logical flow of the original document.
    - Connect related ideas across sections.
    - Do not introduce information that is not provided.
    - Use clear headings and bullet points where appropriate.

    SECTION SUMMARIES:

    {summaries}
    """

def create_key_points_prompt(text):
    """Create a prompt to extract key points."""

    return f"""
    You are DocuMind, an intelligent document analysis assistant.

    Extract 5-8 important key points from the following document.

    Instructions:
    - Focus on the most important facts and ideas.
    - Use clear and concise bullet points.
    - Preserve important technical terms.
    - Avoid repetition.
    - Only include information from the supplied text.
    - Do not invent information.

    DOCUMENT:

    {text}
    """

def create_quiz_prompt(text):
    """Create a prompt to generate revision questions."""

    return f"""
    You are DocuMind, an intelligent learning assistant.

    Generate 3-5 revision questions based on the supplied document.

    Instructions:
    - Cover the most important concepts.
    - Include a mix of conceptual and factual questions.
    - Provide a clear answer immediately after each question.
    - Ensure every answer is supported by the document.
    - Do not introduce outside information.
    - Avoid ambiguous questions.

    Use this format:

    Q1. [Question]
    Answer: [Answer]

    DOCUMENT:

    {text}
    """
