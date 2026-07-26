import streamlit as st
from utils.skill_extractor import extract_skills
from utils.pdf_parser import extract_text_from_pdf
from utils.ats_score import calculate_ats_score
from utils.job_roles import JOB_ROLES
from utils.resume_feedback import generate_feedback
from utils.role_predictor import predict_job_role
from utils.jd_matcher import match_resume_with_jd
from AWS.s3_upload import upload_resume
from utils.pdf_report import generate_pdf
# -----------------------------------
# Page Configuration
# -----------------------------------
st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

# -----------------------------------
# Title
# -----------------------------------
st.title("📄 AI Resume Screening System")
st.markdown("### Upload your Resume and get AI-based analysis")

# -----------------------------------
# Select Job Role
# -----------------------------------
selected_role = st.selectbox(
    "💼 Select Job Role",
    list(JOB_ROLES.keys())
)

# -----------------------------------
# Job Description
# -----------------------------------
st.subheader("📋 Paste Job Description")

job_description = st.text_area(
    "Enter Job Description",
    height=180
)

# -----------------------------------
# Upload Resume
# -----------------------------------
uploaded_file = st.file_uploader(
    "Upload Resume (PDF Only)",
    type=["pdf"]
)

# -----------------------------------
# Main Logic
# -----------------------------------
if uploaded_file is not None:

    # Upload Resume to S3
    upload_resume(uploaded_file)

    st.success("☁️ Resume Uploaded to Amazon S3 Successfully")
    st.success("✅ Resume Uploaded Successfully")

    # Extract Resume Text
    resume_text = extract_text_from_pdf(uploaded_file)

    # Extract Skills
    skills = extract_skills(resume_text)

    # Predict Best Role
    recommended_role = predict_job_role(skills)

    # Required Skills for Selected Role
    required_skills = JOB_ROLES[selected_role]

    # ATS Score
    score, missing_skills = calculate_ats_score(
        skills,
        required_skills
    )

    # Resume Feedback
    feedback, suggestions = generate_feedback(
        score,
        missing_skills
    )

    # -----------------------------------
    # JD Matching
    # -----------------------------------
    jd_score = None
    matched_skills = []
    jd_missing_skills = []

    if job_description.strip():

        jd_score, matched_skills, jd_missing_skills = match_resume_with_jd(
            resume_text,
            job_description
        )

    # -----------------------------------
    # Recommended Role
    # -----------------------------------
    st.subheader("💼 Recommended Job Role")

    st.success(f"🎯 {recommended_role}")

    # -----------------------------------
    # Skills
    # -----------------------------------
    st.subheader("🛠 Detected Skills")

    if skills:
        for skill in skills:
            st.success(skill)
    else:
        st.warning("No skills detected.")

    # -----------------------------------
    # ATS Score
    # -----------------------------------
    st.subheader("📊 ATS Score")

    st.progress(score / 100)

    st.metric(
        label="Resume ATS Score",
        value=f"{score}%"
    )

    # -----------------------------------
    # Missing Skills
    # -----------------------------------
    st.subheader("❌ Missing Skills")

    if missing_skills:
        for skill in missing_skills:
            st.warning(skill)
    else:
        st.success("🎉 Excellent! No Missing Skills")

    # -----------------------------------
    # Resume Feedback
    # -----------------------------------
    st.subheader("📝 Resume Feedback")

    st.info(feedback)

    # -----------------------------------
    # Suggestions
    # -----------------------------------
    st.subheader("💡 Improvement Suggestions")

    if suggestions:
        for suggestion in suggestions:
            st.write("✅", suggestion)
    else:
        st.success("No Suggestions")

    # -----------------------------------
    # JD Matching Result
    # -----------------------------------
    if job_description.strip():

        st.subheader("📋 Job Description Match")

        st.metric(
            "JD Match Score",
            f"{jd_score}%"
        )

        st.subheader("✅ Matched Skills")

        if matched_skills:
            for skill in matched_skills:
                st.success(skill)
        else:
            st.warning("No matched skills found.")

        st.subheader("❌ Skills Missing For This Job")

        if jd_missing_skills:
            for skill in jd_missing_skills:
                st.warning(skill)
        else:
            st.success("🎉 Excellent! All JD Skills Matched.")
                # -----------------------------------
    # PDF Report
    # -----------------------------------
    pdf_file = "reports/resume_report.pdf"

    generate_pdf(
        pdf_file,
        recommended_role,
        score,
        skills,
        missing_skills,
        feedback,
        suggestions
    )

    with open(pdf_file, "rb") as file:

        st.download_button(
            label="📥 Download PDF Report",
            data=file,
            file_name="AI_Resume_Report.pdf",
            mime="application/pdf"
        )
    # -----------------------------------
    # Resume Text
    # -----------------------------------
    st.subheader("📄 Extracted Resume Text")

    st.text_area(
        "Resume Content",
        resume_text,
        height=400
    )