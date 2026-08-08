# AI-Powered Resume Screening Tool

A lightweight Streamlit app for ranking PDF resumes against a job description using keyword extraction and TF-IDF similarity.

## Features

- Upload multiple resume PDFs
- Paste a job description
- Extract resume and job keywords using spaCy
- Rank resumes by cosine similarity score
- Download ranked results as CSV

## Prerequisites

- Python 3.10+ recommended
- `pip` package manager

## Installation

1. Clone or download the project.
2. Open a terminal in the project folder.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Install the spaCy English model if not already installed:

```bash
python -m spacy download en_core_web_sm
```

## Usage

Run the Streamlit app:

```bash
streamlit run resume_screening_tool.py
```

Then in the browser:

1. Upload one or more resume PDF files.
2. Paste the job description text.
3. Click **Rank Resumes**.
4. View the ranked score table and download results as CSV.

## Files

- `resume_screening_tool.py` - main Streamlit application
- `requirements.txt` - Python dependencies

## Notes

- Resume PDFs should contain selectable text for extraction.
- The tool uses simple keyword extraction and similarity scoring for a fast, prototype ranking workflow.
