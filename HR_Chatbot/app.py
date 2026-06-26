import streamlit as st
from google import genai

client = genai.Client(
    api_key="API KEY"
)

with open("hrPolicy.txt", "r", encoding="utf-8") as file:
    hrPolicy = file.read()

st.title("🤖 AI HR Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

question = st.chat_input("Ask your HR question")

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    prompt = f"""
    You are an HR assistant.

    Answer ONLY using the HR policy below.

    If the answer is not available, say:
    "Please contact HR for further assistance."

    HR Policy:
    {hrPolicy}

    Employee Question:
    {question}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    answer = response.text

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.write(answer)

