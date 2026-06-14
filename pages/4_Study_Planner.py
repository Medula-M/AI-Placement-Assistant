import streamlit as st

st.title("📅 Placement Study Planner")

days = st.number_input(
    "Days Left For Placement",
    min_value=1,
    max_value=90,
    value=15
)

topics = [
    "Arrays",
    "Strings",
    "Linked Lists",
    "Stack",
    "Queue",
    "Binary Search",
    "Recursion",
    "Trees",
    "BST",
    "Heap",
    "Graphs",
    "Greedy",
    "Backtracking",
    "Dynamic Programming",
    "DBMS",
    "SQL",
    "Operating Systems",
    "Computer Networks",
    "Aptitude",
    "HR Preparation",
    "Mock Interview"
]

if st.button("Generate Plan"):

    st.subheader(f"🚀 {days}-Day Placement Roadmap")

    dsa_days = int(days * 0.5)
    cs_days = int(days * 0.3)
    interview_days = days - dsa_days - cs_days

    st.markdown("## 🧠 DSA Preparation")

    for i in range(dsa_days):
        topic = topics[i % 14]
        st.write(f"Day {i+1}: {topic}")

    st.markdown("## 💻 Core Subjects")

    core_topics = [
        "DBMS Basics",
        "SQL Queries",
        "Normalization",
        "Transactions",
        "Operating Systems",
        "Process Scheduling",
        "Deadlocks",
        "Computer Networks",
        "OSI Model",
        "TCP/IP"
    ]

    for i in range(cs_days):
        topic = core_topics[i % len(core_topics)]
        st.write(f"Day {dsa_days+i+1}: {topic}")

    st.markdown("## 🎤 Interview Preparation")

    interview_topics = [
        "Aptitude",
        "Resume Revision",
        "HR Questions",
        "Mock Interview",
        "Company-Specific Questions"
    ]

    for i in range(interview_days):
        topic = interview_topics[i % len(interview_topics)]
        st.write(f"Day {dsa_days+cs_days+i+1}: {topic}")

    st.success("Study Plan Generated Successfully!")