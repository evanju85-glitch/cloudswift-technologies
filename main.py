from enum import Enum
import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()


class PrimaryDomain(str, Enum):
    BACKEND = "Backend"
    FRONTEND = "Frontend"
    AI_ML = "AI/ML"
    CLOUD_DEVOPS = "Cloud/DevOps"
    OTHER = "Other"


class CandidateProfile(BaseModel):
    name: str
    email: str
    skills: list[str]
    experience_years: float
    primary_domain: PrimaryDomain


def main() -> None:
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    sample_resumes = [
        """
        Name: Karthik Rao
        Email: karthik.rao@example.com
        Experience: 3.5 years as a Backend Engineer
        Skills: Python, FastAPI, PostgreSQL, Docker
        """,
        """
        meera iyer - meera.ui@example.com | ~2 yrs frontend exp
        worked on react, typescript, html, css, tailwind
        """,
        """
        RESUME DUMP >>> Devansh Verma // devansh.ml@example.com
        5 yrs exp in machine learning, python, pytorch, sql, aws
        built recommendation models and deployment pipelines
        """,
    ]

    for index, resume_text in enumerate(sample_resumes, start=1):
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"Extract the candidate profile from this resume:\n{resume_text}",
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=CandidateProfile,
            ),
        )

        if response.parsed is not None:
            data = json.loads(response.parsed.model_dump_json())
        else:
            data = json.loads(response.text)

        print(f"=== Sample {index} ===")
        print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()