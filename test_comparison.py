
from main import compare_documents

document_a = """
Project Proposal: AI Attendance System

Objective:
Build an AI-powered attendance system using facial recognition.

Technology:
- Python
- OpenCV
- MySQL database

Timeline:
The project will be completed in 3 months.

Team:
Three developers will work on the project.

Privacy:
Student facial data will be stored locally.
"""

document_b = """
Project Proposal: Smart Attendance Platform

Objective:
Develop an automated attendance platform using facial recognition.

Technology:
- Python
- OpenCV
- PostgreSQL database

Timeline:
The project is expected to be completed in 5 months.

Team:
Four developers will work on the project.

Privacy:
Student facial data will be encrypted and stored on a cloud server.
"""

result = compare_documents(document_a, document_b)

print("\nDOCUMIND — DOCUMENT COMPARISON REPORT\n")
print(result)
