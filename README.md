# 🚀 AI Resume Analyzer + Interview Prep

An end-to-end AI-powered web application that analyzes resumes against job descriptions and provides intelligent insights, skill gap analysis, and interview preparation.

---

## 📌 Overview

This project helps users understand how well their resume matches a specific job role by using Natural Language Processing (NLP) techniques. It also provides actionable suggestions and generates interview questions based on the job description.

---

## ✨ Features

* 📄 Upload Resume (PDF)
* 📝 Paste Job Description
* 📊 Match Score Calculation (Semantic Similarity)
* ✅ Skill Extraction from Resume
* ❌ Skill Gap Detection
* 💡 Resume Improvement Suggestions
* 🎯 Interview Question Generator
* ⚡ Fast & Interactive UI

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit** (Frontend + UI)
* **Sentence Transformers** (NLP embeddings)
* **Scikit-learn** (Cosine similarity)
* **PyMuPDF** (PDF text extraction)

---

## 🧠 How It Works

1. Extracts text from uploaded resume (PDF)
2. Converts resume & job description into embeddings
3. Computes similarity score using cosine similarity
4. Extracts skills using keyword matching
5. Compares skills to find missing ones
6. Generates suggestions and interview questions

---

## 🌐 Live Demo

👉 https://ai-resume-analyzer-7cyrxz9m6wm9tpzkna3zn8.streamlit.app/

---


## 📂 Project Structure

ai-resume-analyzer/
│
├── app.py                # Main Streamlit app
├── requirements.txt     # Dependencies
├── README.md            # Project documentation
├── .gitignore           # Ignored files

---

## 🚀 Installation & Run Locally

```bash
# Clone the repository
git clone https://github.com/your-username/ai-resume-analyzer.git

# Navigate to folder
cd ai-resume-analyzer

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

---

## 🔮 Future Improvements

* AI-based answer evaluation system
* Resume scoring with detailed feedback
* PDF report generation
* Improved UI/UX with animations
* Integration with job APIs

---

## 🙌 Author

**Aditya Rothe**

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share it!
