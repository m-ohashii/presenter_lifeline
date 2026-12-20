import streamlit as st
from phrases import large_questions, small_questions
import json
from pathlib import Path

answer_file = Path("answers.json")

if answer_file.exists():
    with open(answer_file, "r", encoding="utf-8") as f:
        answers = json.load(f)
else:
    answers = {}
st.title("Presenter Lifeline")

mode = st.radio(
    "モードを選んでください",
    ["準備モード", "本番モード"]
)

if mode == "準備モード":
    st.write("想定質問への回答を準備しましょう")

    selected_question = st.selectbox(
        "想定質問を選んでください",
        large_questions
    )

       
    question_number = large_questions.index(selected_question)

    for i in range(len(small_questions[question_number])):
        key = str(question_number) + "-" + str(i)

        st.write(str(question_number + 1) + "-" + str(i + 1) + ". " + small_questions[question_number][i])

        if key not in st.session_state:
            st.session_state[key] = answers.get(key, "")

        st.text_area(
            "回答を入力してください",
            key=key
        )

    if st.button("回答を保存"):
        for i in range(len(small_questions[question_number])):
            key = str(question_number) + "-" + str(i)
            answers[key] = st.session_state[key]

        with open(answer_file, "w", encoding="utf-8") as f:
            json.dump(answers, f, ensure_ascii=False, indent=2)

        st.success("回答を保存しました！")

else:
    st.write("質問の種類を選んでください")

    for i in range(len(large_questions)):
        if st.button(large_questions[i]):
            st.session_state["selected_live"] = i

    if "selected_live" in st.session_state:
        number = st.session_state["selected_live"]

        st.subheader(large_questions[number])

        for i in range(len(small_questions[number])):
            key = str(number) + "-" + str(i)

            st.write(small_questions[number][i])
            st.info(answers.get(key, "回答はまだありません"))
