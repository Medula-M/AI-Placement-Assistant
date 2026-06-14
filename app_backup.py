import streamlit as st
import requests

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 My AI Chatbot")

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
prompt = st.chat_input("Ask anything...")

if prompt:

    # Store user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    # Show user message
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        with st.spinner("Thinking..."):

            response = requests.post(
                "http://localhost:11434/api/chat",
                json={
                    "model": "qwen3:1.7b",
                    "messages": [
                        {
                            "role": "system",
                            "content": (
                                "You are a helpful assistant. "
                                "Give concise answers in 3-5 lines unless the user asks for details."
                            )
                        }
                    ] + st.session_state.messages[-2:],
                    "stream": False
                },
                timeout=180
            )

            response.raise_for_status()

            answer = response.json()["message"]["content"]

    except Exception as e:
        answer = f"❌ Error: {str(e)}"

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(answer)