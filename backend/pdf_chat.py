import streamlit as st
from backend.ollama_client import get_response
from pypdf import PdfReader

st.title("📄 AI PDF Chat Assistant")

# ------------------------
# Upload PDF
# ------------------------
uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

pdf_text = ""

if uploaded_file:

    reader = PdfReader(uploaded_file)

    for page in reader.pages:
        pdf_text += page.extract_text() or ""

    st.success("PDF uploaded successfully!")
    st.session_state["pdf_text"] = pdf_text


# ------------------------
# Summarize PDF
# ------------------------
if st.button("Summarize PDF"):

    pdf_text = st.session_state.get("pdf_text", "")

    if not pdf_text:
        st.warning("Upload a PDF first")
    else:

        prompt = f"""
You are a professional assistant.

Summarize this PDF in clear bullet points.

Rules:
- No thinking steps
- No cut answers
- Max 250 words
- Be structured

PDF:
{pdf_text}
"""

        response = get_response([
            {"role": "user", "content": prompt}
        ])

        st.subheader("📌 Summary")
        st.write(response)


# ------------------------
# Ask Questions
# ------------------------
st.markdown("---")
st.subheader("💬 Ask Questions")

question = st.text_input("Ask from PDF")

if question:

    pdf_text = st.session_state.get("pdf_text", "")

    if not pdf_text:
        st.warning("Upload a PDF first")
    else:

        prompt = f"""
Answer ONLY from PDF.

PDF:
{pdf_text}

Question:
{question}
"""

        response = get_response([
            {"role": "user", "content": prompt}
        ])

        st.write(response)