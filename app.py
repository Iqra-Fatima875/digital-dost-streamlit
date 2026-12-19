CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg-main: #0f172a;
    --bg-card: #1e293b;
    --bg-card-hover: #263449;
    --primary: #3b82f6;
    --secondary: #8b5cf6;
    --accent: #06b6d4;
    --text-main: #f8fafc;
    --text-soft: #cbd5e1;
    --border-soft: rgba(148, 163, 184, 0.25);
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Main App Background - Softer, Balanced Slate */
.stApp {
    background:
        radial-gradient(circle at 10% 0%, rgba(59, 130, 246, 0.16) 0%, transparent 40%),
        radial-gradient(circle at 90% 10%, rgba(139, 92, 246, 0.16) 0%, transparent 40%),
        linear-gradient(180deg, #131c31 0%, #0f172a 100%);
    color: var(--text-main);
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stMainBlockContainer"] {
    max-width: 1180px;
    padding: 1.5rem 2rem 3rem 2rem;
}

h1, h2, h3 {
    color: #f8fafc !important;
    font-weight: 700 !important;
}

p, label, .stMarkdown {
    color: #e2e8f0;
}

/* =========================================
   UPGRADED SIDEBAR DESIGN
========================================= */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #17223b 0%, #111827 100%) !important;
    border-right: 1px solid rgba(96, 165, 250, 0.25) !important;
    box-shadow: 4px 0 24px rgba(0, 0, 0, 0.25);
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2 {
    color: #60a5fa !important;
    font-size: 1.4rem !important;
    margin-bottom: 0 !important;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #94a3b8 !important;
}

/* Sidebar Navigation Radio Buttons styled like clean pills */
[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background: rgba(30, 41, 59, 0.85) !important;
    border: 1px solid rgba(148, 163, 184, 0.2) !important;
    border-radius: 12px !important;
    padding: 10px 14px !important;
    margin: 0 !important;
    transition: all 0.2s ease !important;
    cursor: pointer !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: rgba(59, 130, 246, 0.2) !important;
    border-color: #60a5fa !important;
    transform: translateX(3px);
}

[data-testid="stSidebar"] [role="radiogroup"] label p {
    color: #f8fafc !important;
    font-weight: 500 !important;
    font-size: 0.95rem !important;
}

/* Sidebar Selectbox */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #ffffff !important;
    color: #0f172a !important;
    border-radius: 12px !important;
    border: 2px solid #60a5fa !important;
    font-weight: 600 !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #0f172a !important;
}

/* =========================================
   HERO SECTION (CLEAN & BRIGHT ACCENTS)
========================================= */
.hero-box {
    background: linear-gradient(125deg, #1e3a8a 0%, #3730a3 55%, #5b21b6 100%);
    border: 1px solid rgba(147, 197, 253, 0.35);
    border-radius: 22px;
    padding: 28px 32px;
    margin: 8px 0 26px 0;
    box-shadow: 0 16px 40px rgba(15, 23, 42, 0.45);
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
    background: rgba(255, 255, 255, 0.16);
    border: 1px solid rgba(255, 255, 255, 0.35);
    color: #ffffff;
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
    color: #e0e7ff;
    font-size: 1rem;
    line-height: 1.65;
    margin-top: 10px;
}

.hero-avatar {
    flex-shrink: 0;
    background: rgba(255, 255, 255, 0.12);
    padding: 10px;
    border-radius: 50%;
    border: 1px solid rgba(255, 255, 255, 0.25);
}

/* =========================================
   FEATURE & TIP CARDS
========================================= */
.feature-card {
    background: linear-gradient(145deg, #243249, #1b273b);
    border: 1px solid rgba(148, 163, 184, 0.28);
    border-radius: 18px;
    padding: 22px;
    margin-bottom: 14px;
    min-height: 142px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.22);
    transition: transform 0.2s ease, border-color 0.2s ease, background 0.2s ease;
}

.feature-card:hover {
    background: linear-gradient(145deg, #2b3c57, #223047);
    border-color: #60a5fa;
    transform: translateY(-4px);
}

.card-icon {
    font-size: 28px;
    margin-bottom: 10px;
}

.card-title {
    font-size: 1.12rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 6px;
}

.card-desc {
    font-size: 0.93rem;
    color: #cbd5e1;
    line-height: 1.55;
}

.section-heading {
    font-size: 1.38rem;
    font-weight: 700;
    color: #f8fafc;
    margin: 22px 0 14px 0;
    border-left: 4px solid #38bdf8;
    padding-left: 12px;
}

/* =========================================
   FIX: CLEAR VISIBLE TYPING TEXT EVERYWHERE
========================================= */
/* AI Assistant Chat Input Box */
[data-testid="stChatInput"] {
    background-color: #ffffff !important;
    border: 2px solid #3b82f6 !important;
    border-radius: 16px !important;
    box-shadow: 0 8px 25px rgba(59, 130, 246, 0.25) !important;
}

[data-testid="stChatInput"] textarea {
    color: #0f172a !important;
    caret-color: #2563eb !important;
    font-size: 1rem !important;
    font-weight: 500 !important;
    background-color: transparent !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #64748b !important;
    opacity: 1 !important;
}

[data-testid="stChatInputSubmitButton"] {
    background-color: #2563eb !important;
    color: #ffffff !important;
    border-radius: 12px !important;
}

/* Standard Text Inputs & Textareas (Form Explainer, Scam Checker) */
.stTextInput input,
.stTextArea textarea {
    background-color: #ffffff !important;
    color: #0f172a !important;
    caret-color: #2563eb !important;
    border: 2px solid #60a5fa !important;
    border-radius: 12px !important;
    font-size: 0.98rem !important;
    font-weight: 500 !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #64748b !important;
    opacity: 1 !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #8b5cf6 !important;
    box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.25) !important;
}

/* =========================================
   BUTTONS & TABS
========================================= */
.stButton > button, .stFormSubmitButton > button {
    background: linear-gradient(100deg, #2563eb, #7c3aed) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 12px !important;
    min-height: 46px;
    font-weight: 600 !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 6px 18px rgba(37, 99, 235, 0.3) !important;
}

.stButton > button:hover, .stFormSubmitButton > button:hover {
    background: linear-gradient(100deg, #3b82f6, #8b5cf6) !important;
    transform: translateY(-2px) !important;
}

.stTabs [data-baseweb="tab-list"] {
    background: #1e293b;
    padding: 8px;
    border: 1px solid rgba(148, 163, 184, 0.25);
    border-radius: 16px;
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: #cbd5e1 !important;
    border-radius: 11px;
    padding: 10px 14px;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(100deg, #2563eb, #7c3aed) !important;
    color: #ffffff !important;
}

/* File Uploader */
[data-testid="stFileUploader"] {
    background: #1e293b;
    border: 2px dashed #60a5fa;
    border-radius: 16px;
    padding: 14px;
}

/* Chat Messages */
[data-testid="stChatMessage"] {
    background: #1e293b;
    border: 1px solid rgba(148, 163, 184, 0.25);
    border-radius: 16px;
    padding: 14px;
    margin-bottom: 12px;
}

/* Footer */
.footer-box {
    text-align: center;
    padding: 24px 10px;
    margin-top: 40px;
    border-top: 1px solid rgba(148, 163, 184, 0.25);
    color: #cbd5e1;
    font-size: 13.5px;
    line-height: 1.9;
}

.footer-box strong {
    color: #ffffff;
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
