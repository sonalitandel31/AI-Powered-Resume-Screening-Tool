import streamlit as st
import PyPDF2
import pandas as pd
import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nlp = spacy.load("en_core_web_sm")

st.set_page_config(page_title="AI Resume Screener", layout="wide")
st.title("AI-Powered Resume Screening Tool")

st.markdown("""Upload multiple resumes and paste a job description below. This tool will compare and **rank the resumes** based on extracted keywords using TF-IDF and cosine similarity.""")

st.header("Step 1: Upload Resume PDFs")
uploaded_files = st.file_uploader("Upload one or more resume files", type=["pdf"], accept_multiple_files=True)

st.header("Step 2: Paste Job Description")
job_desc = st.text_area("Paste the job description below", height=200)

def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() or ""
    return text

def extract_keywords(text):
    doc = nlp(text)
    keywords = []
    for token in doc:
        if token.pos_ in ['NOUN', 'PROPN'] and not token.is_stop:
            keywords.append(token.lemma_.lower())
    return list(set(keywords)) 

if st.button("Rank Resumes"):
    if not uploaded_files or not job_desc.strip():
        st.error("Please upload at least one resume and enter the job description.")
    else:
        resume_texts = []
        file_names = []

        for file in uploaded_files:
            text = extract_text_from_pdf(file)
            extracted_keywords = extract_keywords(text)
            processed_resume = ' '.join(extracted_keywords)
            resume_texts.append(processed_resume)
            file_names.append(file.name)

        processed_job_desc = ' '.join(extract_keywords(job_desc))

        documents = [processed_job_desc] + resume_texts
        vectorizer = TfidfVectorizer()
        tfidf_matrix = vectorizer.fit_transform(documents)
        similarity_scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()

        results_df = pd.DataFrame({
            "Resume File": file_names,
            "Match Score": similarity_scores
        }).sort_values(by="Match Score", ascending=False)

        st.success("Resumes ranked successfully!")
        st.dataframe(results_df.reset_index(drop=True))

        csv = results_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Download Ranked Result as CSV",
            data=csv,
            file_name="ranked_resumes.csv",
            mime="text/csv"
        )