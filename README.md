# AI Resume Screening System with LLM Tracing

## Overview

This project implements an AI-powered resume screening pipeline using Large Language Models (LLMs). It evaluates candidate resumes against a job description and generates structured outputs including skill extraction, match analysis, scoring, and explanation.

The system is designed with modular pipelines and integrated tracing using LangSmith for observability and debugging.

---

## Key Features

* Automated resume analysis using LLMs
* Skill extraction and structured parsing
* Resume–job description matching
* Candidate scoring (0–100 scale)
* Explainable output for decision transparency
* End-to-end pipeline tracing with LangSmith

---

## Tech Stack

* Python
* LangChain
* LangSmith (Tracing & Observability)
* Groq LLM API

---

## System Architecture

Pipeline Flow:

Resume → Extract → Match → Score → Explain

Each stage is implemented as a modular chain for better maintainability and debugging.

---

## Project Structure

```text
resume-screening-ai/
│
├── chains/          # Pipeline modules (extract, match, score, explain)
├── prompts/         # Prompt templates for LLM interactions
├── data/            # Sample resumes and job description
├── main.py          # Entry point for pipeline execution
├── requirements.txt
└── README.md
```

---

## Pipeline Stages

1. Extract
   Parses resume and extracts structured information such as skills, experience, and roles.

2. Match
   Compares extracted resume data with the job description.

3. Score
   Generates a quantitative score representing candidate suitability.

4. Explain
   Produces a human-readable explanation for the assigned score.

---

## Sample Evaluation

| Candidate Type | Expected Outcome |
| -------------- | ---------------- |
| Strong         | High Score       |
| Average        | Moderate Score   |
| Weak           | Low Score        |

---

## LangSmith Tracing

The system integrates LangSmith for step-by-step pipeline tracing.

Add screenshots below:

* Pipeline Overview
* Extract Stage
* Match Stage
* Score Stage
* Explain Stage
* Debug Case (Low-scoring candidate)

Example:

```text
assets/pipeline.png
assets/extract.png
```

---

## Environment Setup

Create a `.env` file in the project root:

```env
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_api_key
GROQ_API_KEY=your_groq_api_key
```

---

## Installation & Usage

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the pipeline:

```bash
python main.py
```

---

## Future Enhancements

* Web interface (Streamlit / Flask)
* Support for PDF and DOCX resume parsing
* Batch processing of multiple resumes
* Improved scoring models and evaluation metrics

---

## Author

 Kumar Gaurav
