import streamlit as st
from resume_parser import extract_text_from_pdf
from gemini_service import analyze_resume

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# -------------------------------
# Title
# -------------------------------
st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and compare it with a Job Description using AI.")

# -------------------------------
# Resume Upload
# -------------------------------
uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

# -------------------------------
# Job Description
# -------------------------------
job_description = st.text_area(
    "Paste Job Description",
    height=200
)

# -------------------------------
# Resume Processing
# -------------------------------
if uploaded_file:

    # Extract text from PDF
    resume_text = extract_text_from_pdf(uploaded_file)

    st.success("✅ Resume uploaded successfully!")

    st.subheader("Extracted Resume Text")

    st.text_area(
        "Resume Content",
        resume_text,
        height=300,
        key="resume_text"
    )

    # Analyze Button
    if st.button("🚀 Analyze Resume"):

        if job_description.strip() == "":
            st.warning("⚠ Please enter a Job Description.")
        else:

            with st.spinner("Analyzing Resume..."):

                result = analyze_resume(
                    resume_text,
                    job_description
                )

            st.success("✅ Analysis Completed!")

            # ATS Score (Temporary)

            st.subheader("📊 Analysis Result")

            st.write(result)

            # Download Report
            st.download_button(
                label="📥 Download Report",
                data=result,
                file_name="resume_analysis.txt",
                mime="text/plain"
            )