import os

from google import genai
import streamlit as st

MODEL = "gemini-2.5-flash"

st.set_page_config(page_title="Resume Tailor", page_icon="📝", layout="centered")

st.title("Resume Tailor")
st.caption("Paste your resume and a job description. Get a tailored resume and cover letter draft.")

api_key = os.environ.get("GEMINI_API_KEY", "")
if not api_key:
    api_key = st.text_input("Gemini API key", type="password", help="Free key from aistudio.google.com/apikey. Stored only for this session, not saved to disk.")

resume = st.text_area("Your current resume", height=220, placeholder="Paste your resume text here...")
job_description = st.text_area("Job description", height=220, placeholder="Paste the job posting text here...")

include_cover_letter = st.checkbox("Also draft a cover letter", value=True)

if st.button("Tailor my resume", type="primary"):
    if not api_key:
        st.error("Add your Gemini API key above first.")
    elif not resume.strip() or not job_description.strip():
        st.error("Paste both your resume and the job description.")
    else:
        client = genai.Client(api_key=api_key)

        task = "Rewrite the resume to better match the job description below. Keep it truthful to the original experience — do not invent skills, employers, or achievements. Reorder and rephrase bullet points to foreground relevant experience, and mirror keywords from the job description where genuinely applicable."
        if include_cover_letter:
            task += " After the tailored resume, add a section '---COVER LETTER---' followed by a concise, specific cover letter for this role."

        with st.spinner("Tailoring..."):
            response = client.models.generate_content(
                model=MODEL,
                contents=f"{task}\n\nRESUME:\n{resume}\n\nJOB DESCRIPTION:\n{job_description}",
            )
            result = response.text

        st.divider()
        st.subheader("Result")
        st.markdown(result)
        st.download_button("Download as text file", result, file_name="tailored_resume.txt")
