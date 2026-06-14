import streamlit as st
from backend.ollama_client import get_response

st.title("🗣️ HR Interview Trainer")

if st.button("Ask HR Question"):

    prompt = """
Generate one common HR interview question.

Only ask question.
"""

    question = get_response(
        [
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    st.session_state["hr_question"] = question

if "hr_question" in st.session_state:

    st.write(
        st.session_state["hr_question"]
    )

    answer = st.text_area(
        "Your Answer"
    )

    if st.button("Evaluate HR Answer"):

        eval_prompt = f"""
Question:

{st.session_state['hr_question']}

Answer:

{answer}

Evaluate:

1. Score /10
2. Strengths
3. Weaknesses
4. Better Answer
"""

        result = get_response(
            [
                {
                    "role": "user",
                    "content": eval_prompt
                }
            ]
        )

        st.write(result)