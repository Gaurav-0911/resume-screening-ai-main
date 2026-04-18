import os
import json
import re
from dotenv import load_dotenv

from chains.extract_chain import extract_chain
from chains.match_chain import match_chain
from chains.score_chain import score_chain
from chains.explain_chain import explain_chain

from langchain_core.runnables import RunnableLambda


# Load environment variables
load_dotenv()


# ---------------------------
# Utility Functions
# ---------------------------

def load_file(path: str) -> str:
    """Load text file content"""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def clean_score_output(score_raw: str) -> int:
    """Extract numeric score safely from LLM output"""
    cleaned = re.sub(r"```json|```", "", score_raw).strip()

    try:
        return json.loads(cleaned)["score"]
    except:
        match = re.search(r"\d{1,3}", cleaned)
        return int(match.group()) if match else 0


# ---------------------------
# Load Job Description (global)
# ---------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JD_PATH = os.path.join(BASE_DIR, "data", "job_description.txt")

job_description = load_file(JD_PATH)


# ---------------------------
# Main Pipeline Logic
# ---------------------------

def run_pipeline(resume_path: str):
    """Run full resume screening pipeline"""

    resume = load_file(resume_path)

    # Step 1: Extract
    resume_data = extract_chain.invoke(
        {"resume": resume},
        config={"run_name": "extract"}
    )

    # Step 2: Match
    match_data = match_chain.invoke(
        {
            "resume_data": resume_data,
            "job_description": job_description
        },
        config={"run_name": "match"}
    )

    # Step 3: Score
    score_raw = score_chain.invoke(
        {"match_data": match_data},
        config={"run_name": "score"}
    )

    print("\n[DEBUG] Raw Score Output:\n", score_raw)

    score = clean_score_output(score_raw)

    # Step 4: Explain
    explanation = explain_chain.invoke(
        {
            "score": score,
            "match_data": match_data
        },
        config={"run_name": "explain"}
    )

    print("\n===== FINAL RESULT =====")
    print(f"Score: {score}")
    print(f"Explanation: {explanation}\n")

    return score, explanation


# ---------------------------
# LangChain Runnable Wrapper
# ---------------------------

pipeline = RunnableLambda(
    lambda resume_path: run_pipeline(resume_path)
).with_config({"run_name": "resume_pipeline"})


# ---------------------------
# Entry Point
# ---------------------------

def main():
    print("🚀 Resume Screening AI Running...\n")

    sample_resume = os.path.join(BASE_DIR, "data", "strong_resume.txt")

    print("Testing with Strong Candidate...\n")
    pipeline.invoke(sample_resume)


if __name__ == "__main__":
    main()