import streamlit as st
from groq import Groq
from gtts import gTTS
import base64
from pypdf import PdfReader
from io import BytesIO

st.set_page_config(
    page_title="Digital Dost",
    page_icon="🤝",
    layout="wide"
)

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

st.title("🤝 Digital Dost")
st.subheader("Technology Made Simple for Everyone")

st.write(
    "Your friendly digital guide. Learn everyday technology "
    "with simple step-by-step instructions."
)

language = st.selectbox(
    "Choose your language",
    ["Roman Urdu", "Urdu", "English"]
)


# ---------------- TEXT TO SPEECH FUNCTION ----------------

def speak_answer(text):
    try:
        if language == "Urdu":
            voice_language = "ur"
        else:
            voice_language = "en"

        audio_buffer = BytesIO()

        tts = gTTS(
            text=text,
            lang=voice_language
        )

        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)

        st.audio(
            audio_buffer,
            format="audio/mp3"
        )

    except Exception as e:
        st.warning(f"Audio could not be generated: {e}")


assistant_tab, form_tab, voice_tab = st.tabs([
    "💬 AI Digital Assistant",
    "📄 AI Form Explainer",
    "🎤 Voice Assistance"
])


# ---------------- AI DIGITAL ASSISTANT ----------------

with assistant_tab:
    st.header("Ask Digital Dost")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input(
        "Ask anything about digital technology..."
    )

    if prompt:
        st.session_state.messages.append(
            {"role": "user", "content": prompt}
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        try:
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

                st.write("🔊 Listen to Answer")
                speak_answer(answer)

            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )

        except Exception as e:
            st.error(f"AI Error: {e}")


# ---------------- AI FORM EXPLAINER ----------------

with form_tab:
    st.header("📄 Understand Your Forms Easily")

    st.write(
        "Upload a form image or PDF. Digital Dost will explain "
        "its purpose, important fields and required documents."
    )

    uploaded_file = st.file_uploader(
        "Upload your form",
        type=["pdf", "png", "jpg", "jpeg"]
    )

    if uploaded_file:
        if uploaded_file.size > 6 * 1024 * 1024:
            st.error(
                "File is too large. Please upload a file under 6 MB."
            )

        else:
            if uploaded_file.type == "application/pdf":
                st.info("PDF uploaded successfully.")

            else:
                st.image(
                    uploaded_file,
                    caption="Uploaded Form",
                    use_container_width=True
                )

            if st.button("Explain My Form", type="primary"):
                try:
                    with st.spinner(
                        "Digital Dost is reading your form..."
                    ):

                        instructions = f"""
                        You are Digital Dost, a helpful form explanation
                        assistant.

                        Explain this form in {language}.

                        Include:
                        1. Form name and purpose.
                        2. Important fields and what to enter.
                        3. Required documents.
                        4. Step-by-step instructions.
                        5. Important warnings.
                        6. Common mistakes to avoid.

                        If something is unclear or unreadable,
                        clearly mention it. Never invent missing details.
                        Remind users not to share sensitive information
                        such as passwords, PINs or OTPs.
                        """

                        if uploaded_file.type == "application/pdf":
                            reader = PdfReader(uploaded_file)

                            pdf_text = "\n".join(
                                page.extract_text() or ""
                                for page in reader.pages
                            )

                            if not pdf_text.strip():
                                st.warning(
                                    "This PDF has no extractable text. "
                                    "Please upload a clear image of the form."
                                )

                            else:
                                response = client.chat.completions.create(
                                    model="openai/gpt-oss-20b",
                                    messages=[
                                        {
                                            "role": "system",
                                            "content": instructions
                                        },
                                        {
                                            "role": "user",
                                            "content": (
                                                "Explain this form:\n"
                                                + pdf_text[:30000]
                                            )
                                        }
                                    ]
                                )

                                form_answer = (
                                    response.choices[0].message.content
                                )

                                st.markdown("### Form Explanation")
                                st.markdown(form_answer)

                                st.write("🔊 Listen to Explanation")
                                speak_answer(form_answer)

                        else:
                            image_data = base64.b64encode(
                                uploaded_file.getvalue()
                            ).decode("utf-8")

                            mime_type = uploaded_file.type

                            response = client.chat.completions.create(
                                model="qwen/qwen3.8-27b",
                                messages=[
                                    {
                                        "role": "user",
                                        "content": [
                                            {
                                                "type": "text",
                                                "text": instructions
                                            },
                                            {
                                                "type": "image_url",
                                                "image_url": {
                                                    "url": (
                                                        f"data:{mime_type};"
                                                        f"base64,{image_data}"
                                                    )
                                                }
                                            }
                                        ]
                                    }
                                ]
                            )

                            form_answer = (
                                response.choices[0].message.content
                            )

                            st.markdown("### Form Explanation")
                            st.markdown(form_answer)

                            st.write("🔊 Listen to Explanation")
                            speak_answer(form_answer)

                except Exception as e:
                    st.error(f"Form explanation error: {e}")


# ---------------- VOICE ASSISTANCE ----------------

with voice_tab:
    st.header("🎤 Talk to Digital Dost")

    st.write(
        "Speak your question and Digital Dost will help you "
        "understand technology."
    )

    audio_file = st.audio_input(
        "Record your question"
    )

    if audio_file:
        st.audio(audio_file)

        if st.button("Get Voice Answer", type="primary"):
            try:
                with st.spinner("Digital Dost is listening..."):

                    transcription = client.audio.transcriptions.create(
                        file=(
                            "voice_question.wav",
                            audio_file.getvalue()
                        ),
                        model="whisper-large-v3",
                        response_format="text"
                    )

                    st.write("### Your Question")
                    st.write(transcription)

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-20b",
                        messages=[
                            {
                                "role": "system",
                                "content": (
                                    "You are Digital Dost, a friendly "
                                    "digital literacy assistant. "
                                    "Explain everything step by step "
                                    f"in simple {language}."
                                )
                            },
                            {
                                "role": "user",
                                "content": transcription
                            }
                        ]
                    )

                    answer = response.choices[0].message.content

                    st.write("### Digital Dost's Answer")
                    st.markdown(answer)

                    st.write("🔊 Listen to Voice Answer")
                    speak_answer(answer)

            except Exception as e:
                st.error(f"Voice Assistance Error: {e}")


st.divider()
st.caption("🤝 Digital Dost | Technology for Everyone")
