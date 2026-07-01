import streamlit as st
from reviewer import run_flake8, run_black, run_radon

st.title("AI Code Reviewer")

uploaded_file = st.file_uploader("Upload Python File", type=["py"])

if uploaded_file is not None:
    filename = uploaded_file.name

    with open(filename, "wb") as f:
        f.write(uploaded_file.read())

    st.subheader("Flake8 Report")
    st.code(run_flake8(filename))

    st.subheader("Black Report")
    st.code(run_black(filename))

    st.subheader("Complexity Report")
    st.code(run_radon(filename))