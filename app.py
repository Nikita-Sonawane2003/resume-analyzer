import streamlit as st
import PyPDF2
import pandas as pd

st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

skills_db = [
    "python", "java", "c++", "machine learning",
    "data analysis", "sql", "html", "css", "javascript",
    "excel", "power bi", "tensorflow", "pytorch",
    "react", "networking", "aws", "azure", "linux",
    "deep learning", "data structures", "algorithms",
    "cryptography", "ethical hacking"
]

def extract_text(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text.lower()

if uploaded_file is not None:
    text = extract_text(uploaded_file)

    # ================= SKILLS FOUND =================
    st.subheader("📌 Skills Found")
    found_skills = [skill for skill in skills_db if skill in text]

    if found_skills:
        for skill in found_skills:
            st.success(skill)
    else:
        st.warning("No skills found")

    # ================= MISSING SKILLS =================
    st.subheader("💡 Suggested Skills")
    missing_skills = list(set(skills_db) - set(found_skills))

    for skill in missing_skills:
        st.info(skill)

    # ================= ROLES =================
    roles = {
        "Data Scientist": ["python", "machine learning", "sql", "statistics"],
        "Web Developer": ["html", "css", "javascript", "react"],
        "Data Analyst": ["excel", "sql", "power bi", "data analysis"],
        "Machine Learning Engineer": ["python", "deep learning", "tensorflow", "pytorch"],
        "Software Developer": ["java", "c++", "data structures", "algorithms"],
        "Cybersecurity Analyst": ["network security", "cryptography", "ethical hacking", "linux"],
        "Cloud Engineer": ["linux", "networking", "aws", "azure"]
    }

    role = st.selectbox("Select Role", list(roles.keys()))
    role_skills = roles[role]

    matched = [skill for skill in role_skills if skill in text]

    # ================= MATCH SCORE =================
    score = (len(matched) / len(role_skills)) * 100

    st.subheader("📊 Match Score")
    st.progress(int(score))
    st.write(f"{score:.2f}% match")

    # ================= GRAPH =================
    st.subheader("📊 Skills Graph (Role-Based)")

    matched_count = len(matched)
    missing_count = len(role_skills) - len(matched)

    data = {
    "Category": ["Matched Skills", "Missing Skills"],
    "Count": [matched_count, missing_count]
}

    df = pd.DataFrame(data)
    st.bar_chart(df.set_index("Category"))