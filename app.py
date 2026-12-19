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
# OBSIDIAN CYBER-GLASS DARK THEME CSS
# ==================================================
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
    color-scheme: dark;
}

/* Deep Obsidian Ambient Canvas */
.stApp {
    background:
        radial-gradient(ellipse 65% 45% at 12% 0%, rgba(34, 211, 238, 0.16) 0%, transparent 60%),
        radial-gradient(ellipse 60% 45% at 90% 8%, rgba(168, 85, 247, 0.18) 0%, transparent 60%),
        radial-gradient(ellipse 55% 40% at 50% 100%, rgba(16, 185, 129, 0.10) 0%, transparent 65%),
        #070b14 !important;
    color: #f1f5f9 !important;
}

[data-testid="stHeader"] {
    background: rgba(7, 11, 20, 0.55) !important;
    backdrop-filter: blur(12px);
}

[data-testid="stMainBlockContainer"] {
    max-width: 1200px;
    padding: 1.2rem 2rem 3.5rem 2rem;
}

h1, h2, h3, h4 {
    color: #f8fafc !important;
    font-weight: 800 !important;
    letter-spacing: -0.02em;
}

p, label, .stMarkdown, .stCaption {
    color: #cbd5e1 !important;
}

/* ==================================================
   SIDEBAR (GLASSY DARK RAIL)
================================================== */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0b1020 0%, #111830 55%, #090d18 100%) !important;
    border-right: 1px solid rgba(148, 163, 184, 0.18) !important;
}

.dd-side-brand {
    background: linear-gradient(135deg, rgba(34, 211, 238, 0.14), rgba(168, 85, 247, 0.18));
    border: 1px solid rgba(34, 211, 238, 0.35);
    border-radius: 18px;
    padding: 14px;
    margin-bottom: 14px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.35);
}

.dd-side-row {
    display: flex;
    align-items: center;
    gap: 11px;
}

.dd-side-logo {
    width: 44px;
    height: 44px;
    border-radius: 13px;
    background: linear-gradient(135deg, #06b6d4, #9333ea);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    box-shadow: 0 0 20px rgba(34, 211, 238, 0.35);
    flex-shrink: 0;
}

.dd-side-title {
    font-size: 1.18rem;
    font-weight: 800;
    color: #ffffff;
    line-height: 1.1;
}

.dd-side-tag {
    font-size: 0.75rem;
    color: #67e8f9;
    margin-top: 3px;
}

.dd-side-label {
    font-size: 0.72rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: #94a3b8 !important;
    margin: 14px 0 7px 2px;
}

/* Sidebar Language Select */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #131c31 !important;
    border: 1.5px solid rgba(34, 211, 238, 0.45) !important;
    border-radius: 12px !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #f8fafc !important;
    font-weight: 600 !important;
}

/* Sidebar Navigation Pills */
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] {
    display: flex;
    flex-direction: column;
    gap: 6px;
}
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] > label {
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(148, 163, 184, 0.14) !important;
    border-radius: 12px !important;
    padding: 10px 12px !important;
    margin: 0 !important;
    transition: all 0.18s ease !important;
}
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] > label:hover {
    background: rgba(34, 211, 238, 0.12) !important;
    border-color: rgba(34, 211, 238, 0.45) !important;
    transform: translateX(3px);
}
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] > label:has(input:checked) {
    background: linear-gradient(90deg, rgba(6, 182, 212, 0.28), rgba(147, 51, 234, 0.30)) !important;
    border: 1px solid rgba(34, 211, 238, 0.75) !important;
    box-shadow: 0 0 18px rgba(34, 211, 238, 0.18);
}
[data-testid="stSidebar"] [data-testid="stRadio"] label,
[data-testid="stSidebar"] [data-testid="stRadio"] label * {
    color: #f8fafc !important;
    opacity: 1 !important;
    font-weight: 600 !important;
}

.dd-side-team {
    background: rgba(15, 23, 42, 0.75);
    border: 1px solid rgba(148, 163, 184, 0.18);
    border-radius: 14px;
    padding: 12px 14px;
    margin-top: 8px;
}
.dd-side-team strong { color: #67e8f9; }
.dd-side-team p { font-size: 0.77rem; color: #cbd5e1 !important; margin: 4px 0 0 0; line-height: 1.5; }

/* ==================================================
   HERO SHOWCASE BANNER
================================================== */
.dd-hero {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 85% 20%, rgba(168, 85, 247, 0.35), transparent 50%),
        radial-gradient(circle at 15% 80%, rgba(6, 182, 212, 0.28), transparent 55%),
        linear-gradient(135deg, #0d1426 0%, #161d38 55%, #1d1536 100%);
    border: 1px solid rgba(125, 211, 252, 0.28);
    border-radius: 26px;
    padding: 30px 34px;
    margin: 4px 0 22px 0;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.08);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 24px;
    flex-wrap: wrap;
}

.dd-hero-left { flex: 1; min-width: 260px; z-index: 1; }

.dd-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: rgba(34, 211, 238, 0.14);
    border: 1px solid rgba(34, 211, 238, 0.45);
    color: #67e8f9;
    font-size: 0.74rem;
    font-weight: 800;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 5px 13px;
    border-radius: 999px;
    margin-bottom: 12px;
}

.dd-hero-title {
    font-size: clamp(2.2rem, 4.6vw, 3.25rem);
    font-weight: 800;
    line-height: 1.08;
    margin: 0;
    background: linear-gradient(90deg, #ffffff 0%, #67e8f9 55%, #d8b4fe 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.dd-hero-sub {
    color: #cbd5e1 !important;
    font-size: 1rem;
    line-height: 1.65;
    margin-top: 11px;
    max-width: 640px;
}

.dd-hero-art {
    flex-shrink: 0;
    z-index: 1;
    filter: drop-shadow(0 14px 28px rgba(34, 211, 238, 0.25));
}

/* ==================================================
   SECTION HEADERS & GLASS CARDS
================================================== */
.dd-sec-title {
    font-size: 1.32rem;
    font-weight: 800;
    color: #f8fafc;
    margin: 24px 0 14px 0;
    display: flex;
    align-items: center;
    gap: 10px;
}

.dd-sec-title::after {
    content: "";
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(34, 211, 238, 0.45), transparent);
}

.dd-card {
    background: linear-gradient(180deg, rgba(19, 28, 49, 0.92) 0%, rgba(13, 19, 36, 0.95) 100%);
    border: 1px solid rgba(148, 163, 184, 0.18);
    border-radius: 22px;
    overflow: hidden;
    margin-bottom: 12px;
    box-shadow: 0 14px 34px rgba(0, 0, 0, 0.35);
    transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease;
}
.dd-card:hover {
    transform: translateY(-5px);
    border-color: rgba(34, 211, 238, 0.65);
    box-shadow: 0 20px 44px rgba(6, 182, 212, 0.16);
}
.dd-card-banner {
    width: 100%;
    height: 108px;
    display: block;
}
.dd-card-body {
    padding: 18px 20px 20px 20px;
}
.dd-card-title {
    font-size: 1.15rem;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 6px;
}
.dd-card-desc {
    font-size: 0.91rem;
    color: #94a3b8;
    line-height: 1.55;
    min-height: 44px;
}

.dd-mini-card {
    background: rgba(17, 25, 45, 0.85);
    border: 1px solid rgba(168, 85, 247, 0.25);
    border-radius: 18px;
    padding: 18px 20px;
    height: 100%;
    transition: border-color 0.2s ease, transform 0.2s ease;
}
.dd-mini-card:hover {
    border-color: rgba(34, 211, 238, 0.55);
    transform: translateY(-3px);
}
.dd-mini-title { font-weight: 700; color: #f8fafc; font-size: 1.02rem; margin-bottom: 6px; }
.dd-mini-desc { color: #94a3b8; font-size: 0.88rem; line-height: 1.5; }

/* ==================================================
   BUTTONS, TABS, INPUTS, QUIZ & ALERTS
================================================== */
.stButton > button, .stButton > button *,
.stFormSubmitButton > button, .stFormSubmitButton > button * {
    color: #ffffff !important;
    font-weight: 700 !important;
}
.stButton > button, .stFormSubmitButton > button {
    background: linear-gradient(90deg, #06b6d4 0%, #7c3aed 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.16) !important;
    border-radius: 13px !important;
    min-height: 46px;
    box-shadow: 0 8px 24px rgba(124, 58, 237, 0.32) !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    filter: brightness(1.12);
    transform: translateY(-2px) !important;
}

.stTabs [data-baseweb="tab-list"] {
    background: #11182c;
    padding: 6px;
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 16px;
    gap: 8px;
}
.stTabs [data-baseweb="tab"] {
    color: #cbd5e1 !important;
    border-radius: 12px;
    padding: 10px 18px;
    font-weight: 700;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(90deg, #06b6d4, #7c3aed) !important;
    color: #ffffff !important;
}

/* Clean Dark Quiz Form */
[data-testid="stForm"] {
    background: rgba(15, 23, 42, 0.9);
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 20px;
    padding: 22px;
}
[data-testid="stForm"] [data-testid="stRadio"] {
    background: rgba(30, 41, 59, 0.55);
    border: 1px solid rgba(148, 163, 184, 0.18);
    border-radius: 14px;
    padding: 14px 16px;
    margin-bottom: 14px;
}
[data-testid="stForm"] [data-testid="stRadio"] > label {
    color: #f8fafc !important;
    font-weight: 700 !important;
}
[data-testid="stForm"] [data-testid="stRadio"] [role="radiogroup"] label,
[data-testid="stForm"] [data-testid="stRadio"] [role="radiogroup"] label * {
    color: #e2e8f0 !important;
}

/* Inputs & Chat */
.stTextInput input, .stTextArea textarea, [data-baseweb="select"] > div {
    background-color: #11192e !important;
    color: #f8fafc !important;
    caret-color: #22d3ee !important;
    border: 1.5px solid rgba(148, 163, 184, 0.32) !important;
    border-radius: 12px !important;
}
[data-testid="stChatInput"] {
    background-color: #11192e !important;
    border: 1.5px solid rgba(34, 211, 238, 0.55) !important;
    border-radius: 16px !important;
}
[data-testid="stChatInput"] textarea {
    color: #f8fafc !important;
    caret-color: #22d3ee !important;
}
[data-testid="stChatInputSubmitButton"] {
    background-color: #7c3aed !important;
    color: #ffffff !important;
}

[data-testid="stFileUploader"] {
    background: rgba(15, 23, 42, 0.85);
    border: 2px dashed rgba(34, 211, 238, 0.45);
    border-radius: 16px;
    padding: 16px;
}

[data-testid="stChatMessage"] {
    background: rgba(17, 25, 45, 0.9);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 12px;
}

[data-testid="stAlert"] {
    background: rgba(30, 41, 59, 0.88) !important;
    border: 1px solid rgba(34, 211, 238, 0.35) !important;
    border-radius: 14px !important;
}
[data-testid="stAlert"] p, [data-testid="stAlert"] div,
[data-testid="stAlert"] span, [data-testid="stAlert"] strong {
    color: #f8fafc !important;
}

.dd-footer {
    text-align: center;
    padding: 26px 12px;
    margin-top: 44px;
    border-top: 1px solid rgba(148, 163, 184, 0.18);
    color: #94a3b8;
    font-size: 0.85rem;
    line-height: 1.9;
}
.dd-footer strong { color: #f8fafc; }

@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"] { padding: 1rem 0.85rem 2.5rem 0.85rem; }
    .dd-hero { padding: 22px 18px; text-align: center; justify-content: center; }
}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ==================================================
# CUSTOM SVG ARTWORKS (HERO + FEATURE BANNERS)
# ==================================================
HERO_ART_SVG = """
<svg width="136" height="122" viewBox="0 0 140 124" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="g1" x1="0" y1="0" x2="140" y2="124" gradientUnits="userSpaceOnUse">
      <stop stop-color="#22d3ee"/>
      <stop offset="1" stop-color="#a855f7"/>
    </linearGradient>
  </defs>
  <circle cx="70" cy="62" r="56" fill="url(#g1)" fill-opacity="0.14" stroke="url(#g1)" stroke-width="2"/>
  <circle cx="70" cy="62" r="42" stroke="rgba(255,255,255,0.16)" stroke-dasharray="5 5"/>
  <line x1="70" y1="14" x2="70" y2="29" stroke="#22d3ee" stroke-width="4" stroke-linecap="round"/>
  <circle cx="70" cy="11" r="6" fill="#34d399"/>
  <rect x="34" y="29" width="72" height="54" rx="20" fill="#0f172a" stroke="url(#g1)" stroke-width="3"/>
  <rect x="46" y="42" width="48" height="26" rx="11" fill="#020617"/>
  <circle cx="59" cy="55" r="5.5" fill="#22d3ee"/>
  <circle cx="81" cy="55" r="5.5" fill="#c084fc"/>
  <path d="M60 64 Q70 70 80 64" stroke="#34d399" stroke-width="2.8" stroke-linecap="round"/>
  <rect x="48" y="88" width="44" height="14" rx="7" fill="url(#g1)"/>
</svg>
"""

def card_banner_svg(c1: str, c2: str, accent: str, label: str) -> str:
    return f"""
    <svg class="dd-card-banner" viewBox="0 0 600 110" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="bg_{label.replace(' ','')}" x1="0" y1="0" x2="600" y2="110" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="{c1}"/>
          <stop offset="100%" stop-color="{c2}"/>
        </linearGradient>
      </defs>
      <rect width="600" height="110" fill="url(#bg_{label.replace(' ','')})"/>
      <circle cx="515" cy="24" r="68" fill="{accent}" fill-opacity="0.18"/>
      <circle cx="435" cy="95" r="46" fill="#ffffff" fill-opacity="0.06"/>
      <path d="M0 84 Q150 52 300 84 T600 72 L600 110 L0 110 Z" fill="#0b1120" fill-opacity="0.45"/>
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
    st.markdown(
        """
        <div class="dd-side-brand">
            <div class="dd-side-row">
                <div class="dd-side-logo">🤖</div>
                <div>
                    <div class="dd-side-title">Digital Dost</div>
                    <div class="dd-side-tag">Cyber-Glass AI Suite</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown('<div class="dd-side-label">🌐 Language</div>', unsafe_allow_html=True)
    st.session_state.language = st.selectbox(
        "Select Language / زبان منتخب کریں",
        ["English", "Urdu", "Roman Urdu"],
        index=["English", "Urdu", "Roman Urdu"].index(st.session_state.language),
        label_visibility="collapsed"
    )

    st.markdown('<div class="dd-side-label">📌 Workspace</div>', unsafe_allow_html=True)
    nav_options = [
        "Home Dashboard",
        "AI Digital Assistant",
        "AI Form Explainer",
        "Voice Assistance",
        "Digital Safety Center",
        "About"
    ]
    st.session_state.nav_page = st.radio(
        "Navigation",
        nav_options,
        index=nav_options.index(st.session_state.nav_page),
        label_visibility="collapsed"
    )

    st.divider()
    st.markdown(
        """
        <div class="dd-side-team">
            <strong>✨ Team Innovators</strong>
            <p>
                <b>Leader:</b> Mudassar Baig<br>
                Iqra Fatima • Laiba Qazi • Tayyaba • Mahrukh Baig • Zainab Mahmood
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

# ==================================================
# HERO SECTION
# ==================================================
st.markdown(
    f"""
    <div class="dd-hero">
        <div class="dd-hero-left">
            <div class="dd-pill">⚡ AI Digital Literacy Studio</div>
            <h1 class="dd-hero-title">Digital Dost</h1>
            <p class="dd-hero-sub">
                Technology Made Simple for Everyone — Learn digital skills, decode complex forms,
                ask by voice, and stay protected from online scams in <b>English, Urdu, and Roman Urdu</b>.
            </p>
        </div>
        <div class="dd-hero-art">{HERO_ART_SVG}</div>
    </div>
    """,
    unsafe_allow_html=True
)

# ==================================================
# DIRECT BACK TO HOME BUTTON (INNER PAGES)
# ==================================================
if st.session_state.nav_page != "Home Dashboard":
    col_back, _ = st.columns([1.4, 3.6])
    with col_back:
        if st.button("🏠 Back to Home", key="btn_back_home_top", use_container_width=True):
            st.session_state.nav_page = "Home Dashboard"
            st.rerun()

# ==================================================
# PAGE 1: HOME DASHBOARD
# ==================================================
if st.session_state.nav_page == "Home Dashboard":
    st.markdown('<div class="dd-sec-title">🚀 Core Features</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"""
        <div class="dd-card">
            {card_banner_svg("#0891b2", "#312e81", "#22d3ee", "Chat")}
            <div class="dd-card-body">
                <div class="dd-card-title">💬 AI Digital Assistant</div>
                <div class="dd-card-desc">Ask any tech question and get simple step-by-step guidance with voice playback and chat history.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open AI Assistant →", key="btn_home_chat", use_container_width=True):
            st.session_state.nav_page = "AI Digital Assistant"
            st.rerun()

    with c2:
        st.markdown(f"""
        <div class="dd-card">
            {card_banner_svg("#7c3aed", "#1e1b4b", "#c084fc", "Forms")}
            <div class="dd-card-body">
                <div class="dd-card-title">📄 AI Form Explainer</div>
                <div class="dd-card-desc">Upload PDF forms or images (PNG, JPG, JPEG) to understand fields, instructions, and requirements clearly.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Form Explainer →", key="btn_home_form", use_container_width=True):
            st.session_state.nav_page = "AI Form Explainer"
            st.rerun()

    c3, c4 = st.columns(2)
    with c3:
        st.markdown(f"""
        <div class="dd-card">
            {card_banner_svg("#059669", "#0f172a", "#34d399", "Voice")}
            <div class="dd-card-body">
                <div class="dd-card-title">🎙️ Voice Assistance</div>
                <div class="dd-card-desc">Record your question by voice, get instant speech-to-text, and hear the AI answer read aloud.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Voice Assistance →", key="btn_home_voice", use_container_width=True):
            st.session_state.nav_page = "Voice Assistance"
            st.rerun()

    with c4:
        st.markdown(f"""
        <div class="dd-card">
            {card_banner_svg("#db2777", "#31102f", "#f472b6", "Safety")}
            <div class="dd-card-body">
                <div class="dd-card-title">🛡️ Digital Safety Center</div>
                <div class="dd-card-desc">Check suspicious messages for scams, take an interactive cybersecurity quiz, and learn online safety tips.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Safety Center →", key="btn_home_safety", use_container_width=True):
            st.session_state.nav_page = "Digital Safety Center"
            st.rerun()

    st.markdown('<div class="dd-sec-title">📚 Quick Learning</div>', unsafe_allow_html=True)
    ql1, ql2, ql3 = st.columns(3)
    with ql1:
        st.markdown("""
        <div class="dd-mini-card">
            <div class="dd-mini-title">📱 Smartphone Basics</div>
            <div class="dd-mini-desc">Learn WhatsApp, email, settings, storage cleanup, and online banking safely.</div>
        </div>
        """, unsafe_allow_html=True)
    with ql2:
        st.markdown("""
        <div class="dd-mini-card">
            <div class="dd-mini-title">🧾 Online Forms & Portals</div>
            <div class="dd-mini-desc">Understand CNIC, passport, scholarship, and bank forms without confusion.</div>
        </div>
        """, unsafe_allow_html=True)
    with ql3:
        st.markdown("""
        <div class="dd-mini-card">
            <div class="dd-mini-title">🔒 Stay Safe Online</div>
            <div class="dd-mini-desc">Never share your OTP, PIN, or password. Verify unknown links before clicking.</div>
        </div>
        """, unsafe_allow_html=True)

# ==================================================
# PAGE 2: AI DIGITAL ASSISTANT
# ==================================================
elif st.session_state.nav_page == "AI Digital Assistant":
    st.markdown('<div class="dd-sec-title">💬 AI Digital Assistant</div>', unsafe_allow_html=True)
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
    st.markdown('<div class="dd-sec-title">📄 AI Form Explainer</div>', unsafe_allow_html=True)
    st.write("Upload any **PDF document** or **Image (PNG, JPG, JPEG)** of a form. Digital Dost will explain all fields simply.")

    uploaded_file = st.file_uploader("Upload PDF or Image Form", type=["pdf", "png", "jpg", "jpeg"])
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
    st.markdown('<div class="dd-sec-title">🎙️ Voice Assistance</div>', unsafe_allow_html=True)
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
    st.markdown('<div class="dd-sec-title">🛡️ Digital Safety Center</div>', unsafe_allow_html=True)
    tab_scam, tab_quiz, tab_tips = st.tabs(["Scam Checker", "Safety Quiz", "Safety Tips"])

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
                <div class="dd-mini-card" style="margin-bottom:12px;">
                    <div class="dd-mini-title">{icon} {title}</div>
                    <div class="dd-mini-desc">{desc}</div>
                </div>
                """, unsafe_allow_html=True)

# ==================================================
# PAGE 6: ABOUT DIGITAL DOST
# ==================================================
elif st.session_state.nav_page == "About":
    st.markdown('<div class="dd-sec-title">ℹ️ About Digital Dost</div>', unsafe_allow_html=True)
    a1, a2 = st.columns(2)
    with a1:
        st.markdown(f"""
        <div class="dd-card">
            {card_banner_svg("#0d9488", "#0f172a", "#2dd4bf", "Mission")}
            <div class="dd-card-body">
                <div class="dd-card-title">🎯 Our Mission</div>
                <div class="dd-card-desc">Bridge the digital divide by helping students, elders, and first-time smartphone users understand technology, forms, and online safety in English, Urdu, and Roman Urdu.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with a2:
        st.markdown(f"""
        <div class="dd-card">
            {card_banner_svg("#4f46e5", "#1e1b4b", "#818cf8", "Stack")}
            <div class="dd-card-body">
                <div class="dd-card-title">⚙️ Technology Stack</div>
                <div class="dd-card-desc">Built with Python, Streamlit, Groq API (LLaMA & Whisper), gTTS voice synthesis, pypdf, Pillow, and custom SVG/CSS glassmorphism.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="dd-mini-card">
        <div class="dd-mini-title">👥 Team Innovators</div>
        <div class="dd-mini-desc">
            <b>Group Leader:</b> Mudassar Baig<br>
            <b>Team Members:</b> Iqra Fatima, Laiba Qazi, Tayyaba, Mahrukh Baig, Zainab Mahmood, Mudassar Baig
        </div>
    </div>
    """, unsafe_allow_html=True)

# ==================================================
# FOOTER
# ==================================================
st.markdown(
    """
    <div class="dd-footer">
        <strong>Digital Dost</strong> — Technology Made Simple for Everyone<br>
        Built by <strong>Team Innovators</strong> | Group Leader: <strong>Mudassar Baig</strong><br>
        Team Members: Iqra Fatima • Laiba Qazi • Tayyaba • Mahrukh Baig • Zainab Mahmood • Mudassar Baig
    </div>
    """,
    unsafe_allow_html=True
)
