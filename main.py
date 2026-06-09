import streamlit as st
from Response.utils import get_response
from ResumeParser.parser import pdf_text
from Prompts.prompt import input_prompt
from Response.ats_score import calculate_ats_score
from Response.skill_extractor import extract_skills
from Response.onet_loader import load_skills
from Response.onet_loader import get_skill_list
import os
from dotenv import load_dotenv
load_dotenv()
import google.generativeai as genai
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
st.set_page_config(page_title="RESUME CHECKER")
st.header("ATS RESUME TRACKING")

job_description = st.text_input("Job Description", key="job_description")
uploaded_file = st.file_uploader("Upload Your resume", type=["pdf"])

if uploaded_file is not None:
    st.write("Resume Uploaded Successfully")


prompt1 = st.button("Evaluate")
prompt2 = st.button("Extract Skills")
#prompt3 = st.button("Percentage match")

if prompt1:
    if uploaded_file is not None:
       text_content = pdf_text(uploaded_file)
       if text_content:

        score, matched_skills, missing_skills = calculate_ats_score(
        text_content,
        job_description

    )

        st.subheader("ATS Score")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("ATS Score", f"{score}%")

        with col2:
            if score >= 80:
                st.success("Excellent Match")
            elif score >= 60:
                st.warning("Good Match")
            else:
                st.error("Needs Improvement")
        st.progress(int(score))
        st.subheader("✅Matched Skills")
        for skill in matched_skills:
           st.success(skill)
        st.subheader("❌Missing Skills")
        for skill in missing_skills:
           st.error(skill)

        get_input = input_prompt(
        text_content,
        job_description,
        score,
        matched_skills,
        missing_skills
    )

        response = get_response(get_input)
        st.subheader("📋 Suggestions & Feedback")
        st.write(response)

        #st.subheader("Analysis")
        #st.code(response)
       else:
        st.write("Please upload a valid resume")
    else:
        st.error("No file found")
if prompt2:

    if job_description:

        skills = extract_skills(job_description)

        st.subheader("Required Skills")

        st.write(skills)

    else:
        st.error("Please enter Job Description")
