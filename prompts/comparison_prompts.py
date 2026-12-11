
def create_comparison_prompt(document_a, document_b):
    """Create a prompt to compare two documents."""

    return f"""
    You are DocuMind, an intelligent document analysis assistant.

    Compare the two documents provided below.

    Analyze them using these five categories:

    1. COMMON THEMES
    - Identify topics, ideas, or objectives shared by both documents.

    2. KEY DIFFERENCES
    - Identify differences in facts, approaches, methods,
      opinions, conclusions, or proposed plans.

    3. UNIQUE INFORMATION
    - Identify important information present in only one document.
    - Clearly mention whether it belongs to Document A or B.

    4. CONTRADICTIONS
    - Identify claims that directly conflict with each other.
    - Do not classify ordinary differences or additional details
      as contradictions.
    - If no direct contradictions exist, say so.

    5. OVERALL COMPARISON
    - Summarize the most important similarities and differences.

    IMPORTANT RULES:
    - Use only information from the two documents.
    - Do not invent facts or assume missing information.
    - Clearly distinguish differences from contradictions.
    - Preserve important dates, figures, and technical details.
    - If a category has no relevant findings, say "None found".
    - Keep the analysis clear and organized.
    - If the documents describe separate proposals, versions, or scenarios, do not label their differing plans as direct contradictions.
    - Report such cases under KEY DIFFERENCES instead.
    - Reserve CONTRADICTIONS for incompatible claims about the same subject, event, version, or factual situation.

    DOCUMENT A:
    {document_a}

    DOCUMENT B:
    {document_b}
    """
