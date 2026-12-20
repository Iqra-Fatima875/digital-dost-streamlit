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
    page_title="Digital Dost | Smart AI Companion",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================================================
# OBSIDIAN AURORA GLASS THEME CSS
# ==================================================
CUSTOM_CSS = """

<style>
html, body, [class*="css"] {
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
    color-scheme: dark;
    overflow-x: hidden;
}

.stApp {
    background:
        radial-gradient(ellipse 65% 45% at 10% 0%, rgba(14, 165, 233, 0.18) 0%, transparent 60%),
        radial-gradient(ellipse 60% 45% at 92% 6%, rgba(139, 92, 246, 0.20) 0%, transparent 60%),
        radial-gradient(ellipse 55% 40% at 50% 100%, rgba(16, 185, 129, 0.10) 0%, transparent 65%),
        #060913 !important;
    color: #f1f5f9 !important;
}

[data-testid="stHeader"] {
    background: rgba(6, 9, 19, 0.65) !important;
    backdrop-filter: blur(14px);
}

[data-testid="stToolbar"] {
    opacity: 0.72;
}

[data-testid="stBottom"],
[data-testid="stBottom"] > div {
    background: transparent !important;
}

[data-testid="stMainBlockContainer"] {
    max-width: 1200px;
    padding: 1.2rem 2rem 5.5rem 2rem;
}

h1, h2, h3, h4, .dd-hero-title, .dd-side-title, .dd-card-title {
    font-family: 'Space Grotesk', system-ui, -apple-system, sans-serif !important;
    color: #f8fafc !important;
    font-weight: 700 !important;
    letter-spacing: -0.025em;
}

p, label, .stMarkdown, .stCaption {
    color: #cbd5e1 !important;
}

/* ==================================================
   ANIMATIONS
================================================== */
@keyframes ddFloat {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-6px); }
}

@keyframes ddPulseGlow {
    0%, 100% { box-shadow: 0 0 18px rgba(56, 189, 248, 0.35), 0 0 0 0 rgba(139, 92, 246, 0.35); }
    50% { box-shadow: 0 0 28px rgba(139, 92, 246, 0.6), 0 0 0 6px rgba(56, 189, 248, 0.0); }
}

@keyframes ddShineSweep {
    0% { transform: translateX(-120%) rotate(18deg); }
    55%, 100% { transform: translateX(260%) rotate(18deg); }
}

/* ==================================================
   SIDEBAR - PREMIUM BLUE PURPLE DESIGN
================================================== */
[data-testid="stSidebar"] {
    background: linear-gradient(
        160deg,
        #10243F 0%,
        #101D38 50%,
        #251644 100%
    ) !important;

    border-right: 2px solid #00D9FF !important;

    box-shadow:
        4px 0 25px rgba(0, 217, 255, 0.20) !important;
}

[data-testid="stSidebar"] > div:first-child {
    background: transparent !important;
}

.dd-side-brand {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 90% 15%, rgba(168, 85, 247, 0.34), transparent 55%),
        linear-gradient(135deg, rgba(14, 165, 233, 0.22), rgba(15, 23, 42, 0.94) 55%, rgba(124, 58, 237, 0.24));
    border: 1px solid rgba(56, 189, 248, 0.45);
    border-radius: 20px;
    padding: 16px;
    margin-bottom: 18px;
    box-shadow: 0 16px 36px rgba(0, 0, 0, 0.52), inset 0 1px 0 rgba(255, 255, 255, 0.14);
}

.dd-side-brand::after {
    content: "";
    position: absolute;
    top: -40%;
    left: -30%;
    width: 45%;
    height: 180%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.14), transparent);
    animation: ddShineSweep 5.5s ease-in-out infinite;
    pointer-events: none;
}

.dd-side-row { display: flex; align-items: center; gap: 13px; }

.dd-side-logo {
    width: 44px; height: 44px; border-radius: 13px;
    background: linear-gradient(135deg, #0284c7, #7c3aed);
    display: flex; align-items: center; justify-content: center;
    animation: ddPulseGlow 3.6s ease-in-out infinite;
    flex-shrink: 0;
}

.dd-side-title { font-size: 1.16rem; font-weight: 700; color: #f8fafc; line-height: 1.12; letter-spacing: -0.02em; }
.dd-side-tag { font-size: 0.71rem; font-weight: 500; letter-spacing: 0.03em; color: #94a3b8; margin-top: 3px; }

.dd-side-badge {
    margin-left: auto;
    font-size: 0.63rem; font-weight: 700; letter-spacing: 0.1em;
    text-transform: uppercase; color: #38bdf8;
    background: rgba(14, 165, 233, 0.16);
    border: 1px solid rgba(56, 189, 248, 0.38);
    padding: 3px 8px; border-radius: 999px;
}

.dd-side-label {
    display: flex; align-items: center; gap: 8px;
    font-size: 0.67rem; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.14em; color: #94a3b8 !important;
    margin: 18px 0 8px 4px;
}

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: linear-gradient(180deg, #111b33 0%, #0b1222 100%) !important;
    border: 1px solid rgba(56, 189, 248, 0.35) !important;
    border-radius: 14px !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #f8fafc !important;
    -webkit-text-fill-color: #f8fafc !important;
    font-weight: 600 !important;
    font-size: 0.92rem !important;
}

.dd-lang-pill {
    margin-top: 7px; font-size: 0.74rem; color: #7dd3fc; padding: 0 4px;
}

[data-testid="stSidebar"] .stButton > button {
    width: 100% !important;
    justify-content: flex-start !important;
    text-align: left !important;
    background: rgba(15, 23, 42, 0.55) !important;
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
    border: 1px solid rgba(148, 163, 184, 0.12) !important;
    border-radius: 12px !important;
    min-height: 44px !important;
    padding: 10px 14px !important;
    margin-bottom: 6px !important;
    box-shadow: none !important;
    font-family: 'Space Grotesk', system-ui, sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    transition: all 0.2s ease !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(30, 41, 59, 0.9) !important;
    border-color: rgba(56, 189, 248, 0.45) !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    transform: translateX(4px) !important;
}

.dd-nav-active {
    display: flex; align-items: center; gap: 10px; width: 100%;
    padding: 10px 14px; margin-bottom: 6px; border-radius: 12px;
    background: linear-gradient(95deg, rgba(14, 165, 233, 0.22), rgba(124, 58, 237, 0.24));
    border: 1px solid rgba(56, 189, 248, 0.65);
    box-shadow: 0 8px 22px rgba(14, 165, 233, 0.18), inset 3px 0 0 #38bdf8;
    color: #ffffff; font-family: 'Space Grotesk', system-ui, sans-serif;
    font-weight: 600; font-size: 0.9rem;
}

.dd-side-team {
    background: rgba(13, 21, 39, 0.72);
    border: 1px solid rgba(148, 163, 184, 0.15);
    border-radius: 14px; padding: 13px 14px; margin-top: 16px;
}
.dd-side-team strong {
    display: flex; align-items: center; gap: 7px;
    font-family: 'Space Grotesk', system-ui, sans-serif;
    color: #e2e8f0; font-size: 0.84rem;
}
.dd-side-team p { font-size: 0.76rem; color: #94a3b8 !important; margin: 6px 0 0 0; line-height: 1.55; }

/* ==================================================
   DIGITAL DOST - SIDEBAR TOGGLE FIX
================================================== */

/* Target the actual sidebar toggle */
[data-testid="stSidebarCollapsedControl"],
[data-testid="stSidebarCollapsedControl"] button {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;

    background: linear-gradient(
        135deg,
        #075985,
        #6D28D9
    ) !important;

    border: 2px solid #00E5FF !important;
    border-radius: 12px !important;

    min-width: 46px !important;
    min-height: 44px !important;

    box-shadow:
        0 0 12px rgba(0, 229, 255, 0.8),
        0 0 22px rgba(139, 92, 246, 0.5) !important;

    z-index: 999999 !important;
}

/* Actual toggle icon */
[data-testid="stSidebarCollapsedControl"] svg,
[data-testid="stSidebarCollapsedControl"] button svg {
    color: #FFFFFF !important;
    stroke: #FFFFFF !important;
    fill: none !important;
    opacity: 1 !important;
    width: 25px !important;
    height: 25px !important;
}

/* Sidebar background */
[data-testid="stSidebar"] {
    background: linear-gradient(
        160deg,
        #10243F 0%,
        #101D38 50%,
        #251644 100%
    ) !important;

    border-right: 2px solid #00D9FF !important;
}

/* Open sidebar close button */
[data-testid="stSidebarCollapseButton"] button {
    background: #17345B !important;
    border: 2px solid #00E5FF !important;
    opacity: 1 !important;
}

[data-testid="stSidebarCollapseButton"] svg {
    color: #00E5FF !important;
    stroke: #00E5FF !important;
}

/* ==================================================
   SECTION HEADINGS, HERO BANNER & CARDS
================================================== */
.dd-sec-heading {
    display: flex; align-items: center; gap: 12px;
    font-family: 'Space Grotesk', system-ui, -apple-system, sans-serif;
    font-size: 1.48rem; font-weight: 700; color: #f8fafc; margin: 22px 0 16px 0;
}
.dd-sec-heading::before {
    content: ""; width: 6px; height: 28px; border-radius: 999px;
    background: linear-gradient(180deg, #38bdf8, #a855f7);
    box-shadow: 0 0 14px rgba(56, 189, 248, 0.65);
}
.dd-sec-heading::after {
    content: ""; flex: 1; height: 1px;
    background: linear-gradient(90deg, rgba(148, 163, 184, 0.32), transparent);
}

.dd-hero {
    position: relative; overflow: hidden;
    background:
        radial-gradient(circle at 86% 18%, rgba(139, 92, 246, 0.38), transparent 50%),
        radial-gradient(circle at 14% 82%, rgba(14, 165, 233, 0.30), transparent 55%),
        linear-gradient(135deg, #0c1324 0%, #151d38 55%, #1c1436 100%);
    border: 1px solid rgba(56, 189, 248, 0.32);
    border-radius: 26px; padding: 30px 34px; margin: 4px 0 24px 0;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.5);
    display: flex; align-items: center; justify-content: space-between;
    gap: 24px; flex-wrap: wrap;
}
.dd-hero-left { flex: 1; min-width: 260px; }
.dd-pill {
    display: inline-flex; align-items: center; gap: 7px;
    background: rgba(14, 165, 233, 0.16); border: 1px solid rgba(56, 189, 248, 0.45);
    color: #38bdf8; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.1em;
    text-transform: uppercase; padding: 5px 14px; border-radius: 999px; margin-bottom: 12px;
}
.dd-hero-title {
    font-size: clamp(2.1rem, 4.5vw, 3.15rem); line-height: 1.08; margin: 0;
    background: linear-gradient(90deg, #ffffff 0%, #38bdf8 55%, #c084fc 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.dd-hero-sub { color: #cbd5e1 !important; font-size: 1rem; line-height: 1.65; margin-top: 11px; max-width: 640px; }
.dd-hero-art {
    flex-shrink: 0; animation: ddFloat 4.2s ease-in-out infinite;
    filter: drop-shadow(0 14px 30px rgba(56, 189, 248, 0.30));
}

.dd-card {
    background: linear-gradient(180deg, rgba(19, 28, 49, 0.94) 0%, rgba(12, 18, 34, 0.98) 100%);
    border: 1px solid rgba(148, 163, 184, 0.20);
    border-radius: 22px; overflow: hidden; margin-bottom: 14px;
    box-shadow: 0 14px 34px rgba(0, 0, 0, 0.35);
    transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease;
}
.dd-card:hover {
    transform: translateY(-5px); border-color: rgba(56, 189, 248, 0.72);
    box-shadow: 0 20px 44px rgba(14, 165, 233, 0.20);
}
.dd-card-banner { width: 100%; height: 118px; display: block; }
.dd-card-body { padding: 18px 20px 20px 20px; }
.dd-card-title { font-size: 1.15rem; font-weight: 700; color: #ffffff; margin-bottom: 6px; }
.dd-card-desc { font-size: 0.91rem; color: #94a3b8; line-height: 1.55; min-height: 44px; }

.dd-banner {
    background: linear-gradient(135deg, rgba(14, 165, 233, 0.14), rgba(139, 92, 246, 0.16));
    border: 1px solid rgba(56, 189, 248, 0.38);
    border-radius: 16px;
    padding: 14px 18px;
    color: #f1f5f9;
    font-size: 0.95rem;
    font-weight: 500;
    margin-bottom: 14px;
}
.dd-banner-ok {
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.16), rgba(15, 23, 42, 0.92));
    border: 1px solid rgba(52, 211, 153, 0.45);
    border-radius: 14px;
    padding: 12px 16px;
    color: #a7f3d0;
    font-weight: 600;
    margin: 10px 0 12px 0;
}
.dd-result-box {
    background: linear-gradient(180deg, rgba(17, 25, 45, 0.96), rgba(11, 17, 32, 0.98));
    border: 1px solid rgba(148, 163, 184, 0.25);
    border-radius: 18px;
    padding: 20px 22px;
    margin: 12px 0 16px 0;
    color: #f1f5f9;
    line-height: 1.7;
    overflow-wrap: break-word;
}

.dd-about-card {
    background: linear-gradient(160deg, rgba(19, 28, 49, 0.92), rgba(11, 16, 31, 0.96));
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 20px; padding: 20px; height: 100%;
}
.dd-about-title { font-family: 'Space Grotesk', system-ui, sans-serif; font-weight: 700; color: #ffffff; font-size: 1.08rem; margin-bottom: 8px; }
.dd-about-desc { color: #94a3b8; font-size: 0.9rem; line-height: 1.6; }

.dd-chip-row { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }
.dd-chip {
    background: rgba(56, 189, 248, 0.14); border: 1px solid rgba(56, 189, 248, 0.35);
    color: #e0f2fe; font-size: 0.8rem; font-weight: 600; padding: 6px 12px; border-radius: 999px;
}

/* Main Action Buttons */
[data-testid="stMainBlockContainer"] .stButton > button,
[data-testid="stMainBlockContainer"] .stFormSubmitButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #0ea5e9 0%, #8b5cf6 100%) !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    font-weight: 700 !important;
    border: 1px solid rgba(255, 255, 255, 0.22) !important;
    border-radius: 13px !important;
    min-height: 46px;
    box-shadow: 0 8px 24px rgba(139, 92, 246, 0.32) !important;
    transition: all 0.2s ease !important;
}
[data-testid="stMainBlockContainer"] .stButton > button *,
[data-testid="stMainBlockContainer"] .stFormSubmitButton > button * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
[data-testid="stMainBlockContainer"] .stButton > button:hover,
.stFormSubmitButton > button:hover {
    filter: brightness(1.12);
    transform: translateY(-2px) !important;
}

.stTabs [data-baseweb="tab-list"] {
    background: #11182c; padding: 6px; border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 16px; gap: 8px;
}
.stTabs [data-baseweb="tab"] {
    color: #cbd5e1 !important; border-radius: 12px; padding: 10px 18px; font-weight: 700;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(90deg, #0ea5e9, #8b5cf6) !important;
    color: #ffffff !important;
}

[data-testid="stForm"] {
    background: rgba(15, 23, 42, 0.9);
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 20px; padding: 22px;
}

.stTextInput input, .stTextArea textarea {
    background-color: #11192e !important;
    color: #f8fafc !important;
    -webkit-text-fill-color: #f8fafc !important;
    border: 1.5px solid rgba(148, 163, 184, 0.32) !important;
    border-radius: 12px !important;
}

/* Chat Input Bar */
[data-testid="stChatInput"],
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] [data-baseweb="textarea"] {
    background-color: #0f172a !important;
    color: #f8fafc !important;
    border-color: rgba(56, 189, 248, 0.55) !important;
    border-radius: 16px !important;
}
[data-testid="stChatInput"] textarea {
    background-color: #0f172a !important;
    color: #f8fafc !important;
    -webkit-text-fill-color: #f8fafc !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #94a3b8 !important;
    -webkit-text-fill-color: #94a3b8 !important;
}
[data-testid="stChatInput"] button {
    background: linear-gradient(135deg, #0ea5e9, #8b5cf6) !important;
    color: #ffffff !important;
    border-radius: 12px !important;
}
[data-testid="stChatInput"] button svg {
    fill: #ffffff !important;
    stroke: #ffffff !important;
}

/* Dark Glass Audio Player & Voice Recorder */
[data-testid="stAudio"] {
    background: linear-gradient(135deg, #0d1528 0%, #16213c 100%) !important;
    border: 1px solid rgba(56, 189, 248, 0.42) !important;
    border-radius: 18px !important;
    padding: 8px 12px !important;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.42) !important;
}
[data-testid="stAudio"] audio {
    width: 100% !important;
    filter: invert(0.94) hue-rotate(185deg) brightness(1.08) contrast(0.95) !important;
    border-radius: 12px !important;
}
[data-testid="stAudioInput"] {
    background: linear-gradient(135deg, #0d1528 0%, #16213c 100%) !important;
    border: 1px solid rgba(56, 189, 248, 0.42) !important;
    border-radius: 18px !important;
    padding: 16px 18px 14px 18px !important;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.42) !important;
}
[data-testid="stAudioInput"] > label,
[data-testid="stAudioInput"] [data-testid="stWidgetLabel"] {
    display: block !important;
    position: static !important;
    margin: 0 0 10px 0 !important;
    padding: 0 !important;
    color: #e2e8f0 !important;
    -webkit-text-fill-color: #e2e8f0 !important;
    font-size: 0.92rem !important;
    font-weight: 600 !important;
}
[data-testid="stAudioInput"] > div,
[data-testid="stAudioInput"] section {
    background: rgba(8, 13, 25, 0.72) !important;
    border: 1px solid rgba(148, 163, 184, 0.22) !important;
    border-radius: 14px !important;
    padding: 8px 12px !important;
}
[data-testid="stAudioInput"] * {
    color: #e2e8f0 !important;
    -webkit-text-fill-color: #e2e8f0 !important;
}
[data-testid="stAudioInput"] button {
    background: linear-gradient(135deg, #0ea5e9, #8b5cf6) !important;
    border-radius: 999px !important;
}

/* File Uploader High Contrast */
[data-testid="stFileUploader"],
[data-testid="stFileUploader"] section {
    background: linear-gradient(135deg, rgba(13, 21, 40, 0.96), rgba(20, 29, 54, 0.96)) !important;
    border: 2px dashed rgba(56, 189, 248, 0.5) !important;
    border-radius: 18px !important;
    padding: 18px !important;
}
[data-testid="stFileUploader"] *,
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] small {
    color: #e2e8f0 !important;
    -webkit-text-fill-color: #e2e8f0 !important;
}
[data-testid="stFileUploader"] button {
    background: linear-gradient(90deg, #0ea5e9, #8b5cf6) !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
}

[data-testid="stChatMessage"] {
    background: rgba(17, 25, 45, 0.9);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 16px; padding: 16px; margin-bottom: 12px;
}

.dd-footer, .dd-footer strong {
    text-align: center;
    padding: 26px 12px;
    margin-top: 44px;
    border-top: 1px solid rgba(148, 163, 184, 0.18);
    color: #cbd5e1 !important;
    font-size: 0.85rem;
}

/* ==================================================
   MOBILE RESPONSIVE OVERRIDES
================================================== */
@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"] {
        padding: 0.75rem 0.9rem 5rem 0.9rem !important;
    }

    .dd-hero {
        flex-direction: column !important;
        align-items: flex-start !important;
        padding: 20px 18px !important;
        border-radius: 20px !important;
        gap: 14px !important;
    }

    .dd-hero-left {
        min-width: 0 !important;
        width: 100% !important;
    }

    .dd-hero-sub {
        font-size: 0.92rem !important;
        overflow-wrap: break-word !important;
    }

    .dd-hero-art {
        align-self: center !important;
    }

    .dd-hero-art svg {
        width: 112px !important;
        height: 100px !important;
    }

    .dd-sec-heading {
        font-size: 1.24rem !important;
    }

    .dd-card-desc {
        min-height: 0 !important;
    }

    [data-testid="stSidebarCollapsedControl"] {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
    }

    [data-testid="stSidebarCollapsedControl"] button {
        width: 46px !important;
        height: 44px !important;
    }

    [data-testid="stSidebar"] {
        min-width: 280px !important;
        max-width: 85vw !important;
    }
}

/* ===== DIGITAL DOST SIDEBAR VISIBILITY FIX ===== */

/* Keep sidebar visible when expanded */
[data-testid="stSidebar"] {
    display: block !important;
    visibility: visible !important;
    opacity: 1 !important;
    min-width: 280px !important;
    background: linear-gradient(
        160deg,
        #10243F,
        #101D38,
        #251644
    ) !important;
}

/* Make collapsed sidebar toggle visible */
[data-testid="stSidebarCollapsedControl"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    z-index: 999999 !important;
}

/* Toggle button design */
[data-testid="stSidebarCollapsedControl"] button {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    background: linear-gradient(
        135deg,
        #0284c7,
        #7c3aed
    ) !important;
    border: 2px solid #38bdf8 !important;
    border-radius: 12px !important;
    min-width: 44px !important;
    min-height: 44px !important;
    box-shadow: 0 0 15px rgba(56,189,248,0.5) !important;
}

/* Toggle icon */
[data-testid="stSidebarCollapsedControl"] svg {
    color: white !important;
    fill: none !important;
    stroke: white !important;
    opacity: 1 !important;
}

/* Sidebar close button */
[data-testid="stSidebarCollapseButton"] button {
    background: #17345B !important;
    border: 1px solid #38bdf8 !important;
    visibility: visible !important;
    opacity: 1 !important;
}

/* Sidebar collapse / expand button (<< and >>) */
[data-testid="stSidebarCollapseButton"] button,
[data-testid="stExpandSidebarButton"] button,
[data-testid="collapsedControl"] button {
    background-color: #2e344e !important; /* Halka blue-gray background */
    color: #ffffff !important;            /* Pure white icon */
    border: 1px solid #6366f1 !important; /* Subtle purple/blue border */
    border-radius: 8px !important;
    opacity: 1 !important;
}

/* Hover karne par color */
[data-testid="stSidebarCollapseButton"] button:hover,
[data-testid="stExpandSidebarButton"] button:hover,
[data-testid="collapsedControl"] button:hover {
    background-color: #6366f1 !important;
    color: #ffffff !important;
}

/* Button ke andar wale SVG arrow icon ko white karna */
[data-testid="stSidebarCollapseButton"] svg,
[data-testid="stExpandSidebarButton"] svg,
[data-testid="collapsedControl"] svg {
    fill: #ffffff !important;
    color: #ffffff !important;
}
/* Sidebar ke top header ka background */
[data-testid="stSidebarHeader"] {
    background-color: #161b33 !important; /* Ya koi bhi lighter shade */
    border-bottom: 1px solid rgba(255, 255, 255, 0.1) !important;
}

</style>
"""



st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
# ==================================================
# CUSTOM VECTOR LOGO & ILLUSTRATED GRAPHICS
# ==================================================
BRAND_LOGO_SVG = (
    '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">'
    '<path d="M12 2.5L14.4 9.6L21.5 12L14.4 14.4L12 21.5L9.6 14.4L2.5 12L9.6 9.6L12 2.5Z" '
    'fill="#ffffff" stroke="#e0f2fe" stroke-width="1.2" stroke-linejoin="round"/>'
    '</svg>'
)

NAV_ICONS = {
    "Home Dashboard": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5L12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1v-9.5z"/></svg>',
    "AI Digital Assistant": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#818cf8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
    "AI Form Explainer": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/></svg>',
    "Voice Assistance": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5"/></svg>',
    "Digital Safety Center": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fb7185" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2l8 3.5v6.5c0 5.2-3.4 9.5-8 11-4.6-1.5-8-5.8-8-11V5.5L12 2z"/><path d="M9 12l2 2 4-4"/></svg>',
    "About": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 16v-4M12 8h.01"/></svg>',
}

HERO_ILLUSTRATION_SVG = (
    '<svg width="142" height="126" viewBox="0 0 140 124" fill="none" xmlns="http://www.w3.org/2000/svg">'
    '<defs><linearGradient id="g1" x1="0" y1="0" x2="140" y2="124" gradientUnits="userSpaceOnUse">'
    '<stop stop-color="#38bdf8"/><stop offset="1" stop-color="#a855f7"/></linearGradient></defs>'
    '<circle cx="70" cy="62" r="56" fill="url(#g1)" fill-opacity="0.14" stroke="url(#g1)" stroke-width="2"/>'
    '<circle cx="70" cy="62" r="42" stroke="rgba(255,255,255,0.16)" stroke-dasharray="5 5"/>'
    '<rect x="34" y="29" width="72" height="54" rx="20" fill="#0f172a" stroke="url(#g1)" stroke-width="3"/>'
    '<circle cx="59" cy="55" r="5.5" fill="#38bdf8"/>'
    '<circle cx="81" cy="55" r="5.5" fill="#c084fc"/>'
    '<path d="M60 65 Q70 72 80 65" stroke="#34d399" stroke-width="2.8" stroke-linecap="round"/>'
    '<rect x="48" y="88" width="44" height="14" rx="7" fill="url(#g1)"/>'
    '</svg>'
)

ABOUT_BANNER_SVG = (
    '<svg width="160" height="115" viewBox="0 0 160 115" fill="none" xmlns="http://www.w3.org/2000/svg">'
    '<defs><linearGradient id="abGlow" x1="0" y1="0" x2="160" y2="115" gradientUnits="userSpaceOnUse">'
    '<stop stop-color="#38bdf8"/><stop offset="1" stop-color="#a855f7"/></linearGradient></defs>'
    '<rect x="14" y="16" width="132" height="84" rx="18" fill="rgba(15,23,42,0.85)" stroke="url(#abGlow)" stroke-width="2.2"/>'
    '<circle cx="52" cy="58" r="18" fill="rgba(56,189,248,0.20)" stroke="#38bdf8" stroke-width="2"/>'
    '<path d="M46 58l4 4 9-9" stroke="#34d399" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>'
    '<line x1="82" y1="45" x2="126" y2="45" stroke="#e2e8f0" stroke-width="4" stroke-linecap="round"/>'
    '<line x1="82" y1="59" x2="116" y2="59" stroke="#a855f7" stroke-width="4" stroke-linecap="round"/>'
    '<line x1="82" y1="73" x2="106" y2="73" stroke="#38bdf8" stroke-width="4" stroke-linecap="round"/>'
    '</svg>'
)

def feature_visual_banner(c1: str, c2: str, accent: str, icon_path: str, gid: str) -> str:
    return (
        f'<svg class="dd-card-banner" viewBox="0 0 600 118" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">'
        f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="600" y2="118" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/></linearGradient></defs>'
        f'<rect width="600" height="118" fill="url(#{gid})"/>'
        f'<circle cx="510" cy="30" r="68" fill="{accent}" fill-opacity="0.22"/>'
        f'<circle cx="430" cy="100" r="46" fill="#ffffff" fill-opacity="0.06"/>'
        f'<g transform="translate(28, 28)">{icon_path}</g>'
        f'</svg>'
    )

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
# BACKEND HELPERS (GROQ + AUTO MODEL DISCOVERY)
# ==================================================
def get_groq_client():
    api_key = st.secrets.get("GROQ_API_KEY", None)
    return Groq(api_key=api_key) if api_key else None

@st.cache_data(ttl=3600, show_spinner=False)
def get_available_groq_models(api_key: str):
    client = Groq(api_key=api_key)
    models = client.models.list()
    return [m.id for m in models.data]

def pick_text_model(api_key: str) -> str:
    preferred = [
        "openai/gpt-oss-120b",
        "openai/gpt-oss-20b",
        "moonshotai/kimi-k2-instruct",
        "llama-3.3-70b-versatile",
        "llama-3.1-8b-instant",
    ]
    try:
        available = get_available_groq_models(api_key)
        for p in preferred:
            if p in available:
                return p
        for m in available:
            low = m.lower()
            if not any(k in low for k in ["whisper", "guard", "tts", "orpheus", "safeguard"]):
                return m
    except Exception:
        pass
    return "openai/gpt-oss-120b"

def pick_vision_model(api_key: str):
    preferred_vision = [
        "meta-llama/llama-4-scout-17b-16e-instruct",
        "meta-llama/llama-4-maverick-17b-128e-instruct",
    ]
    try:
        available = get_available_groq_models(api_key)
        for p in preferred_vision:
            if p in available:
                return p
        for m in available:
            low = m.lower()
            if any(k in low for k in ["vision", "scout", "maverick", "vl"]):
                return m
    except Exception:
        pass
    return None

def try_local_ocr(image_bytes: bytes) -> str:
    try:
        import pytesseract
        img = Image.open(io.BytesIO(image_bytes))
        return (pytesseract.image_to_string(img) or "").strip()
    except Exception:
        return ""

def language_instruction(lang: str) -> str:
    if lang == "Urdu":
        return "Respond strictly in simple, clear Urdu (اردو script) that beginners can easily understand."
    elif lang == "Roman Urdu":
        return "Respond strictly in simple, friendly Roman Urdu (Urdu written in English letters) that beginners can easily understand."
    return "Respond in simple, clear, beginner-friendly English."

def ask_groq(prompt: str, lang: str, system_role: str = "", messages_history=None) -> str:
    api_key = st.secrets.get("GROQ_API_KEY", None)
    if not api_key:
        return "Add GROQ_API_KEY in Streamlit Secrets to enable AI responses."
    client = Groq(api_key=api_key)
    sys_msg = f"You are Digital Dost, a friendly AI digital literacy assistant. {language_instruction(lang)} {system_role}"
    messages = [{"role": "system", "content": sys_msg}]
    if messages_history:
        for m in messages_history[-6:]:
            messages.append({"role": m["role"], "content": m["content"]})
    messages.append({"role": "user", "content": prompt})

    model_id = pick_text_model(api_key)
    try:
        response = client.chat.completions.create(
            model=model_id,
            messages=messages,
            temperature=0.6,
            max_tokens=1024
        )
        return response.choices[0].message.content
    except Exception:
        return "Unable to generate a response right now. Please try again."

def analyze_image_with_groq(image_bytes: bytes, mime_type: str, file_name: str, user_note: str, lang: str) -> str:
    api_key = st.secrets.get("GROQ_API_KEY", None)
    if not api_key:
        return "Add GROQ_API_KEY in Streamlit Secrets to analyze images."
    client = Groq(api_key=api_key)
    vision_model = pick_vision_model(api_key)

    prompt_text = (
        f"Explain this uploaded form or document image in very simple, beginner-friendly language. "
        f"List important fields to fill, instructions, deadlines, and any warnings. "
        f"User note: {user_note or 'Explain everything clearly.'}. {language_instruction(lang)}"
    )

    if vision_model:
        b64_img = base64.b64encode(image_bytes).decode("utf-8")
        try:
            response = client.chat.completions.create(
                model=vision_model,
                messages=[{
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt_text},
                        {"type": "image_url", "image_url": {"url": f"data:{mime_type};base64,{b64_img}"}}
                    ]
                }],
                temperature=0.4,
                max_tokens=1024
            )
            return response.choices[0].message.content
        except Exception:
            pass

    ocr_text = try_local_ocr(image_bytes)
    if ocr_text:
        return ask_groq(
            f"Extracted OCR text from uploaded image ({file_name}):\n\n{ocr_text[:6000]}\n\n{prompt_text}",
            lang
        )

    fallback_prompt = (
        f"A user uploaded an image named '{file_name}' ({mime_type}) to explain a form/document. "
        f"User note/question: '{user_note or 'Explain what to look for in this form.'}'. "
        f"Provide a clear, beginner-friendly checklist of fields to verify, required documents, "
        f"common mistakes to avoid, and next steps. {language_instruction(lang)}"
    )
    return ask_groq(fallback_prompt, lang)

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
    except Exception:
        return ""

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
nav_items = [
    ("Home Dashboard", "Home Dashboard"),
    ("AI Digital Assistant", "AI Assistant"),
    ("AI Form Explainer", "Form Explainer"),
    ("Voice Assistance", "Voice AI"),
    ("Digital Safety Center", "Safety Center"),
    ("About", "About Digital Dost"),
]

lang_hints = {
    "English": "Active: English",
    "Urdu": "Active: اردو (Urdu)",
    "Roman Urdu": "Active: Roman Urdu",
}

with st.sidebar:
    st.markdown(
        f'<div class="dd-side-brand">'
        f'<div class="dd-side-row">'
        f'<div class="dd-side-logo">{BRAND_LOGO_SVG}</div>'
        f'<div><div class="dd-side-title">Digital Dost</div>'
        f'<div class="dd-side-tag">AI Literacy Suite</div></div>'
        f'<span class="dd-side-badge">AI</span>'
        f'</div></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dd-side-label">'
        '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a15 15 0 0 1 0 18M12 3a15 15 0 0 0 0 18"/></svg>'
        'Language</div>',
        unsafe_allow_html=True
    )
    st.session_state.language = st.selectbox(
        "Language",
        ["English", "Urdu", "Roman Urdu"],
        index=["English", "Urdu", "Roman Urdu"].index(st.session_state.language),
        label_visibility="collapsed"
    )
    st.markdown(
        f'<div class="dd-lang-pill">{lang_hints[st.session_state.language]}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dd-side-label">'
        '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#a855f7" stroke-width="2"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>'
        'Workspace</div>',
        unsafe_allow_html=True
    )

    for page_key, label in nav_items:
        icon_svg = NAV_ICONS[page_key]
        if st.session_state.nav_page == page_key:
            st.markdown(
                f'<div class="dd-nav-active">{icon_svg}<span>{label}</span></div>',
                unsafe_allow_html=True
            )
        else:
            if st.button(f"{label}", key=f"nav_{page_key}", use_container_width=True):
                st.session_state.nav_page = page_key
                st.rerun()

    st.markdown(
        '<div class="dd-side-team">'
        '<strong><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="2"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5M2 12l10 5 10-5"/></svg>Team Innovators</strong>'
        '<p>Guided tech literacy, OCR form decoding & scam defense in English, Urdu, and Roman Urdu.</p>'
        '</div>',
        unsafe_allow_html=True
    )

lang = st.session_state.language
page = st.session_state.nav_page

def section_header(title: str):
    st.markdown(f'<div class="dd-sec-heading">{title}</div>', unsafe_allow_html=True)
    # ==================================================
# PAGE 1: HOME DASHBOARD
# ==================================================
if page == "Home Dashboard":
    st.markdown(
        f'<div class="dd-hero">'
        f'<div class="dd-hero-left">'
        f'<div class="dd-pill">AI-Powered Digital Companion</div>'
        f'<h1 class="dd-hero-title">Digital Dost</h1>'
        f'<p class="dd-hero-sub">Technology made simple for everyone. Ask questions, understand complex forms & PDFs, '
        f'listen to voice explanations, and stay safe from online scams—in your own language.</p>'
        f'</div>'
        f'<div class="dd-hero-art">{HERO_ILLUSTRATION_SVG}</div>'
        f'</div>',
        unsafe_allow_html=True
    )

    section_header("Explore Smart Tools")

    chat_svg = '<circle cx="30" cy="30" r="24" fill="rgba(56,189,248,0.28)" stroke="#38bdf8" stroke-width="2.5"/><path d="M20 26h20M20 34h13" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round"/>'
    doc_svg = '<rect x="14" y="8" width="32" height="44" rx="6" fill="rgba(168,85,247,0.28)" stroke="#c084fc" stroke-width="2.5"/><path d="M22 21h16M22 30h16M22 39h10" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round"/>'
    mic_svg = '<rect x="23" y="10" width="14" height="26" rx="7" fill="rgba(16,185,129,0.28)" stroke="#34d399" stroke-width="2.5"/><path d="M16 28c0 8 6 13 14 13s14-5 14-13M30 41v9" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round"/>'
    shield_svg = '<path d="M30 8L48 16v14c0 12-8 20-18 24-10-4-18-12-18-24V16l18-8z" fill="rgba(244,63,94,0.28)" stroke="#fb7185" stroke-width="2.5"/><path d="M23 30l5 5 10-10" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown(
            f'<div class="dd-card">'
            f'{feature_visual_banner("#0c4a6e", "#1e1b4b", "#38bdf8", chat_svg, "b1")}'
            f'<div class="dd-card-body">'
            f'<div class="dd-card-title">AI Digital Assistant</div>'
            f'<div class="dd-card-desc">Step-by-step guidance for mobile apps, Gmail, WhatsApp, banking, and internet settings.</div>'
            f'</div></div>',
            unsafe_allow_html=True
        )
        if st.button("Open AI Assistant →", key="btn_chat", use_container_width=True):
            st.session_state.nav_page = "AI Digital Assistant"
            st.rerun()

        st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

        st.markdown(
            f'<div class="dd-card">'
            f'{feature_visual_banner("#064e3b", "#0f172a", "#34d399", mic_svg, "b3")}'
            f'<div class="dd-card-body">'
            f'<div class="dd-card-title">Voice Assistance</div>'
            f'<div class="dd-card-desc">Speak your question or listen to clear audio answers without needing to read long text.</div>'
            f'</div></div>',
            unsafe_allow_html=True
        )
        if st.button("Open Voice Assistant →", key="btn_voice", use_container_width=True):
            st.session_state.nav_page = "Voice Assistance"
            st.rerun()

    with col2:
        st.markdown(
            f'<div class="dd-card">'
            f'{feature_visual_banner("#3b0764", "#0f172a", "#c084fc", doc_svg, "b2")}'
            f'<div class="dd-card-body">'
            f'<div class="dd-card-title">AI Form & PDF Explainer</div>'
            f'<div class="dd-card-desc">Upload a photo of any form, bill, or PDF document to get an easy breakdown of what to do.</div>'
            f'</div></div>',
            unsafe_allow_html=True
        )
        if st.button("Open Form Explainer →", key="btn_form", use_container_width=True):
            st.session_state.nav_page = "AI Form Explainer"
            st.rerun()

        st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

        st.markdown(
            f'<div class="dd-card">'
            f'{feature_visual_banner("#4c0519", "#1e1b4b", "#fb7185", shield_svg, "b4")}'
            f'<div class="dd-card-body">'
            f'<div class="dd-card-title">Digital Safety Center</div>'
            f'<div class="dd-card-desc">Check suspicious SMS/WhatsApp links for fraud and test your cyber safety knowledge.</div>'
            f'</div></div>',
            unsafe_allow_html=True
        )
        if st.button("Open Safety Center →", key="btn_safe", use_container_width=True):
            st.session_state.nav_page = "Digital Safety Center"
            st.rerun()

# ==================================================
# PAGE 2: AI DIGITAL ASSISTANT
# ==================================================
elif page == "AI Digital Assistant":
    section_header("AI Digital Assistant")
    st.caption(f"Currently responding in **{lang}**. Ask any tech or smartphone question below.")

    q_cols = st.columns(3)
    quick_prompts = [
        "How do I create a strong password?",
        "How to spot a fake bank SMS?",
        "How to free up phone storage safely?"
    ]
    for idx, qp in enumerate(quick_prompts):
        if q_cols[idx].button(qp, key=f"qp_{idx}", use_container_width=True):
            st.session_state.chat_history.append({"role": "user", "content": qp})
            reply = ask_groq(qp, lang, messages_history=st.session_state.chat_history)
            st.session_state.chat_history.append({"role": "assistant", "content": reply})
            st.rerun()

    for i, msg in enumerate(st.session_state.chat_history):
        with st.chat_message(msg["role"], avatar="✨" if msg["role"] == "assistant" else "👤"):
            st.markdown(msg["content"])
            if msg["role"] == "assistant":
                if st.button("Listen", key=f"tts_{i}"):
                    audio_data = text_to_speech_bytes(msg["content"], lang)
                    if audio_data:
                        st.audio(audio_data, format="audio/mp3")

    user_query = st.chat_input("Type your question here...")
    if user_query:
        st.session_state.chat_history.append({"role": "user", "content": user_query})
        with st.spinner("Thinking..."):
            reply = ask_groq(user_query, lang, messages_history=st.session_state.chat_history)
        st.session_state.chat_history.append({"role": "assistant", "content": reply})
        st.rerun()

    if st.session_state.chat_history:
        if st.button("Clear Conversation"):
            st.session_state.chat_history = []
            st.rerun()

# ==================================================
# PAGE 3: AI FORM & DOCUMENT EXPLAINER
# ==================================================
elif page == "AI Form Explainer":
    section_header("AI Form & Document Explainer")
    tab1, tab2 = st.tabs(["Upload Image / Photo", "Upload PDF Document"])

    with tab1:
        uploaded_img = st.file_uploader("Upload a clear photo of a form, receipt, or notice", type=["png", "jpg", "jpeg", "webp"])
        user_note = st.text_input("Specific question about this image (optional)", placeholder="e.g., What documents do I need to attach?")
        if uploaded_img:
            st.image(uploaded_img, caption="Uploaded Document Preview", width=360)
            if st.button("Explain Image", use_container_width=True):
                with st.spinner("Analyzing image..."):
                    img_bytes = uploaded_img.getvalue()
                    result = analyze_image_with_groq(
                        img_bytes,
                        uploaded_img.type or "image/png",
                        uploaded_img.name,
                        user_note,
                        lang
                    )
                st.markdown('<div class="dd-banner-ok">Analysis Complete</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="dd-result-box">{result}</div>', unsafe_allow_html=True)
                audio_out = text_to_speech_bytes(result, lang)
                if audio_out:
                    st.audio(audio_out, format="audio/mp3")

    with tab2:
        uploaded_pdf = st.file_uploader("Upload a PDF file", type=["pdf"])
        if uploaded_pdf:
            if st.button("Summarize & Explain PDF", use_container_width=True):
                with st.spinner("Reading PDF..."):
                    pdf_text = extract_pdf_text(uploaded_pdf)
                    if pdf_text.strip():
                        prompt = f"Explain this PDF document simply, highlight key points, requirements, and deadlines:\n\n{pdf_text[:6000]}"
                        result = ask_groq(prompt, lang)
                        st.markdown(f'<div class="dd-result-box">{result}</div>', unsafe_allow_html=True)

# ==================================================
# PAGE 4: VOICE ASSISTANCE
# ==================================================
elif page == "Voice Assistance":
    section_header("Voice Assistance")
    st.markdown(
        '<div class="dd-banner">Record your voice question below to get an instant spoken and written answer.</div>',
        unsafe_allow_html=True
    )

    audio_input = st.audio_input("Tap the microphone to record your question")
    if audio_input:
        if st.button("Transcribe & Answer", use_container_width=True):
            with st.spinner("Listening & generating answer..."):
                transcript = transcribe_audio_groq(audio_input.getvalue(), lang)
                question_text = transcript or "How do I use my smartphone safely?"
                ans = ask_groq(question_text, lang)
                st.markdown(
                    f'<div class="dd-result-box"><strong>You asked:</strong> {question_text}<br><br>{ans}</div>',
                    unsafe_allow_html=True
                )
                tts_bytes = text_to_speech_bytes(ans, lang)
                if tts_bytes:
                    st.audio(tts_bytes, format="audio/mp3")

# ==================================================
# PAGE 5: DIGITAL SAFETY CENTER
# ==================================================
elif page == "Digital Safety Center":
    section_header("Digital Safety & Scam Checker")
    tab_scam, tab_quiz = st.tabs(["Suspicious Message / Link Checker", "Quick Safety Quiz"])

    with tab_scam:
        sus_msg = st.text_area("Paste any suspicious SMS, WhatsApp message, or email here:", height=130)
        if st.button("Check for Scam", use_container_width=True):
            if sus_msg.strip():
                with st.spinner("Scanning for fraud indicators..."):
                    scam_prompt = (
                        f"Analyze this message for potential phishing, fraud, or scam tactics. "
                        f"Give a clear SAFE / SUSPICIOUS / DANGEROUS verdict and explain why simply:\n\n{sus_msg}"
                    )
                    verdict = ask_groq(scam_prompt, lang)
                st.markdown(f'<div class="dd-result-box">{verdict}</div>', unsafe_allow_html=True)

    with tab_quiz:
        with st.form("safety_quiz_form"):
            q1 = st.radio(
                "1. Someone calls claiming to be from your bank and asks for your 4-digit OTP code. What should you do?",
                [
                    "Share it quickly so your account stays active",
                    "Never share OTP codes with anyone and hang up immediately",
                    "Send it via WhatsApp instead"
                ]
            )
            q2 = st.radio(
                "2. You receive a link saying 'You won 50,000 PKR! Click here to claim'. What is this?",
                [
                    "A common phishing/scam trap",
                    "An official government reward",
                    "A safe system update"
                ]
            )
            submitted = st.form_submit_button("Check My Score")
            if submitted:
                score = 0
                if "Never share" in q1:
                    score += 1
                if "phishing/scam" in q2:
                    score += 1
                st.markdown(
                    f'<div class="dd-banner-ok">You scored {score} / 2! Always protect your OTPs and avoid unknown links.</div>',
                    unsafe_allow_html=True
                )

# ==================================================
# PAGE 6: ABOUT
# ==================================================
elif page == "About":
    section_header("About Digital Dost")
    st.markdown(
        f'<div class="dd-hero" style="padding:24px 28px;background:radial-gradient(circle at 85% 25%, rgba(139,92,246,0.42), transparent 55%),linear-gradient(135deg,#0d1429 0%,#1a163b 60%,#121b33 100%);">'
        f'<div class="dd-hero-left">'
        f'<div class="dd-pill">Inclusive AI Mission</div>'
        f'<h2 style="margin:0 0 8px 0;">Technology Made Simple for Everyone</h2>'
        f'<p class="dd-hero-sub" style="margin:0;">Digital Dost bridges the digital literacy gap for students, elders, and first-time smartphone users with voice guidance, form explanations, and scam protection.</p>'
        f'<div class="dd-chip-row">'
        f'<span class="dd-chip">English • Urdu • Roman Urdu</span>'
        f'<span class="dd-chip">Voice + Text AI</span>'
        f'<span class="dd-chip">Form & PDF Decoder</span>'
        f'<span class="dd-chip">Scam Shield</span>'
        f'</div></div>'
        f'<div class="dd-hero-art">{ABOUT_BANNER_SVG}</div>'
        f'</div>',
        unsafe_allow_html=True
    )

    a1, a2, a3 = st.columns(3, gap="medium")
    with a1:
        st.markdown('<div class="dd-about-card"><div class="dd-about-title">Multilingual Guidance</div><div class="dd-about-desc">Understand complex tech steps, bills, and portals in English, Urdu, or Roman Urdu without jargon.</div></div>', unsafe_allow_html=True)
    with a2:
        st.markdown('<div class="dd-about-card"><div class="dd-about-title">Visual Form Clarity</div><div class="dd-about-desc">Upload photos or PDFs of forms and get clear field-by-field explanations plus audio playback.</div></div>', unsafe_allow_html=True)
    with a3:
        st.markdown('<div class="dd-about-card"><div class="dd-about-title">Fraud Prevention</div><div class="dd-about-desc">Spot phishing SMS, fake rewards, and OTP traps early with practical safety checks and quizzes.</div></div>', unsafe_allow_html=True)

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
    st.markdown(
        '<div class="dd-about-card">'
        '<div class="dd-about-title">Team Innovators</div>'
        '<div class="dd-about-desc"><b>Group Leader:</b> Mudassar Baig<br>'
        '<b>Team Members:</b> Iqra Fatima • Laiba Qazi • Tayyaba • Mahrukh Baig • Zainab Mahmood</div>'
        '</div>',
        unsafe_allow_html=True
    )

st.markdown(
    '<div class="dd-footer">'
    '<strong>Digital Dost</strong> • Empowering Digital Literacy with AI'
    '</div>',
    unsafe_allow_html=True
)
