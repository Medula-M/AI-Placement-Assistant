import streamlit as st

from backend.ollama_client import get_response
from backend.pdf_utils import extract_text_from_pdf
from backend.resume_analyzer import create_resume_prompt

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 AI Chatbot + PDF Reader + Resume Analyzer")

# ==========================
# SESSION STATE INIT
# ==========================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""

# ==========================
# PDF UPLOAD SECTION
# ==========================

uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file:
    try:
        st.session_state.pdf_text = extract_text_from_pdf(uploaded_file)
        st.success("PDF uploaded successfully!")
    except Exception as e:
        st.error(f"PDF Error: {str(e)}")

# ==========================
# RESUME ANALYSIS
# ==========================

if st.button("📄 Analyze Resume"):

    if not st.session_state.pdf_text:
        st.warning("Please upload a PDF first!")
    else:

        prompt = create_resume_prompt(st.session_state.pdf_text[:3000])

        with st.spinner("Analyzing Resume..."):
            try:
                answer = get_response([
                    {"role": "user", "content": prompt}
                ])
            except Exception as e:
                answer = f"❌ Error: {str(e)}"

        st.subheader("Resume Analysis Report")
        st.write(answer)

# ==========================
# CLEAR CHAT
# ==========================

if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# ==========================
# CHAT HISTORY
# ==========================

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ==========================
# USER INPUT
# ==========================

prompt = st.chat_input("Ask anything...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    try:

        with st.spinner("Thinking..."):

            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are a helpful AI assistant. "
                        "Answer clearly, correctly, and concisely."
                    )
                }
            ]

            # Add PDF context safely (LIMITED)
            if st.session_state.pdf_text:
                messages.append({
                    "role": "system",
                    "content": f"PDF Content:\n{st.session_state.pdf_text[:3000]}"
                })

            # Add chat memory (last 4 messages only)
            messages.extend(st.session_state.messages[-2:])

            answer = get_response(messages)

    except Exception as e:
        answer = f"❌ Error: {str(e)}"

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.markdown(answer)