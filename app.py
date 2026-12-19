import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="Digital Dost",
    page_icon="🤝",
    layout="wide"
)

st.title("🤝 Digital Dost")
st.subheader("Technology Made Simple for Everyone")

st.write(
    "Learn digital skills with simple guidance "
    "in English, Urdu and Roman Urdu."
)

language = st.selectbox(
    "Choose your language",
    ["Roman Urdu", "Urdu", "English"]
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask Digital Dost anything...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        client = Groq(api_key=st.secrets["GROQ_API_KEY"])

        with st.chat_message("assistant"):
            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are Digital Dost, a friendly digital "
                            "literacy assistant. Explain technology "
                            "step by step in simple language. "
                            f"Always reply in {language}."
                        )
                    },
                    *st.session_state.messages
                ]
            )

            answer = response.choices[0].message.content
            st.markdown(answer)

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

    except Exception as e:
        st.error(f"Something went wrong: {e}")
