# ==========================================
# SIDEBAR NAVIGATION & LANGUAGE SELECTOR
# ==========================================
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
    selected_nav = st.radio(
        "📌 Navigation",
        nav_options,
        index=nav_options.index(st.session_state.nav_page)
    )
    st.session_state.nav_page = selected_nav

    st.divider()
    st.markdown("**Team Innovators**")
    st.caption("Leader: Mudassar Baig")
    st.caption("Members: Iqra Fatima, Laiba Qazi, Tayyaba, Mahrukh Baig, Zainab Mahmood")

# ==========================================
# HERO SECTION (SHOWN ON ALL PAGES)
# ==========================================
st.markdown(
    f"""
    <div class="hero-container">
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

# ==========================================
# PAGE 1: HOME DASHBOARD
# ==========================================
if st.session_state.nav_page == "Home Dashboard":
    st.markdown('<div class="section-heading">🚀 Core Features</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div class="glass-card">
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
        <div class="glass-card">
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
        <div class="glass-card">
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
        <div class="glass-card">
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
        <div class="glass-card">
            <div class="card-title">📱 Smartphone Basics</div>
            <div class="card-desc">Learn how to use WhatsApp, email, settings, storage cleanup, and online banking safely.</div>
        </div>
        """, unsafe_allow_html=True)
    with ql2:
        st.markdown("""
        <div class="glass-card">
            <div class="card-title">🧾 Online Forms & Gov Portals</div>
            <div class="card-desc">Understand CNIC, passport, scholarship, and bank forms without getting confused by jargon.</div>
        </div>
        """, unsafe_allow_html=True)
    with ql3:
        st.markdown("""
        <div class="glass-card">
            <div class="card-title">🔒 Stay Safe Online</div>
            <div class="card-desc">Never share your OTP, PIN, or password. Verify unknown links before clicking them.</div>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# PAGE 2: AI DIGITAL ASSISTANT
# ==========================================
elif st.session_state.nav_page == "AI Digital Assistant":
    st.markdown('<div class="section-heading">💬 AI Digital Assistant</div>', unsafe_allow_html=True)
    st.caption(f"Current Language: **{st.session_state.language}** — Ask any technology question below.")

    col_ctrl1, col_ctrl2 = st.columns([3, 1])
    with col_ctrl2:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()

    for idx, msg in enumerate(st.session_state.chat_history):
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

# ==========================================
# PAGE 3: AI FORM EXPLAINER
# ==========================================
elif st.session_state.nav_page == "AI Form Explainer":
    st.markdown('<div class="section-heading">📄 AI Form Explainer</div>', unsafe_allow_html=True)
    st.write("Upload any **PDF document** or **Image (PNG, JPG, JPEG)** of a form. Digital Dost will explain all fields and instructions simply.")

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
                        st.warning("Could not extract readable text from this PDF (it may be scanned). Try uploading a clear image/screenshot of the page instead.")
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

# ==========================================
# PAGE 4: VOICE ASSISTANCE
# ==========================================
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

# ==========================================
# PAGE 5: DIGITAL SAFETY CENTER
# ==========================================
elif st.session_state.nav_page == "Digital Safety Center":
    st.markdown('<div class="section-heading">🛡️ Digital Safety Center</div>', unsafe_allow_html=True)
    tab_scam, tab_quiz, tab_tips = st.tabs(["🚨 Scam Checker", "🧠 Safety Quiz", "💡 Safety Tips"])

    # --- A. Scam Checker ---
    with tab_scam:
        st.subheader("Check Suspicious Messages, Emails, or Links")
        st.warning("🔒 Reminder: NEVER share your OTP, PIN, bank details, or passwords with anyone.")
        suspicious_text = st.text_area(
            "Paste the suspicious SMS, WhatsApp message, email, or link here:",
            height=140,
            placeholder="e.g., Congratulations! You won 500,000 PKR. Click this link and share your OTP to claim..."
