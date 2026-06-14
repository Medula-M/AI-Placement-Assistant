import streamlit as st
from backend.ollama_client import get_response

st.title("🧠 DSA Trainer")

topic = st.selectbox(
    "Select Topic",
    [
        "Arrays",
        "Linked List",
        "Stack",
        "Queue",
        "Trees",
        "BST",
        "Heap",
        "Graphs",
        "Greedy",
        "DP"
    ]
)

if st.button("Generate DSA Question"):

    prompt = f"""
Generate one coding interview question from {topic}.

Provide:

1. Problem Statement
2. Difficulty
3. Expected Complexity

Do NOT provide solution.
"""

    response = get_response(
        [
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    st.write(response)