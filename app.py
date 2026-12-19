
import streamlit as st
from groq import Groq
from gtts import gTTS
from pypdf import PdfReader
from PIL import Image
import io
import base64

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Digital Dost | AI Digital Companion",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PROFESSIONAL DESIGN SYSTEM
# ==========================================

CUSTOM_CSS = """
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #080D19;
    color: #F1F5F9;
}

[data-testid="stHeader"] {
    background: rgba(8,13,25,0.96);
}

[data-testid="stMainBlockContainer"] {
    max-width: 1250px;
    padding: 2rem 2rem 5rem 2rem;
}

h1, h2, h3, h4 {
    color: #F8FAFC !important;
    font-weight: 700 !important;
}

p, label, .stMarkdown {
    color: #CBD5E1;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #0D1424;
    border-right: 1px solid #1E293B;
}

.dd-brand {
    background: linear-gradient(135deg,#102A43,#172554);
    border: 1px solid #24527A;
    border-radius: 18px;
    padding: 20px;
    margin-bottom: 25px;
}

.dd-brand h2 {
    margin: 0;
    color: #FFFFFF !important;
    font-size: 23px;
}

.dd-brand p {
    color: #93C5FD;
    font-size: 12px;
    margin-top: 5px;
}

.dd-label {
    color: #64748B;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin: 20px 0 10px;
}

[data-testid="stSidebar"] .stButton button {
    background: #131E31 !important;
    color: #CBD5E1 !important;
    border: 1px solid #24334A !important;
    border-radius: 10px !important;
    min-height: 43px;
    font-weight: 600;
    text-align: left;
    box-shadow: none !important;
}

[data-testid="stSidebar"] .stButton button:hover {
    background: #1D3557 !important;
    border-color: #38BDF8 !important;
    color: white !important;
}

/* Hero */

.dd-hero {
    background:
        radial-gradient(circle at 85% 20%,rgba(124,58,237,.22),transparent 40%),
        linear-gradient(125deg,#10243D,#14213D 55%,#20183D);
    border: 1px solid #263D5C;
    border-radius: 24px;
    padding: 42px 38px;
    margin-bottom: 30px;
}

.dd-pill {
    display: inline-block;
    background: rgba(56,189,248,.12);
    color: #7DD3FC;
    border: 1px solid rgba(56,189,248,.3);
    border-radius: 30px;
    padding: 7px 15px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
}

.dd-hero h1 {
    font-size: clamp(35px,5vw,55px);
    margin: 18px 0 10px;
    background: linear-gradient(90deg,#FFFFFF,#7DD3FC,#C4B5FD);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.dd-hero p {
    max-width: 680px;
    font-size: 15px;
    line-height: 1.8;
    color: #B8C7DA;
}

/* Section headings */

.dd-section {
    font-size: 22px;
    font-weight: 700;
    margin: 28px 0 18px;
    color: #F8FAFC;
    border-left: 4px solid #38BDF8;
    padding-left: 13px;
}

/* Feature cards */

.dd-card {
    background: linear-gradient(145deg,#142238,#101827);
    border: 1px solid #27374F;
    border-radius: 17px;
    padding: 23px;
    min-height: 175px;
    margin-bottom: 14px;
    transition: .25s ease;
}

.dd-card:hover {
    border-color: #38BDF8;
    transform: translateY(-3px);
}

.dd-card-icon {
    font-size: 30px;
    margin-bottom: 12px;
}

.dd-card h3 {
    font-size: 17px;
    margin-bottom: 8px;
}

.dd-card p {
    color: #94A3B8;
    font-size: 13px;
    line-height: 1.7;
}

/* Buttons */

.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(100deg,#0284C7,#635BDB) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    min-height: 44px;
    font-weight: 700 !important;
    transition: .2s ease;
}

.stButton button:hover {
    filter: brightness(1.15);
    transform: translateY(-2px);
}

/* Input fields */

.stTextInput input,
.stTextArea textarea {
    background: #111D30 !important;
    color: white !important;
    border: 1px solid #334155 !important;
    border-radius: 10px !important;
}

[data-testid="stFileUploader"] {
    background: #111D30;
    border: 1px dashed #3B82F6;
    border-radius: 14px;
    padding: 15px;
}

[data-testid="stChatMessage"] {
    background: #111D30;
    border: 1px solid #26374E;
    border-radius: 14px;
    padding: 15px;
}

[data-testid="stChatInput"] {
    background: #111D30;
}

[data-testid="stAudio"] {
    background: #111D30;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 8px;
}

/* Results */

.dd-result {
    background: #111D30;
    border: 1px solid #334155;
    border-left: 4px solid #38BDF8;
    border-radius: 13px;
    padding: 22px;
    line-height: 1.8;
    margin: 15px 0;
}

/* Footer */

.dd-footer {
    text-align: center;
    border-top: 1px solid #263449;
    padding: 25px;
    margin-top: 45px;
    color: #64748B;
    font-size: 12px;
}

/* Responsive */

@media(max-width:768px) {
    [data-testid="stMainBlockContainer"] {
        padding: 1rem;
    }

    .dd-hero {
        padding: 25px 20px;
    }

    .dd-card {
        min-height: auto;
    }
}

</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ==========================================
# SESSION STATE
# ==========================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "language" not in st.session_state:
    st.session_state.language = "English"

if "nav_page" not in st.session_state:
    st.session_state.nav_page = "Home Dashboard"

# ==========================================
# GROQ AI BACKEND
# ==========================================

def get_groq_client():

    api_key = st.secrets.get("GROQ_API_KEY", None)

    if not api_key:
        return None

    return Groq(api_key=api_key)


def language_instruction(lang):

    instructions = {
        "English": "Respond in simple beginner-friendly English.",
        "Urdu": "Respond in simple Urdu script.",
        "Roman Urdu": "Respond in friendly Roman Urdu."
    }

    return instructions.get(lang, instructions["English"])


def ask_groq(prompt, lang, system_role="", messages_history=None):

    client = get_groq_client()

    if client is None:
        return "Please configure GROQ_API_KEY in Streamlit Secrets."

    messages = [
        {
            "role": "system",
            "content": (
                "You are Digital Dost, an expert digital literacy assistant. "
                "Help beginners understand technology, online services, "
                "smartphones, digital security and internet usage. "
                + language_instruction(lang)
                + " " + system_role
            )
        }
    ]

    if messages_history:
        messages.extend(messages_history[-6:])

    messages.append({
        "role": "user",
        "content": prompt
    })

    try:

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            temperature=0.6,
            max_tokens=1200
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"AI service error: {str(e)}"


# ==========================================
# IMAGE ANALYSIS
# ==========================================

def analyze_image_with_groq(
    image_bytes,
    mime_type,
    file_name,
    user_note,
    lang
):

    client = get_groq_client()

    if client is None:
        return "Please configure GROQ_API_KEY."

    try:

        encoded = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        response = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": (
                                "Explain this document in simple language. "
                                "Identify important fields, instructions, "
                                "requirements and warnings. "
                                f"User question: {user_note}. "
                                + language_instruction(lang)
                            )
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": (
                                    f"data:{mime_type};base64,{encoded}"
                                )
                            }
                        }
                    ]
                }
            ],
            temperature=0.3,
            max_tokens=1200
        )

        return response.choices[0].message.content

    except Exception:

        return (
            "Image analysis is currently unavailable. "
            "Please try another image."
        )


# ==========================================
# TEXT TO SPEECH
# ==========================================

def text_to_speech_bytes(text, lang):

    try:

        language = "ur" if lang == "Urdu" else "en"

        audio = io.BytesIO()

        tts = gTTS(
            text=text[:1200],
            lang=language
        )

        tts.write_to_fp(audio)

        audio.seek(0)

        return audio.read()

    except Exception:
        return None


# ==========================================
# VOICE TRANSCRIPTION
# ==========================================

def transcribe_audio_groq(audio_bytes, lang):

    client = get_groq_client()

    if client is None:
        return ""

    try:

        audio_file = io.BytesIO(audio_bytes)
        audio_file.name = "voice_question.wav"

        result = client.audio.transcriptions.create(
            file=audio_file,
            model="whisper-large-v3-turbo",
            language="ur" if lang != "English" else "en"
        )

        return result.text

    except Exception:
        return ""


# ==========================================
# PDF EXTRACTION
# ==========================================

def extract_pdf_text(uploaded_file):

    reader = PdfReader(uploaded_file)

    pages = []

    for index, page in enumerate(reader.pages):

        content = page.extract_text() or ""

        if content.strip():

            pages.append(
                f"Page {index + 1}\n{content}"
            )

    return "\n\n".join(pages)


# ==========================================
# NAVIGATION
# ==========================================

nav_items = [
    ("Home Dashboard", "🏠  Home Dashboard"),
    ("AI Digital Assistant", "🤖  AI Assistant"),
    ("AI Form Explainer", "📄  Form Explainer"),
    ("Voice Assistance", "🎙️  Voice Assistance"),
    ("Digital Safety Center", "🛡️  Safety Center"),
    ("About", "ℹ️  About Digital Dost")
]

with st.sidebar:

    st.markdown("""
    <div class="dd-brand">
        <h2>✨ Digital Dost</h2>
        <p>YOUR SMART DIGITAL COMPANION</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="dd-label">LANGUAGE PREFERENCE</div>',
        unsafe_allow_html=True
    )

    st.session_state.language = st.selectbox(
        "Select Language",
        ["English", "Urdu", "Roman Urdu"],
        index=[
            "English", "Urdu", "Roman Urdu"
        ].index(st.session_state.language),
        label_visibility="collapsed"
    )

    st.markdown(
        '<div class="dd-label">MAIN WORKSPACE</div>',
        unsafe_allow_html=True
    )

    for key, label in nav_items:

        if st.button(
            label,
            key=f"navigation_{key}",
            use_container_width=True
        ):

            st.session_state.nav_page = key
            st.rerun()

    st.markdown("---")

    st.caption("Developed by Team Innovators")
    st.caption("AI-Powered Digital Literacy Platform")

# ==========================================
# PAGE VARIABLES
# ==========================================

lang = st.session_state.language
page = st.session_state.nav_page


def section_header(title):

    st.markdown(
        f'<div class="dd-section">{title}</div>',
        unsafe_allow_html=True
    )
    
# ===========================================================

# ---------------- HOME DASHBOARD ----------------
if page == "Home Dashboard":

    st.markdown("""
    <div class="dd-hero">
        <div style="font-size:14px; letter-spacing:3px; opacity:0.8;">
            WELCOME TO DIGITAL DOST
        </div>
        <h1 style="font-size:42px; margin:12px 0;">
            Your Smart Digital Companion
        </h1>
        <p style="font-size:17px; opacity:0.85;">
            Learn, understand and stay safe in the digital world
            with the power of Artificial Intelligence.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Explore Your Digital Tools")
    st.write("Choose a service to get started.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="dd-card">
            <h3>🤖 AI Digital Assistant</h3>
            <p>Ask questions and get helpful AI-powered answers.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open AI Assistant", key="home_chat", use_container_width=True):
            st.session_state.nav_page = "AI Digital Assistant"
            st.rerun()

        st.markdown("""
        <div class="dd-card">
            <h3>📄 Form & Document Explainer</h3>
            <p>Understand documents, forms and images in simple language.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Document Explainer", key="home_docs", use_container_width=True):
            st.session_state.nav_page = "AI Form & Document Explainer"
            st.rerun()

        st.markdown("""
        <div class="dd-card">
            <h3>🛡️ Digital Safety Center</h3>
            <p>Check suspicious messages and improve your online safety knowledge.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Explore Digital Safety", key="home_safety", use_container_width=True):
            st.session_state.nav_page = "Digital Safety Center"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="dd-card">
            <h3>🎙️ Voice Assistance</h3>
            <p>Speak naturally and receive AI-powered assistance.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Voice Assistant", key="home_voice", use_container_width=True):
            st.session_state.nav_page = "Voice Assistance"
            st.rerun()

        st.markdown("""
        <div class="dd-card">
            <h3>🌐 Multilingual Support</h3>
            <p>Get assistance in English, Urdu and Roman Urdu.</p>
        </div>
        """, unsafe_allow_html=True)
        st.info("Select your preferred language from the sidebar.")

        st.markdown("""
        <div class="dd-card">
            <h3>✨ Simple. Smart. Accessible.</h3>
            <p>Digital Dost makes technology easier for everyone.</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- AI DIGITAL ASSISTANT ----------------
elif page == "AI Digital Assistant":

    section_header("🤖 AI Digital Assistant")
    st.write("Ask anything. Digital Dost is here to help you.")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    quick_prompts = [
        "How can I stay safe online?",
        "Explain artificial intelligence simply.",
        "How do I create a strong password?",
        "What is phishing?"
    ]

    st.markdown("### Quick Questions")
    quick_cols = st.columns(2)

    for i, question in enumerate(quick_prompts):
        with quick_cols[i % 2]:
            if st.button(question, key=f"quick_{i}", use_container_width=True):
                st.session_state.pending_question = question

    if st.session_state.chat_history:
        st.markdown("### Conversation")

        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    user_prompt = st.chat_input("Type your question here...")

    if "pending_question" in st.session_state:
        user_prompt = st.session_state.pop("pending_question")

    if user_prompt:
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_prompt
        })

        with st.chat_message("user"):
            st.markdown(user_prompt)

        with st.chat_message("assistant"):
            with st.spinner("Digital Dost is thinking..."):
                try:
                    answer = ask_groq(user_prompt)
                    if not answer:
                        answer = "Sorry, I could not generate a response. Please try again."

                    st.markdown(answer)

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Unable to get a response: {e}")

    if st.session_state.chat_history:
        last_assistant = next(
            (
                item["content"]
                for item in reversed(st.session_state.chat_history)
                if item["role"] == "assistant"
            ),
            None
        )

        if last_assistant:
            if st.button("🔊 Listen to Latest Answer", key="chat_tts"):
                with st.spinner("Preparing audio..."):
                    try:
                        audio_bytes = text_to_speech_bytes(last_assistant, lang)
                        if audio_bytes:
                            st.audio(audio_bytes, format="audio/mp3")
                        else:
                            st.warning("Audio could not be generated.")
                    except Exception as e:
                        st.error(f"Audio error: {e}")

        if st.button("🗑️ Clear Conversation", key="clear_chat"):
            st.session_state.chat_history = []
            st.rerun()


# ---------------- AI FORM & DOCUMENT EXPLAINER ----------------
elif page == "AI Form & Document Explainer":

    section_header("📄 AI Form & Document Explainer")
    st.write(
        "Upload an image or PDF document and let Digital Dost "
        "explain its contents in simple language."
    )

    tab_image, tab_pdf = st.tabs(["🖼️ Image Explainer", "📑 PDF Explainer"])

    with tab_image:
        st.markdown("### Upload an Image")

        image_file = st.file_uploader(
            "Choose an image",
            type=["png", "jpg", "jpeg", "webp"],
            key="document_image"
        )

        image_question = st.text_area(
            "What would you like to understand?",
            placeholder="For example: Explain this form and tell me what information is required.",
            key="image_question"
        )

        if image_file:
            st.image(image_file, caption="Uploaded Image", use_container_width=True)

            if st.button("✨ Explain Image", key="explain_image", use_container_width=True):
                with st.spinner("Analyzing your image..."):
                    try:
                        image_file.seek(0)
                        explanation = analyze_image_with_groq(
                            image_file,
                            image_question or
                            "Explain this image and its important information in simple language."
                        )

                        if explanation:
                            st.markdown("### Explanation")
                            st.markdown(explanation)

                            if st.button("🔊 Listen to Explanation", key="image_audio"):
                                audio_bytes = text_to_speech_bytes(explanation, lang)
                                if audio_bytes:
                                    st.audio(audio_bytes, format="audio/mp3")
                        else:
                            st.warning("No explanation was generated.")

                    except Exception as e:
                        st.error(f"Image analysis failed: {e}")

    with tab_pdf:
        st.markdown("### Upload a PDF Document")

        pdf_file = st.file_uploader(
            "Choose a PDF file",
            type=["pdf"],
            key="document_pdf"
        )

        pdf_question = st.text_area(
            "What should Digital Dost explain?",
            placeholder="Summarize this document and explain its important points.",
            key="pdf_question"
        )

        if pdf_file:
            st.success(f"Uploaded: {pdf_file.name}")

            if st.button("📘 Explain PDF", key="explain_pdf", use_container_width=True):
                with st.spinner("Reading your PDF..."):
                    try:
                        pdf_file.seek(0)
                        extracted_text = extract_pdf_text(pdf_file)

                        if not extracted_text or not extracted_text.strip():
                            st.warning(
                                "No readable text was found. This may be a scanned PDF. "
                                "Try uploading its pages as images."
                            )
                        else:
                            st.markdown("### Extracted Text Preview")
                            st.text_area(
                                "Document content",
                                extracted_text[:5000],
                                height=180,
                                disabled=True
                            )

                            question = pdf_question or (
                                "Explain this document in simple language. "
                                "Summarize the main points and highlight important information."
                            )

                            # Keep the prompt within practical model limits.
                            document_prompt = (
                                f"{question}\n\n"
                                f"DOCUMENT CONTENT:\n{extracted_text[:18000]}"
                            )

                            with st.spinner("Generating explanation..."):
                                explanation = ask_groq(document_prompt)

                            st.markdown("### Document Explanation")
                            st.markdown(explanation)

                            if st.button("🔊 Listen to PDF Explanation", key="pdf_audio"):
                                audio_bytes = text_to_speech_bytes(explanation, lang)
                                if audio_bytes:
                                    st.audio(audio_bytes, format="audio/mp3")

                    except Exception as e:
                        st.error(f"PDF processing failed: {e}")


# ---------------- VOICE ASSISTANCE ----------------
elif page == "Voice Assistance":

    section_header("🎙️ Voice Assistance")
    st.write(
        "Record your voice, convert it into text and receive "
        "an AI-generated response."
    )

    st.markdown("""
    <div class="dd-card">
        <h3>How it works</h3>
        <p>1. Record your question.</p>
        <p>2. Digital Dost converts your voice into text.</p>
        <p>3. AI prepares an answer.</p>
        <p>4. Listen to the answer.</p>
    </div>
    """, unsafe_allow_html=True)

    audio_file = st.audio_input("🎤 Record your question")

    if audio_file:
        st.audio(audio_file)

        if st.button("✨ Process My Voice", key="process_voice", use_container_width=True):
            with st.spinner("Converting speech into text..."):
                try:
                    audio_file.seek(0)
                    transcript = transcribe_audio_groq(audio_file)

                    if not transcript or not transcript.strip():
                        st.warning("No speech was detected. Please record again.")
                    else:
                        st.markdown("### 📝 Your Transcription")
                        st.info(transcript)

                        with st.spinner("Preparing your answer..."):
                            voice_answer = ask_groq(transcript)

                        st.markdown("### 🤖 Digital Dost's Answer")
                        st.markdown(voice_answer)

                        st.markdown("### 🔊 Audio Response")
                        response_audio = text_to_speech_bytes(voice_answer, lang)

                        if response_audio:
                            st.audio(response_audio, format="audio/mp3")
                        else:
                            st.warning("Could not generate audio response.")

                except Exception as e:
                    st.error(f"Voice processing failed: {e}")


# ---------------- DIGITAL SAFETY CENTER ----------------
elif page == "Digital Safety Center":

    section_header("🛡️ Digital Safety Center")
    st.write(
        "Protect yourself from online scams, suspicious messages "
        "and digital threats."
    )

    safety_tab, quiz_tab = st.tabs(["🔍 Scam Checker", "🧠 Safety Quiz"])

    with safety_tab:
        st.markdown("### Check a Suspicious Message")

        suspicious_text = st.text_area(
            "Paste the message, email or suspicious link text here:",
            placeholder="Paste a suspicious message here...",
            height=150,
            key="scam_text"
        )

        if st.button("🔎 Analyze Message", key="analyze_scam", use_container_width=True):
            if not suspicious_text.strip():
                st.warning("Please enter a message to analyze.")
            else:
                scam_prompt = f"""
Analyze the following message for possible online fraud or scam indicators.

MESSAGE:
{suspicious_text}

Please provide:
1. Risk level: High, Medium, or Low.
2. Possible warning signs.
3. Why the message may be suspicious.
4. Safe actions the user should take.
5. A clear final recommendation.

Be careful not to claim certainty without evidence.
Do not open links or assume that a message is genuine.
Use simple language.
"""

                with st.spinner("Checking the message..."):
                    try:
                        scam_result = ask_groq(scam_prompt)
                        st.markdown("### Analysis Result")
                        st.markdown(scam_result)

                        st.warning(
                            "Safety reminder: Never share your password, "
                            "OTP, banking PIN or sensitive personal information."
                        )

                    except Exception as e:
                        st.error(f"Scam analysis failed: {e}")

    with quiz_tab:
        st.markdown("### Test Your Digital Safety Knowledge")
        st.write("Answer these questions to check your online safety knowledge.")

        quiz_questions = [
            {
                "question": "What should you do if someone asks for your OTP?",
                "options": [
                    "Share it immediately",
                    "Never share it",
                    "Post it online"
                ],
                "answer": "Never share it",
                "explanation": "An OTP is private. Never share it with anyone."
            },
            {
                "question": "Which password is the strongest?",
                "options": [
                    "12345678",
                    "password123",
                    "T9#mQ2!vL8@p"
                ],
                "answer": "T9#mQ2!vL8@p",
                "explanation": "A strong password should be long, unique and difficult to guess."
            },
            {
                "question": "What should you do with an unknown suspicious link?",
                "options": [
                    "Click it immediately",
                    "Forward it to everyone",
                    "Avoid clicking and verify the sender"
                ],
                "answer": "Avoid clicking and verify the sender",
                "explanation": "Suspicious links may lead to phishing or harmful websites."
            },
            {
                "question": "What is phishing?",
                "options": [
                    "A method of online fraud to steal information",
                    "A type of computer hardware",
                    "A safe way to store files"
                ],
                "answer": "A method of online fraud to steal information",
                "explanation": "Phishing attempts to trick people into revealing sensitive information."
            },
            {
                "question": "Why should you enable two-factor authentication?",
                "options": [
                    "To make your account less secure",
                    "To add another layer of account protection",
                    "To share your password"
                ],
                "answer": "To add another layer of account protection",
                "explanation": "Two-factor authentication adds an extra verification step."
            }
        ]

        with st.form("digital_safety_quiz"):
            selected_answers = {}

            for i, item in enumerate(quiz_questions):
                st.markdown(f"**Q{i + 1}. {item['question']}**")
                selected_answers[i] = st.radio(
                    "Choose one answer:",
                    item["options"],
                    key=f"safety_quiz_{i}",
                    index=None
                )

            submitted = st.form_submit_button(
                "Submit Quiz",
                use_container_width=True
            )

        if submitted:
            unanswered = [
                i for i, answer in selected_answers.items()
                if answer is None
            ]

            if unanswered:
                st.warning("Please answer all questions before submitting.")
            else:
                score = sum(
                    selected_answers[i] == quiz_questions[i]["answer"]
                    for i in range(len(quiz_questions))
                )

                st.markdown("### Your Quiz Result")
                st.metric("Your Score", f"{score} / {len(quiz_questions)}")

                if score == len(quiz_questions):
                    st.success("Excellent! You have strong digital safety knowledge.")
                elif score >= 3:
                    st.info("Good work! Keep learning to stay safer online.")
                else:
                    st.warning("Keep practicing. Learning these safety rules is important.")

                st.markdown("### Answer Review")

                for i, item in enumerate(quiz_questions):
                    correct = selected_answers[i] == item["answer"]

                    if correct:
                        st.success(f"Q{i + 1}: Correct")
                    else:
                        st.error(
                            f"Q{i + 1}: Correct answer — {item['answer']}"
                        )

                    st.caption(item["explanation"])


# ---------------- ABOUT PAGE ----------------
elif page == "About":

    section_header("💙 About Digital Dost")

    st.markdown("""
    <div class="dd-hero">
        <h1>Making the Digital World Easier for Everyone</h1>
        <p>
            Digital Dost is an AI-powered digital companion designed
            to make technology more understandable, accessible and safer.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Our Mission")

    st.write("""
    Our mission is to help people confidently use digital technology.
    Through AI assistance, document explanations, voice support and
    online safety education, Digital Dost aims to make digital services
    easier to understand for everyone.
    """)

    st.markdown("### What Digital Dost Offers")

    features = [
        ("🤖 AI Assistance", "Helpful answers to everyday questions."),
        ("📄 Document Understanding", "Simple explanations of forms and PDFs."),
        ("🎙️ Voice Support", "Speech-based interaction and audio responses."),
        ("🛡️ Digital Safety", "Scam awareness and online safety education."),
        ("🌐 Language Support", "Assistance in English, Urdu and Roman Urdu.")
    ]

    for feature_title, description in features:
        st.markdown(f"**{feature_title}**")
        st.write(description)

    st.markdown("---")
    st.markdown("### Meet Team Innovators")

    st.markdown("""
    <div class="dd-card">
        <h3>Team Innovators</h3>
        <p><strong>Group Leader:</strong> Mudassar Baig</p>
        <p><strong>Team Members:</strong></p>
        <ul>
            <li>Iqra Fatima</li>
            <li>Laiba Qazi</li>
            <li>Tayyaba</li>
            <li>Mahrukh Baig</li>
            <li>Zainab Mahmood</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center; padding:25px 0;">
        <h3>Thank you for choosing Digital Dost 💙</h3>
        <p>Your smart companion in the digital world.</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- FOOTER ----------------
st.markdown("""
<div style="
    text-align:center;
    padding:25px 10px;
    margin-top:35px;
    border-top:1px solid rgba(150,170,200,0.18);
    color:#9BAAC0;
    font-size:13px;
">
    <p><strong>Digital Dost</strong> — Your Smart Digital Companion</p>
    <p>Built with 💙 by Team Innovators</p>
</div>
""", unsafe_allow_html=True)


