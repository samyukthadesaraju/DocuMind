
from main import generate_flashcards

sample_text = """
Artificial Intelligence

Artificial Intelligence (AI) is the ability of machines
to perform tasks that normally require human intelligence.
Examples include problem-solving, speech recognition,
and decision-making.

Machine Learning

Machine Learning is a subset of AI that allows computers
to learn patterns from data without being explicitly
programmed for every task.

Supervised Learning

Supervised learning uses labeled training data.
The model learns the relationship between inputs
and their correct outputs.

Unsupervised Learning

Unsupervised learning uses unlabeled data.
It identifies hidden patterns and groups in datasets.
"""

result = generate_flashcards(sample_text)

print("\nDOCUMIND — STUDY FLASHCARDS\n")
print(result)
