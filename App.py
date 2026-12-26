import streamlit as st

st.title("Smart Quiz App")
st.write("Welcome to the quiz!")

questions = [
    ("What is the capital of India?", ["Delhi", "Mumbai", "Chennai"], "Delhi"),
    ("Which planet is called the Red Planet?", ["Earth", "Mars", "Jupiter"], "Mars"),
    ("What is 5 + 7?", ["10", "12", "14"], "12"),
]

score = 0
answers = []

for i, (q, options, correct) in enumerate(questions):
    ans = st.radio(q, options, key=i)
    answers.append(ans)

if st.button("Submit"):
    for ans, (_, _, correct) in zip(answers, questions):
        if ans == correct:
            score += 1
    st.success(f"Your score: {score} / {len(questions)}")
