import streamlit as st
from backend.ollama_client import get_response

st.title("🎤 Mock Interview")

role = st.selectbox(
    "Select Interview Type",
    [
        "Technical",
        "HR",
        "DSA"
    ]
)

if st.button("Generate Question"):

    prompt = f"""
Act as an interviewer.

Generate ONE {role} interview question.

Do not give answer.
Only ask the question.
"""

    question = get_response(
        [
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    st.session_state["question"] = question

if "question" in st.session_state:

    st.subheader("Question")

    st.write(
        st.session_state["question"]
    )

    answer = st.text_area(
        "Your Answer"
    )

    if st.button("Evaluate Answer"):

        eval_prompt = f"""
Question:

{st.session_state["question"]}

Candidate Answer:

{answer}

Evaluate:

1. Score out of 10
2. Strengths
3. Missing Points
4. Improved Answer
"""

        result = get_response(
            [
                {
                    "role": "user",
                    "content": eval_prompt
                }
            ]
        )

        st.subheader("Evaluation")

        st.write(result)