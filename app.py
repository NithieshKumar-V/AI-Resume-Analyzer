import streamlit as st
from PyPDF2 import PdfReader

st.set_page_config(page_title="AI Resume Analyzer")

st.title("AI Resume Analyzer")

job_description = st.text_area(
    "Paste Job Description Here",
    height=200
)

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type="pdf"
)

if uploaded_file is not None:
    st.success("Resume uploaded successfully!")

    pdf = PdfReader(uploaded_file)

    text = ""

    for page in pdf.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text

    st.subheader("Extracted Resume Text")
    st.text_area("", text, height=300)

    skills = [
        "Python",
        "Java",
        "C",
        "C++",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "DBMS",
        "Machine Learning",
        "Git",
        "GitHub"
    ]

    found_skills = []

    for skill in skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    st.subheader("Detected Skills")

    if found_skills:
        for skill in found_skills:
            st.write("✅", skill)
    else:
        st.write("No skills detected.")

    st.subheader("Resume Score")

    score = min(len(found_skills) * 10, 100)

    st.progress(score)

    st.write(f"Your Resume Score: {score}/100")

    if job_description:

        matched_skills = []

        for skill in skills:
            if (
                skill.lower() in text.lower()
                and skill.lower() in job_description.lower()
            ):
                matched_skills.append(skill)

        match_score = int((len(matched_skills) / len(skills)) * 100)

        st.subheader("Job Match Analysis")

        st.progress(match_score)

        st.write(f"Match Score: {match_score}%")

        st.write("Matched Skills:")

        if matched_skills:
            for skill in matched_skills:
                st.write("✅", skill)
        else:
            st.write("No matching skills found.")