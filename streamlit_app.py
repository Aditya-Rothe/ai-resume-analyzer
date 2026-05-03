import streamlit as st
import fitz  # PyMuPDF
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import random

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>
body {
    background-color: #0E1117;
}
.main {
    background-color: #0E1117;
}
h1, h2, h3 {
    color: #FFFFFF;
}
.card {
    background-color: #1E1E2F;
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 15px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.3);
}
.stButton>button {
    background-color: #6C63FF;
    color: white;
    border-radius: 10px;
    padding: 10px 20px;
    border: none;
}
.stButton>button:hover {
    background-color: #5848d6;
}
p, li {
    color: #D1D5DB;
}
</style>
""", unsafe_allow_html=True)

# -------------------- LOAD MODEL (CACHED) --------------------
@st.cache_resource
def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

model = load_model()

# -------------------- SKILL LIST --------------------
skill_list = [
    "python", "sql", "machine learning", "deep learning",
    "nlp", "tensorflow", "pytorch", "fastapi", "flask",
    "docker", "aws", "pandas", "numpy", "scikit-learn",
    "data analysis", "data visualization"
]

# -------------------- QUESTION BANK --------------------
question_bank = {
    "python": ["What are decorators?", "Explain generators in Python."],
    "machine learning": ["What is overfitting?", "Explain bias-variance tradeoff."],
    "sql": ["What is JOIN?", "Difference between INNER and LEFT JOIN?"],
    "deep learning": ["What is a neural network?", "Explain backpropagation."],
    "nlp": ["What is TF-IDF?", "What are word embeddings?"]
}

# -------------------- FUNCTIONS --------------------
def extract_text(pdf):
    doc = fitz.open(stream=pdf.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def extract_skills(text):
    text = text.lower()
    return list(set([skill for skill in skill_list if skill in text]))

def generate_questions(skills):
    qs = []
    for skill in skills:
        if skill in question_bank:
            qs.extend(question_bank[skill])
    random.shuffle(qs)
    return qs[:5]

# -------------------- UI --------------------
st.title("🚀 AI Resume Analyzer + Interview Prep")
st.caption("Smart Resume Matching • Skill Gap Detection • Interview Questions")

col1, col2 = st.columns(2)

with col1:
    resume_file = st.file_uploader("📄 Upload Resume (PDF)", type=["pdf"])

with col2:
    jd_text = st.text_area("📝 Paste Job Description")

analyze = st.button("🔍 Analyze Resume")

# -------------------- MAIN LOGIC --------------------
if analyze:
    if resume_file and jd_text:
        with st.spinner("Analyzing your resume... 🚀"):

            resume_text = extract_text(resume_file)

            # Limit text for speed
            resume_text = resume_text[:3000]
            jd_text = jd_text[:2000]

            # Embeddings
            emb1 = model.encode(resume_text)
            emb2 = model.encode(jd_text)

            score = cosine_similarity([emb1], [emb2])[0][0] * 100

            # Skills
            res_skills = extract_skills(resume_text)
            jd_skills = extract_skills(jd_text)

            missing = list(set(jd_skills) - set(res_skills))

            # Questions
            questions = generate_questions(jd_skills)

        # -------------------- OUTPUT --------------------

        # Match Score
        st.subheader("📊 Match Score")
        st.progress(int(score))
        st.markdown(f"### {round(score,2)}% Match")

        # Skills
        col3, col4 = st.columns(2)

        with col3:
            st.subheader("✅ Resume Skills")
            st.markdown(f"<div class='card'>{', '.join(res_skills) if res_skills else 'No skills detected'}</div>", unsafe_allow_html=True)

        with col4:
            st.subheader("❌ Missing Skills")
            st.markdown(f"<div class='card'>{', '.join(missing) if missing else 'No missing skills 🎉'}</div>", unsafe_allow_html=True)

        # Suggestions
        st.subheader("💡 Suggestions")

        suggestions = []

        if missing:
            suggestions.append(f"Add these skills: {', '.join(missing)}")

        if len(resume_text.split()) < 300:
            suggestions.append("Increase resume content with more project details")

        if not any(char.isdigit() for char in resume_text):
            suggestions.append("Add measurable achievements (e.g., improved accuracy by 20%)")

        for s in suggestions:
            st.markdown(f"<div class='card'>• {s}</div>", unsafe_allow_html=True)

        # Questions
        st.subheader("🎯 Interview Questions")

        for q in questions:
            st.markdown(f"<div class='card'>• {q}</div>", unsafe_allow_html=True)

    else:
        st.warning("⚠️ Please upload resume and enter job description")