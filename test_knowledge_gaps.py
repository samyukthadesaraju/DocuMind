
from main import detect_knowledge_gaps

sample_proposal = """
Project Proposal: AI-Based Student Attendance System

Objective:
Build an AI-powered attendance system that uses facial
recognition to identify students and record attendance.

Technology:
The system will use Python and OpenCV for facial recognition.
A database will store student records and attendance data.

Expected Outcome:
The system should reduce manual attendance work and
improve accuracy.

Project Team:
Three developers will work on this project.

"""

result = detect_knowledge_gaps(sample_proposal)

print("\nDOCUMIND — KNOWLEDGE GAP ANALYSIS\n")
print(result)
