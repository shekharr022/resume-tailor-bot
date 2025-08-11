import streamlit as st
import openai
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

st.title("Resume Tailor Bot ✨")
st.write("Tailor your resume to match a specific job description using AI.")

job_desc = st.text_area("Paste the Job Description here:")
resume_text = st.text_area("Paste Your Current Resume here:")

if st.button("Tailor Resume"):
    if job_desc.strip() and resume_text.strip():
        prompt = f"""You are a professional resume editor.
        Modify the following resume so it matches this job description,
        highlighting relevant skills and experiences without adding false information.
        
        Job Description:
        {job_desc}

        Resume:
        {resume_text}
        """
        
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        tailored_resume = response.choices[0].message["content"]
        st.subheader("Tailored Resume")
        st.write(tailored_resume)
    else:
        st.warning("Please paste both job description and resume.")
