import streamlit as st
from groq import Groq
from gtts import gTTS
from pypdf import PdfReader
from PIL import Image
import io
import base64

# ==================================================
# PAGE CONFIGURATION
# ==================================================
st.set_page_config(
    page_title="Digital Dost | Technology Made Simple",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# COHESIVE MODERN CSS (TEAL-INDIGO-CORAL + SHARP BUTTONS)
# ==================================================
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --bg-app: #eef4fb;
    --surface: #ffffff;
    --ink: #0f172a;
    --muted: #475569;
    --brand-start: #0f766e;
    --brand-mid: #2563eb;
    --brand-end: #4f46e5;
    --accent: #e11d48;
}

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 8% 0%, rgba(15, 118, 110, 0.12) 0%, transparent 38%),
        radial-gradient(circle at 95% 8%, rgba(79, 70, 229, 0.12) 0%, transparent 40%),
        var(--bg-app);
    color: var(--ink);
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stMainBlockContainer"] {
    max-width: 1180px;
    padding: 1.4rem 2rem 3rem 2rem;
}

h1, h2, h3, h4 {
    color: #0f172a !important;
    font-weight: 700 !important;
}

p, label, .stMarkdown {
    color: #1e293b;
}

/* Sidebar - Deep Slate-Indigo for Rich Contrast */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f172a 0%, #172554 100%) !important;
    border-right: 1px solid rgba(148, 163, 184, 0.25) !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2 {
    color: #5eead4 !important;
    font-size: 1.4rem !important;
    margin-bottom: 0 !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] strong,
[data-testid="stSidebar"] label {
    color: #f1f5f9 !important;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #cbd5e1 !important;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] [role="radiogroup"] > label {
    background: rgba(255, 255, 255, 0.08) !important;
    border: 1px solid rgba(255, 255, 255, 0.16) !important;
    border-radius: 12px !important;
    padding: 10px 14px !important;
    margin: 0 !important;
    transition: all 0.18s ease !important;
}

[data-testid="stSidebar"] [role="radiogroup"] > label:hover {
    background: rgba(94, 234, 212, 0.18) !important;
    border-color: #5eead4 !important;
    transform: translateX(3px);
}

[data-testid="stSidebar"] [role="radiogroup"] > label:has(input:checked) {
    background: linear-gradient(95deg, #0d9488, #2563eb) !important;
    border-color: #99f6e4 !important;
    box-shadow: 0 6px 18px rgba(13, 148, 136, 0.35);
}

[data-testid="stSidebar"] [role="radiogroup"] > label p {
    color: #ffffff !important;
    font-weight: 600 !important;
    font-size: 0.94rem !important;
}

/* Hero Banner */
.hero-box {
    background: linear-gradient(125deg, #0f766e 0%, #1d4ed8 55%, #4338ca 100%);
    border-radius: 22px;
    padding: 28px 34px;
    margin: 6px 0 20px 0;
    box-shadow: 0 14px 34px rgba(15, 23, 42, 0.18);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    flex-wrap: wrap;
}

.hero-text {
    flex: 1;
    min-width: 240px;
}

.hero-badge {
    display: inline-block;
    background: rgba(255, 255, 255, 0.18);
    border: 1px solid rgba(255, 255, 255, 0.35);
    color: #ffffff !important;
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.8px;
    padding: 5px 14px;
    border-radius: 999px;
    margin-bottom: 12px;
    text-transform: uppercase;
}

.hero-title {
    color: #ffffff !important;
    font-size: clamp(2rem, 4.5vw, 3rem);
    font-weight: 800;
    margin: 0;
    line-height: 1.15;
}

.hero-subtitle {
    color: #f0fdfa !important;
    font-size: 1rem;
    line-height: 1.65;
    margin-top: 10px;
}

.hero-avatar {
    flex-shrink: 0;
    background: rgba(255, 255, 255, 0.16);
    padding: 10px;
    border-radius: 50%;
    border: 1px solid rgba(255, 255, 255, 0.35);
}

/* Feature Cards */
.feature-card {
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-top: 4px solid #0d9488;
    border-radius: 18px;
    padding: 22px;
    margin-bottom: 12px;
    min-height: 142px;
    box-shadow: 0 6px 20px rgba(15, 23, 42, 0.06);
    transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
}

.feature-card:hover {
    border-color: #2563eb;
    border-top-color: #2563eb;
    transform: translateY(-4px);
    box-shadow: 0 12px 28px rgba(37, 99, 235, 0.14);
}

.card-icon {
    font-size: 30px;
    margin-bottom: 10px;
}

.card-title {
    font-size: 1.12rem;
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 6px;
}

.card-desc {
    font-size: 0.93rem;
    color: #475569;
    line-height: 1.55;
}

.section-heading {
    font-size: 1.38rem;
    font-weight: 800;
    color: #0f172a;
    margin: 20px 0 14px 0;
    border-left: 4px solid #0d9488;
    padding-left: 12px;
}

/* Buttons - High Contrast Solid Fill + Crisp White Text */
.stButton > button,
.stButton > button *,
.stFormSubmitButton > button,
.stFormSubmitButton > button * {
    color: #ffffff !important;
    font-weight: 700 !important;
}

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(100deg, #0f766e, #2563eb) !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    border-radius: 12px !important;
    min-height: 46px;
    transition: all 0.2s ease !important;
    box-shadow: 0 6px 16px rgba(15, 118, 110, 0.25) !important;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: linear-gradient(100deg, #115e59, #1d4ed8) !important;
    transform: translateY(-2px) !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #ffffff;
    padding: 6px;
    border: 1px solid #cbd5e1;
    border-radius: 14px;
    gap: 6px;
}

.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: #334155 !important;
    border-radius: 10px;
    padding: 10px 16px;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(100deg, #0f766e, #2563eb) !important;
    color: #ffffff !important;
}

/* Inputs, Textareas & Selectboxes */
.stTextInput input,
.stTextArea textarea,
[data-baseweb="select"] > div {
    background-color: #ffffff !important;
    color: #0f172a !important;
    caret-color: #0f766e !important;
    border: 1.5px solid #94a3b8 !important;
    border-radius: 12px !important;
    font-size: 0.98rem !important;
}

[data-baseweb="select"] * {
    color: #0f172a !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #0f766e !important;
    box-shadow: 0 0 0 3px rgba(15, 118, 110, 0.16) !important;
}

[data-testid="stChatInput"] {
    background-color: #ffffff !important;
    border: 2px solid #0f766e !important;
    border-radius: 16px !important;
}

[data-testid="stChatInput"] textarea {
    color: #0f172a !important;
    caret-color: #0f766e !important;
    font-size: 1rem !important;
}

[data-testid="stChatInputSubmitButton"] {
    background-color: #0f766e !important;
    color: #ffffff !important;
    border-radius: 12px !important;
}

/* File Uploader & Chat Messages & Quiz Form */
[data-testid="stFileUploader"] {
    background: #ffffff;
    border: 2px dashed #0d9488;
    border-radius: 16px;
    padding: 16px;
}

[data-testid="stChatMessage"],
[data-testid="stForm"] {
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 12px;
}

/* Alerts - Sharp Dark Text */
[data-testid="stAlert"] {
    border-radius: 14px !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stAlert"] span,
[data-testid="stAlert"] strong {
    color: #0f172a !important;
    font-weight: 500 !important;
}

[data-testid="stAlert"] strong {
    font-weight: 700 !important;
}

/* Footer */
.footer-box {
    text-align: center;
    padding: 24px 10px;
    margin-top: 40px;
    border-top: 1px solid #cbd5e1;
    color: #475569;
    font-size: 13.5px;
    line-height: 1.9;
}

.footer-box strong {
    color: #0f172a;
}

@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"] {
        padding: 1rem 0.85rem 2rem 0.85rem;
    }
    .hero-box {
        padding: 22px 18px;
        text-align: center;
        justify-content: center;
    }
}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ==================================================
# AI ROBOT SVG AVATAR
# ==================================================
ROBOT_SVG = """
<svg width="108" height="108" viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="ddGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#5eead4"/>
      <stop offset="100%" stop-color="#60a5fa"/>
    </linearGradient>
  </defs>
  <circle cx="60" cy="60" r="54" stroke="#ffffff" stroke-width="3" fill="rgba(255,255,255,0.14)"/>
  <line x1="60" y1="18" x2="60" y2="30" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>
  <circle cx="60" cy="15" r="5" fill="#fb7185"/>
  <rect x="28" y="30" width="64" height="50" rx="18" fill="#ffffff" stroke="url(#ddGrad)" stroke-width="3"/>
  <rect x="38" y="42" width="44" height="24" rx="10" fill="#0f172a"/>
  <circle cx="50" cy="54" r="5" fill="#5eead4"/>
  <circle cx="70" cy="54" r="5" fill="#5eead4"/>
  <path d="M52 61 Q60 66 68 61" stroke="#5eead4" stroke-width="2.5" stroke-linecap="round" fill="none"/>
  <rect x="19" y="46" width="9" height="18" rx="4" fill="#5eead4"/>
  <rect x="92" y="46" width="9" height="18" rx="4" fill="#60a5fa"/>
  <rect x="44" y="84" width="32" height="12" rx="6" fill="#ffffff"/>
</svg>
"""

# ==================================================
# SESSION STATE
# ==================================================
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "language" not in st.session_state:
    st.session_state.language = "English"
if "nav_page" not in st.session_state:
    st.session_state.nav_page = "Home Dashboard"

# ==================================================
# BACKEND HELPERS (GROQ, TTS, PDF, IMAGE)
# ==================================================
def get_groq_client():
    api_key = st.secrets.get("GROQ_API_KEY", None)
    if not api_key:
        return None
    return Groq(api_key=api_key)

def language_instruction(lang: str) -> str:
    if lang == "Urdu":
        return "Respond strictly in simple, clear Urdu (اردو script) that beginners can easily understand."
    elif lang == "Roman Urdu":
        return "Respond strictly in simple, friendly Roman Urdu (Urdu written in English letters) that beginners can easily understand."
    return "Respond in simple, clear, beginner-friendly English."

def ask_groq(prompt: str, lang: str, system_role: str = "", messages_history=None) -> str:
    client = get_groq_client()
    if client is None:
        return "⚠️ GROQ_API_KEY is missing in Streamlit Secrets. Add it in App Settings → Secrets."
    sys_msg = (
        f"You are Digital Dost, a friendly AI digital literacy assistant. "
        f"{language_instruction(lang)} {system_role}"
    )
    messages = [{"role": "system", "content": sys_msg}]
    if messages_history:
        for m in messages_history[-6:]:
            messages.append({"role": m["role"], "content": m["content"]})
    messages.append({"role": "user", "content": prompt})
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.6,
            max_tokens=1024
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"⚠️ AI Error: {str(e)}"

def analyze_image_with_groq(image_bytes: bytes, mime_type: str, user_note: str, lang: str) -> str:
    client = get_groq_client()
    if client is None:
        return "⚠️ GROQ_API_KEY is missing in Streamlit Secrets."
    b64_img = base64.b64encode(image_bytes).decode("utf-8")
    prompt_text = (
        f"Explain this uploaded form or document image in very simple, beginner-friendly language. "
        f"List important fields to fill, instructions, deadlines, and any warnings. "
        f"User note: {user_note or 'Explain everything clearly.'}. {language_instruction(lang)}"
    )
    try:
        response = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt_text},
                        {"type": "image_url", "image_url": {"url": f"data:{mime_type};base64,{b64_img}"}}
                    ]
                }
            ],
            temperature=0.4,
            max_tokens=1024
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"⚠️ Image analysis error: {str(e)}"

def text_to_speech_bytes(text: str, lang: str):
    try:
        tts_lang = "ur" if lang == "Urdu" else "en"
        clean_text = text.replace("*", "").replace("#", "")[:1200]
        fp = io.BytesIO()
        tts = gTTS(text=clean_text, lang=tts_lang, slow=False)
        tts.write_to_fp(fp)
        fp.seek(0)
        return fp.read()
    except Exception:
        return None

def transcribe_audio_groq(audio_bytes: bytes, lang: str) -> str:
    client = get_groq_client()
    if client is None:
        return ""
    try:
        whisper_lang = "ur" if lang in ["Urdu", "Roman Urdu"] else "en"
        audio_file = io.BytesIO(audio_bytes)
        audio_file.name = "voice_question.wav"
        transcription = client.audio.transcriptions.create(
            file=audio_file,
            model="whisper-large-v3-turbo",
            language=whisper_lang
        )
        return transcription.text
    except Exception as e:
        return f"ERROR: {str(e)}"

def extract_pdf_text(uploaded_file) -> str:
    reader = PdfReader(uploaded_file)
    full_text = []
    for i, page in enumerate(reader.pages):
        txt = page.extract_text() or ""
        if txt.strip():
            full_text.append(f"--- Page {i+1} ---\n{txt}")
    return "\n".join(full_text)

# ==================================================
# SIDEBAR NAVIGATION & LANGUAGE SELECTOR
# ==================================================
with st.sidebar:
    st.markdown("## 🤖 Digital Dost")
    st.caption("Technology Made Simple for Everyone")
    st.divider()

    st.session_state.language = st.selectbox(
        "🌐 Select Language / زبان منتخب کریں",
        ["English", "Urdu", "Roman Urdu"],
        index=["English", "Urdu", "Roman Urdu"].index(st.session_state.language)
    )

    nav_options = [
        "Home Dashboard",
        "AI Digital Assistant",
        "AI Form Explainer",
        "Voice Assistance",
        "Digital Safety Center"
    ]
    st.session_state.nav_page = st.radio(
        "📌 Navigation",
        nav_options,
        index=nav_options.index(st.session_state.nav_page)
    )

    st.divider()
    st.markdown("**Team Innovators**")
    st.caption("Leader: Mudassar Baig")
    st.caption("Members: Iqra Fatima, Laiba Qazi, Tayyaba, Mahrukh Baig, Zainab Mahmood")

# ==================================================
# HERO SECTION
# ==================================================
st.markdown(
    f"""
    <div class="hero-box">
        <div class="hero-text">
            <div class="hero-badge">AI-Powered Digital Literacy Platform</div>
            <h1 class="hero-title">Digital Dost</h1>
            <p class="hero-subtitle">
                Technology Made Simple for Everyone — Learn digital skills, understand difficult forms,
                ask questions by voice, and stay safe from online scams in <b>English, Urdu, and Roman Urdu</b>.
            </p>
        </div>
        <div class="hero-avatar">{ROBOT_SVG}</div>
    </div>
    """,
    unsafe_allow_html=True
)

# ==================================================
# DIRECT BACK TO HOME BUTTON (ON ALL INNER PAGES)
# ==================================================
if st.session_state.nav_page != "Home Dashboard":
    col_back, _ = st.columns([1.4, 3])
    with col_back:
        if st.button("🏠 Back to Home", key="btn_back_home_top", use_container_width=True):
            st.session_state.nav_page = "Home Dashboard"
            st.rerun()

# ==================================================
# PAGE 1: HOME DASHBOARD
# ==================================================
if st.session_state.nav_page == "Home Dashboard":
    st.markdown('<div class="section-heading">🚀 Core Features</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon">💬</div>
            <div class="card-title">AI Digital Assistant</div>
            <div class="card-desc">Ask any tech question and get simple step-by-step guidance with voice playback and chat history.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open AI Assistant →", key="btn_home_chat", use_container_width=True):
            st.session_state.nav_page = "AI Digital Assistant"
            st.rerun()

    with c2:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon">📄</div>
            <div class="card-title">AI Form Explainer</div>
            <div class="card-desc">Upload PDF forms or images (PNG, JPG, JPEG) to understand fields, instructions, and requirements clearly.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Form Explainer →", key="btn_home_form", use_container_width=True):
            st.session_state.nav_page = "AI Form Explainer"
            st.rerun()

    c3, c4 = st.columns(2)
    with c3:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon">🎙️</div>
            <div class="card-title">Voice Assistance</div>
            <div class="card-desc">Record your question by voice, get instant speech-to-text, and hear the AI answer read aloud.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Voice Assistance →", key="btn_home_voice", use_container_width=True):
            st.session_state.nav_page = "Voice Assistance"
            st.rerun()

    with c4:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon">🛡️</div>
            <div class="card-title">Digital Safety Center</div>
            <div class="card-desc">Check suspicious messages for scams, take an interactive cybersecurity quiz, and learn online safety tips.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Safety Center →", key="btn_home_safety", use_container_width=True):
            st.session_state.nav_page = "Digital Safety Center"
            st.rerun()

    st.markdown('<div class="section-heading">📚 Quick Learning</div>', unsafe_allow_html=True)
    ql1, ql2, ql3 = st.columns(3)
    with ql1:
        st.markdown("""
        <div class="feature-card">
            <div class="card-title">📱 Smartphone Basics</div>
            <div class="card-desc">Learn WhatsApp, email, settings, storage cleanup, and online banking safely.</div>
        </div>
        """, unsafe_allow_html=True)
    with ql2:
        st.markdown("""
        <div class="feature-card">
            <div class="card-title">🧾 Online Forms & Portals</div>
            <div class="card-desc">Understand CNIC, passport, scholarship, and bank forms without confusion.</div>
        </div>
        """, unsafe_allow_html=True)
    with ql3:
        st.markdown("""
        <div class="feature-card">
            <div class="card-title">🔒 Stay Safe Online</div>
            <div class="card-desc">Never share your OTP, PIN, or password. Verify unknown links before clicking.</div>
        </div>
        """, unsafe_allow_html=True)

# ==================================================
# PAGE 2: AI DIGITAL ASSISTANT
# ==================================================
elif st.session_state.nav_page == "AI Digital Assistant":
    st.markdown('<div class="section-heading">💬 AI Digital Assistant</div>', unsafe_allow_html=True)
    st.caption(f"Current Language: **{st.session_state.language}** — Ask any technology question below.")

    _, col_ctrl = st.columns([3, 1])
    with col_ctrl:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg["role"] == "assistant" and msg.get("audio"):
                st.audio(msg["audio"], format="audio/mp3")

    user_prompt = st.chat_input("Ask a question (e.g., How to create a strong password?)...")
    if user_prompt:
        st.session_state.chat_history.append({"role": "user", "content": user_prompt})
        with st.chat_message("user"):
            st.markdown(user_prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply = ask_groq(
                    user_prompt,
                    st.session_state.language,
                    system_role="Give clear step-by-step instructions using numbered lists where helpful.",
                    messages_history=st.session_state.chat_history[:-1]
                )
                st.markdown(reply)
                audio_data = text_to_speech_bytes(reply, st.session_state.language)
                if audio_data:
                    st.audio(audio_data, format="audio/mp3")

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": reply,
            "audio": audio_data
        })

# ==================================================
# PAGE 3: AI FORM EXPLAINER
# ==================================================
elif st.session_state.nav_page == "AI Form Explainer":
    st.markdown('<div class="section-heading">📄 AI Form Explainer</div>', unsafe_allow_html=True)
    st.write("Upload any **PDF document** or **Image (PNG, JPG, JPEG)** of a form. Digital Dost will explain all fields simply.")

    uploaded_file = st.file_uploader(
        "Upload PDF or Image Form",
        type=["pdf", "png", "jpg", "jpeg"]
    )
    user_note = st.text_input(
        "Optional: What do you want explained?",
        placeholder="e.g., Explain what documents I need and which fields are mandatory."
    )

    if uploaded_file is not None:
        file_ext = uploaded_file.name.split(".")[-1].lower()
        if file_ext == "pdf":
            st.info(f"PDF uploaded: **{uploaded_file.name}**")
            if st.button("🔍 Explain PDF Document", use_container_width=True):
                with st.spinner("Reading and analyzing PDF..."):
                    pdf_text = extract_pdf_text(uploaded_file)
                    if not pdf_text.strip():
                        st.warning("Could not extract readable text from this PDF. Try uploading a clear image/screenshot instead.")
                    else:
                        prompt = (
                            f"Explain this form/document clearly for a beginner. "
                            f"Identify important fields, required documents, instructions, and deadlines.\n"
                            f"User question: {user_note or 'Explain everything step by step.'}\n\n"
                            f"Document Content:\n{pdf_text[:7000]}"
                        )
                        explanation = ask_groq(prompt, st.session_state.language)
                        st.markdown("### 📝 Simple Explanation")
                        st.markdown(explanation)
                        audio_data = text_to_speech_bytes(explanation, st.session_state.language)
                        if audio_data:
                            st.audio(audio_data, format="audio/mp3")
        else:
            image = Image.open(uploaded_file)
            st.image(image, caption=f"Uploaded Image: {uploaded_file.name}", use_container_width=True)
            if st.button("🔍 Explain Image Form", use_container_width=True):
                with st.spinner("Analyzing uploaded image..."):
                    img_bytes = uploaded_file.getvalue()
                    mime_type = uploaded_file.type or "image/jpeg"
                    explanation = analyze_image_with_groq(img_bytes, mime_type, user_note, st.session_state.language)
                    st.markdown("### 📝 Simple Explanation")
                    st.markdown(explanation)
                    audio_data = text_to_speech_bytes(explanation, st.session_state.language)
                    if audio_data:
                        st.audio(audio_data, format="audio/mp3")

# ==================================================
# PAGE 4: VOICE ASSISTANCE
# ==================================================
elif st.session_state.nav_page == "Voice Assistance":
    st.markdown('<div class="section-heading">🎙️ Voice Assistance</div>', unsafe_allow_html=True)
    st.write(f"Record your question below. Selected response language: **{st.session_state.language}**")

    audio_input = st.audio_input("Tap the microphone to record your question")
    if audio_input is not None:
        st.audio(audio_input)
        if st.button("🚀 Transcribe & Ask Digital Dost", use_container_width=True):
            with st.spinner("Converting speech to text..."):
                transcript = transcribe_audio_groq(audio_input.getvalue(), st.session_state.language)
            if not transcript or transcript.startswith("ERROR:"):
                st.error(f"Could not transcribe audio. {transcript}")
            else:
                st.success(f"**You asked:** {transcript}")
                with st.spinner("Generating answer and voice response..."):
                    answer = ask_groq(transcript, st.session_state.language)
                    st.markdown("### 🤖 Answer")
                    st.markdown(answer)
                    tts_bytes = text_to_speech_bytes(answer, st.session_state.language)
                    if tts_bytes:
                        st.audio(tts_bytes, format="audio/mp3")

# ==================================================
# PAGE 5: DIGITAL SAFETY CENTER
# ==================================================
elif st.session_state.nav_page == "Digital Safety Center":
    st.markdown('<div class="section-heading">🛡️ Digital Safety Center</div>', unsafe_allow_html=True)
    tab_scam, tab_quiz, tab_tips = st.tabs(["🚨 Scam Checker", "🧠 Safety Quiz", "💡 Safety Tips"])

    with tab_scam:
        st.subheader("Check Suspicious Messages, Emails, or Links")
        st.warning("🔒 Reminder: NEVER share your OTP, PIN, bank details, or passwords with anyone.")
        suspicious_text = st.text_area(
            "Paste the suspicious SMS, WhatsApp message, email, or link here:",
            height=140,
            placeholder="e.g., Congratulations! You won 500,000 PKR. Click this link and share your OTP to claim..."
        )
        if st.button("🔍 Analyze for Scams", use_container_width=True):
            if not suspicious_text.strip():
                st.error("Please paste a message or link first.")
            else:
                with st.spinner("Checking scam indicators..."):
                    scam_prompt = (
                        f"Analyze this message/email/link for online scam or phishing signs. "
                        f"1) State Risk Level (High / Medium / Low). "
                        f"2) Explain clearly why it may be suspicious. "
                        f"3) Give safety recommendations. "
                        f"4) Remind the user never to share passwords, OTPs, or PINs.\n\n"
                        f"Content to check:\n{suspicious_text}"
                    )
                    result = ask_groq(scam_prompt, st.session_state.language)
                    st.markdown(result)

    with tab_quiz:
        st.subheader("Interactive Cybersecurity Quiz")
        quiz_questions = [
            {
                "q": "1. Someone calls saying they are from your bank and asks for your 4-digit OTP code. What should you do?",
                "options": ["Share it immediately", "Hang up and call the official bank number", "Send it via SMS"],
                "answer": "Hang up and call the official bank number",
                "explanation": "Banks never ask for your OTP or PIN over the phone or WhatsApp."
            },
            {
                "q": "2. Which of these is the strongest password?",
                "options": ["12345678", "password2026", "D@gital!Dost#94"],
                "answer": "D@gital!Dost#94",
                "explanation": "Strong passwords combine uppercase, lowercase, numbers, and symbols."
            },
            {
                "q": "3. You receive a link claiming you won a free phone and must pay a small fee first. What is this?",
                "options": ["A safe giveaway", "An online scam / phishing attempt", "A government subsidy"],
                "answer": "An online scam / phishing attempt",
                "explanation": "Fake prize messages asking for fees or personal info are classic scams."
            },
            {
                "q": "4. Why should you turn on Two-Factor Authentication (2FA)?",
                "options": ["It adds an extra security layer", "It makes your phone faster", "It gives free internet"],
                "answer": "It adds an extra security layer",
                "explanation": "2FA protects your account even if someone steals your password."
            }
        ]

        user_answers = []
        with st.form("safety_quiz_form"):
            for i, item in enumerate(quiz_questions):
                choice = st.radio(item["q"], item["options"], key=f"quiz_q_{i}")
                user_answers.append(choice)
            submitted = st.form_submit_button("✅ Submit Quiz", use_container_width=True)

        if submitted:
            score = 0
            st.markdown("### 📊 Quiz Results")
            for i, item in enumerate(quiz_questions):
                if user_answers[i] == item["answer"]:
                    score += 1
                    st.success(f"Q{i+1}: Correct! — {item['explanation']}")
                else:
                    st.error(f"Q{i+1}: Incorrect. Correct answer: **{item['answer']}** — {item['explanation']}")
            st.info(f"🏆 **Your Score: {score} / {len(quiz_questions)}**")

    with tab_tips:
        st.subheader("Practical Online Safety Tips")
        tips = [
            ("🔑", "Use Strong Passwords", "Avoid names or birthdays. Use long, unique passwords with letters, numbers, and symbols."),
            ("📲", "Protect Your OTP & PIN", "Your OTP is like a house key. Never share it with anyone claiming to be from a bank or company."),
            ("🎣", "Beware of Phishing Links", "Do not click suspicious links promising free money, jobs, or urgent account verification."),
            ("👤", "Social Media Privacy", "Keep personal details, CNIC photos, and home address private on Facebook and Instagram."),
            ("🛡️", "Enable 2FA Everywhere", "Turn on Two-Step Verification on WhatsApp, Gmail, and social media accounts."),
            ("💳", "Avoid Online Fraud", "Shop only from trusted websites and check reviews before sending advance payments.")
        ]
        t_col1, t_col2 = st.columns(2)
        for idx, (icon, title, desc) in enumerate(tips):
            target = t_col1 if idx % 2 == 0 else t_col2
            with target:
                st.markdown(f"""
                <div class="feature-card">
                    <div class="card-icon">{icon}</div>
                    <div class="card-title">{title}</div>
                    <div class="card-desc">{desc}</div>
                </div>
                """, unsafe_allow_html=True)

# ==================================================
# FOOTER
# ==================================================
st.markdown(
    """
    <div class="footer-box">
        <strong>Digital Dost</strong> — Technology Made Simple for Everyone<br>
        Built by <strong>Team Innovators</strong> | Group Leader: <strong>Mudassar Baig</strong><br>
        Team Members: Iqra Fatima • Laiba Qazi • Tayyaba • Mahrukh Baig • Zainab Mahmood • Mudassar Baig
    </div>
    """,
    unsafe_allow_html=True
)
