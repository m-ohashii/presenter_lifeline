import streamlit as st
from phrases import large_questions, small_questions

st.title("Presenter Lifeline")

st.caption(
    "デモ版：回答と振り返りは一時保存です。"
    "ページの再読み込みや接続終了で消える場合があります。"
    "個人情報や機密情報は入力しないでください。"
)

# 利用者ごとのセッションにデータを保存
if "answers" not in st.session_state:
    st.session_state["answers"] = {}

if "review" not in st.session_state:
    st.session_state["review"] = {}

mode = st.radio(
    "モードを選んでください",
    ["準備モード", "本番モード", "振り返りモード"]
)

# --------------------
# 準備モード
# --------------------

if mode == "準備モード":
    st.write("想定質問への回答を準備しましょう")

    selected_question = st.selectbox(
        "想定質問を選んでください",
        large_questions
    )

    question_number = large_questions.index(selected_question)

    st.write("小質問に答えて、回答を準備してください。")
    st.caption("入力後は「回答を保存」を押してください。")

    # 入力中の回答を一時的に保持する
    draft_answers = []

    for i in range(len(small_questions[question_number])):
        key = str(question_number) + "-" + str(i)

        st.write(small_questions[question_number][i])

        answer = st.text_area(
            "回答を入力してください",
            value=st.session_state["answers"].get(key, ""),
            key="input-" + key
        )

        draft_answers.append(answer)

    if st.button("回答を保存"):
        for i in range(len(small_questions[question_number])):
            key = str(question_number) + "-" + str(i)
            st.session_state["answers"][key] = draft_answers[i]

        st.success("回答を保存しました！")

# --------------------
# 本番モード
# --------------------

elif mode == "本番モード":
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

            answer = st.session_state["answers"].get(
                key, ""
            )

            if answer == "":
                st.info("回答はまだありません")
            else:
                st.info(answer)

# --------------------
# 振り返りモード
# --------------------

else:
    st.write("発表を振り返りましょう")

    review = st.session_state["review"]

    question = st.text_area(
        "実際に聞かれた質問",
        value=review.get("question", ""),
        key="review-question"
    )

    difficulty = st.text_area(
        "回答で困ったこと",
        value=review.get("difficulty", ""),
        key="review-difficulty"
    )

    improvement = st.text_area(
        "次回改善したいこと",
        value=review.get("improvement", ""),
        key="review-improvement"
    )

    if st.button("振り返りを保存"):
        st.session_state["review"] = {
            "question": question,
            "difficulty": difficulty,
            "improvement": improvement
        }

        st.success("振り返りを保存しました！")
