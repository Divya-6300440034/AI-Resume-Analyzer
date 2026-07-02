import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_resume(resume_text, job_description):
    prompt = f"""
You are an expert ATS Resume Analyzer.

Compare the following Resume with the Job Description.

Resume:
{resume_text}

Job Description:
{job_description}

Provide your response in this format:

ATS Score: xx%

Match Score: xx%

Missing Skills:
- Skill 1
- Skill 2

Strengths:
- Point 1
- Point 2

Suggestions:
- Suggestion 1
- Suggestion 2

Final Recommendation:
Selected / Needs Improvement
"""

    response = model.generate_content(prompt)

    return response.text