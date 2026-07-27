import streamlit as st

BUCKET_NAME = "resume-screening-project-yuvi"

AWS_ACCESS_KEY = st.secrets["AWS_ACCESS_KEY_ID"]
AWS_SECRET_KEY = st.secrets["AWS_SECRET_ACCESS_KEY"]
REGION = st.secrets["AWS_DEFAULT_REGION"]