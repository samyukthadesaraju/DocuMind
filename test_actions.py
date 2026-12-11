
from main import extract_actions

sample_meeting = """
Project Meeting Notes

The team agreed to launch the new website by March 20.

Priya will complete the frontend design by March 10.
Rahul will handle backend API integration by March 15.

The team decided to use PostgreSQL as the database.

The budget for hosting has not been finalized.
The team still needs to decide who will handle deployment.

All team members agreed to review the website before launch.
"""

result = extract_actions(sample_meeting)

print("\nDOCUMIND — ACTION & DECISION REPORT\n")
print(result)
