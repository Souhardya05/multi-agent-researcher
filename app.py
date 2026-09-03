import streamlit as st
import time
from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain
from rag import build_rag_chain

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchMind · AI Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap');

/* ── Reset & base ── */
html, body, [class*="css"] {
    font-family: 'Outfit', sans-serif;
    color: #e2e8f0;
}

.stApp {
    background: #05050b;
    background-image: 
        radial-gradient(circle at 15% 50%, rgba(90, 24, 154, 0.15), transparent 40%),
        radial-gradient(circle at 85% 30%, rgba(0, 180, 216, 0.12), transparent 40%);
    background-attachment: fixed;
}

/* ── Hide default streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 3rem 4rem; max-width: 1200px; }

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3.5rem 0 2.5rem;
    position: relative;
    animation: fadeInDown 0.8s ease-out;
}
@keyframes fadeInDown {
    from { opacity: 0; transform: translateY(-10px); }
    to { opacity: 1; transform: translateY(0); }
}

.hero-eyebrow {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    font-weight: 500;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #00b4d8;
    margin-bottom: 1rem;
    opacity: 0.9;
}
.hero h1 {
    font-family: 'Outfit', sans-serif;
    font-size: clamp(3rem, 6vw, 5.5rem);
    font-weight: 800;
    line-height: 1.0;
    letter-spacing: -0.04em;
    color: #ffffff;
    margin: 0 0 1rem;
}
.hero h1 span {
    background: linear-gradient(135deg, #00b4d8, #7b2cbf);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero-sub {
    font-size: 1.1rem;
    font-weight: 300;
    color: #94a3b8;
    max-width: 550px;
    margin: 0 auto;
    line-height: 1.6;
}

/* ── Divider ── */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(123, 44, 191, 0.4), transparent);
    margin: 2rem 0;
}

/* ── Glassmorphism Card Base ── */
.glass-card {
    background: rgba(15, 15, 25, 0.4);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
    border-radius: 20px;
}

/* ── Input card ── */
.input-card {
    padding: 2.5rem;
    margin-bottom: 2rem;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}
.input-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 40px 0 rgba(123, 44, 191, 0.15);
    border: 1px solid rgba(123, 44, 191, 0.3);
}

/* ── Streamlit input overrides ── */
.stTextInput > div > div > input {
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 12px !important;
    color: #f8fafc !important;
    font-family: 'Outfit', sans-serif !important;
    font-size: 1.05rem !important;
    padding: 0.8rem 1.2rem !important;
    transition: all 0.3s ease !important;
}
.stTextInput > div > div > input:focus {
    background: rgba(0, 180, 216, 0.05) !important;
    border-color: #00b4d8 !important;
    box-shadow: 0 0 0 4px rgba(0, 180, 216, 0.15) !important;
}
.stTextInput > label {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    color: #94a3b8 !important;
    font-weight: 500 !important;
}

/* ── Button ── */
.stButton > button {
    background: linear-gradient(135deg, #7b2cbf 0%, #00b4d8 100%) !important;
    color: #ffffff !important;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    letter-spacing: 0.05em !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.75rem 2.5rem !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 20px rgba(0, 180, 216, 0.25) !important;
    width: 100%;
}
.stButton > button:hover {
    transform: translateY(-3px) scale(1.02) !important;
    box-shadow: 0 8px 30px rgba(123, 44, 191, 0.4) !important;
}
.stButton > button:active {
    transform: translateY(0) scale(0.98) !important;
}

/* ── Pipeline step cards ── */
.step-card {
    background: rgba(15, 15, 25, 0.4);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 16px;
    padding: 1.5rem 1.8rem;
    margin-bottom: 1.2rem;
    position: relative;
    overflow: hidden;
    transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}
.step-card:hover {
    transform: translateX(5px);
    background: rgba(255, 255, 255, 0.03);
}
.step-card.active {
    border-color: rgba(0, 180, 216, 0.4);
    background: rgba(0, 180, 216, 0.05);
    box-shadow: 0 0 20px rgba(0, 180, 216, 0.1);
}
.step-card.done {
    border-color: rgba(16, 185, 129, 0.3);
    background: rgba(16, 185, 129, 0.03);
}
.step-card::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 4px;
    background: rgba(255,255,255,0.05);
    transition: background 0.3s;
}
.step-card.active::before { background: #00b4d8; }
.step-card.done::before   { background: #10b981; }

.step-header {
    display: flex;
    align-items: center;
    gap: 1rem;
    margin-bottom: 0.4rem;
}
.step-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    font-weight: 700;
    color: #94a3b8;
}
.step-card.active .step-num { color: #00b4d8; }
.step-card.done .step-num { color: #10b981; }

.step-title {
    font-family: 'Outfit', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: #f8fafc;
}
.step-status {
    margin-left: auto;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    padding: 0.2rem 0.6rem;
    border-radius: 20px;
    background: rgba(255,255,255,0.05);
}
.status-waiting  { color: #64748b; }
.status-running  { color: #00b4d8; background: rgba(0,180,216,0.1); animation: pulse 2s infinite; }
.status-done     { color: #10b981; background: rgba(16,185,129,0.1); }

@keyframes pulse {
    0% { box-shadow: 0 0 0 0 rgba(0,180,216, 0.4); }
    70% { box-shadow: 0 0 0 6px rgba(0,180,216, 0); }
    100% { box-shadow: 0 0 0 0 rgba(0,180,216, 0); }
}

/* ── Result panels ── */
.result-panel {
    background: rgba(15, 15, 25, 0.4);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
    padding: 2rem;
    margin-top: 1rem;
    margin-bottom: 1.5rem;
}
.result-panel-title {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #00b4d8;
    margin-bottom: 1.2rem;
    padding-bottom: 0.8rem;
    border-bottom: 1px solid rgba(255,255,255,0.05);
}
.result-content {
    font-size: 0.95rem;
    line-height: 1.8;
    color: #cbd5e1;
    white-space: pre-wrap;
}

/* ── Report & feedback panels ── */
.report-panel, .feedback-panel {
    background: rgba(15, 15, 25, 0.5);
    backdrop-filter: blur(16px);
    border-radius: 20px;
    padding: 2.5rem;
    margin-top: 1.5rem;
    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}
.report-panel { border: 1px solid rgba(123, 44, 191, 0.3); }
.feedback-panel { border: 1px solid rgba(16, 185, 129, 0.3); }

.panel-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin-bottom: 1.5rem;
    padding-bottom: 0.8rem;
}
.panel-label.orange {
    color: #c084fc;
    border-bottom: 1px solid rgba(123, 44, 191, 0.2);
}
.panel-label.green {
    color: #10b981;
    border-bottom: 1px solid rgba(16, 185, 129, 0.2);
}

/* ── Progress text ── */
.stSpinner > div { color: #00b4d8 !important; }

/* ── Expander ── */
details summary {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.8rem !important;
    color: #94a3b8 !important;
    letter-spacing: 0.1em !important;
    cursor: pointer;
    padding: 0.5rem 0 !important;
}

/* ── Section heading ── */
.section-heading {
    font-family: 'Outfit', sans-serif;
    font-size: 1.5rem;
    font-weight: 800;
    color: #f8fafc;
    margin: 2.5rem 0 1.5rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.section-heading::before {
    content: '';
    display: block;
    width: 12px;
    height: 12px;
    background: #00b4d8;
    border-radius: 50%;
    box-shadow: 0 0 10px #00b4d8;
}

/* ── Example Chips ── */
.example-chip {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 8px;
    padding: 0.35rem 0.8rem;
    font-size: 0.8rem;
    color: #cbd5e1;
    font-weight: 500;
    transition: all 0.2s ease;
}
.example-chip:hover {
    background: rgba(255, 255, 255, 0.08);
    border-color: rgba(255, 255, 255, 0.2);
    transform: translateY(-1px);
}

/* ── Toast-style notice ── */
.notice {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    color: #475569;
    text-align: center;
    margin-top: 4rem;
    letter-spacing: 0.1em;
}
</style>
""", unsafe_allow_html=True)


# ── Helper: render a step card ────────────────────────────────────────────────
def step_card(num: str, title: str, state: str, desc: str = ""):
    status_map = {
        "waiting": ("WAITING", "status-waiting"),
        "running": ("● RUNNING", "status-running"),
        "done":    ("✓ DONE",   "status-done"),
    }
    label, cls = status_map.get(state, ("", ""))
    card_cls = {"running": "active", "done": "done"}.get(state, "")
    st.markdown(f"""
    <div class="step-card {card_cls}">
        <div class="step-header">
            <span class="step-num">{num}</span>
            <span class="step-title">{title}</span>
            <span class="step-status {cls}">{label}</span>
        </div>
        {"<div style='font-size:0.82rem;color:#706860;margin-top:0.3rem;'>"+desc+"</div>" if desc else ""}
    </div>
    """, unsafe_allow_html=True)


# ── Session state init ────────────────────────────────────────────────────────
for key in ("results", "running", "done", "chat_history", "rag_chain"):
    if key not in st.session_state:
        if key == "results":
            st.session_state[key] = {}
        elif key == "chat_history":
            st.session_state[key] = []
        elif key == "rag_chain":
            st.session_state[key] = None
        else:
            st.session_state[key] = False


# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">Multi-Agent AI System</div>
    <h1>Research<span>Mind</span></h1>
    <p class="hero-sub">
        Four specialized AI agents collaborate — searching, scraping, writing,
        and critiquing — to deliver a polished research report on any topic.
    </p>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)


# ── Layout: input left, pipeline right ───────────────────────────────────────
col_input, col_spacer, col_pipeline = st.columns([5, 0.5, 4])

with col_input:
    st.markdown('<div class="input-card glass-card">', unsafe_allow_html=True)
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Quantum computing breakthroughs in 2026",
        key="topic_input",
        label_visibility="visible",
    )
    run_btn = st.button("⚡  Run Research Pipeline", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Example chips
    st.markdown("""
    <div style="display:flex;gap:0.75rem;flex-wrap:wrap;margin-bottom:1.5rem;align-items:center;">
        <span style="font-family:'JetBrains Mono',monospace;font-size:0.7rem;color:#94a3b8;letter-spacing:0.1em;text-transform:uppercase;">Try →</span>
    """, unsafe_allow_html=True)
    examples = ["LLM agents 2026", "CRISPR gene editing", "Fusion energy progress"]
    for ex in examples:
        st.markdown(f'<span class="example-chip">{ex}</span>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col_pipeline:
    st.markdown('<div class="section-heading">Pipeline</div>', unsafe_allow_html=True)

    r = st.session_state.results
    done = st.session_state.done

    def s(step):
        if not r:
            return "waiting"
        steps = ["search", "reader", "writer", "critic"]
        idx = steps.index(step)
        completed = list(r.keys())
        # figure out which steps are done
        if step in r:
            return "done"
        # which step is running now (first not in r)
        if st.session_state.running:
            for i, k in enumerate(steps):
                if k not in r:
                    return "running" if k == step else "waiting"
        return "waiting"

    step_card("01", "Search Agent",  s("search"), "Gathers recent web information")
    step_card("02", "Reader Agent",  s("reader"), "Scrapes & extracts deep content")
    step_card("03", "Writer Chain",  s("writer"), "Drafts the full research report")
    step_card("04", "Critic Chain",  s("critic"), "Reviews & scores the report")


# ── Run pipeline ──────────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        st.session_state.results = {}
        st.session_state.running = True
        st.session_state.done = False
        st.rerun()

if st.session_state.running and not st.session_state.done:
    results = {}
    topic_val = st.session_state.topic_input

    # ── Step 1: Search ──
    with st.spinner("🔍  Search Agent is working…"):
        import datetime
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        sys_prompt_search = f"You are a search agent. Today's date is {current_date}. You MUST include the exact source URLs in your final response. NEVER fabricate or simulate information. If you cannot find any URLs, state that clearly instead of inventing things."
        search_agent = build_search_agent()
        sr = search_agent.invoke({
            "messages": [
                ("system", sys_prompt_search),
                ("user", f"Find recent, reliable and detailed information about: {topic_val}")
            ]
        })
        results["search"] = sr["messages"][-1].content
        st.session_state.results = dict(results)
    st.rerun() if False else None   # keep inline for now

    # ── Step 2: Reader ──
    with st.spinner("📄  Reader Agent is scraping top resources…"):
        sys_prompt_reader = "You are a reader agent. NEVER fabricate or simulate a news article or scrape process. If no URLs are provided, state that you cannot proceed. Extract all relevant URLs from the search results and pass them as a list to the scrape_urls_parallel tool to read them all at once. If scraping fails, report the error instead of inventing content."
        reader_agent = build_reader_agent()
        rr = reader_agent.invoke({
            "messages": [
                ("system", sys_prompt_reader),
                ("user",
                f"Based on the following search results about '{topic_val}', "
                f"extract the relevant URLs and scrape them for deeper content.\n\n"
                f"Search Results:\n{results['search']}"
            )]
        })
        results["reader"] = rr["messages"][-1].content
        st.session_state.results = dict(results)

    # ── Step 3: Writer ──
    st.markdown('<div class="report-panel"><div class="panel-label orange">📝 Drafting Report (Live)...</div>', unsafe_allow_html=True)
    writer_placeholder = st.empty()
    
    research_combined = (
        f"SEARCH RESULTS:\n{results['search']}\n\n"
        f"DETAILED SCRAPED CONTENT:\n{results['reader']}"
    )
    
    full_report = ""
    for chunk in writer_chain.stream({
        "topic": topic_val,
        "research": research_combined
    }):
        full_report += chunk
        writer_placeholder.markdown(full_report + "▌")
        
    writer_placeholder.markdown(full_report)
    st.markdown("</div>", unsafe_allow_html=True)
    results["writer"] = full_report
    st.session_state.results = dict(results)

    # ── Step 4: Critic ──
    st.markdown('<div class="feedback-panel"><div class="panel-label green">🧐 Critic Feedback (Live)...</div>', unsafe_allow_html=True)
    critic_placeholder = st.empty()
    
    full_critic = ""
    for chunk in critic_chain.stream({
        "report": results["writer"]
    }):
        full_critic += chunk
        critic_placeholder.markdown(full_critic + "▌")
        
    critic_placeholder.markdown(full_critic)
    st.markdown("</div>", unsafe_allow_html=True)
    results["critic"] = full_critic
    st.session_state.results = dict(results)

    # ── Step 5: Build Knowledge Base for RAG ──
    with st.spinner("🧠  Building Knowledge Base for Chat…"):
        full_text = f"SEARCH RESULTS:\n{results.get('search', '')}\n\nSCRAPED CONTENT:\n{results.get('reader', '')}\n\nREPORT:\n{results.get('writer', '')}"
        st.session_state.rag_chain = build_rag_chain(full_text)

    st.session_state.running = False
    st.session_state.done = True
    st.rerun()


# ── Results display ───────────────────────────────────────────────────────────
r = st.session_state.results

if r:
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">Results</div>', unsafe_allow_html=True)

    # Raw outputs in expanders
    if "search" in r:
        with st.expander("🔍 Search Results (raw)", expanded=False):
            st.markdown(f'<div class="result-panel"><div class="result-panel-title">Search Agent Output</div>'
                        f'<div class="result-content">{r["search"]}</div></div>', unsafe_allow_html=True)

    if "reader" in r:
        with st.expander("📄 Scraped Content (raw)", expanded=False):
            st.markdown(f'<div class="result-panel"><div class="result-panel-title">Reader Agent Output</div>'
                        f'<div class="result-content">{r["reader"]}</div></div>', unsafe_allow_html=True)

    # Final report
    if "writer" in r:
        st.markdown("""
        <div class="report-panel">
            <div class="panel-label orange">📝 Final Research Report</div>
        """, unsafe_allow_html=True)
        st.markdown(r["writer"])   # render markdown natively
        st.markdown("</div>", unsafe_allow_html=True)

        # Download
        st.download_button(
            label="⬇  Download Report (.md)",
            data=r["writer"],
            file_name=f"research_report_{int(time.time())}.md",
            mime="text/markdown",
        )

    # Critic feedback
    if "critic" in r:
        st.markdown("""
        <div class="feedback-panel">
            <div class="panel-label green">🧐 Critic Feedback</div>
        """, unsafe_allow_html=True)
        st.markdown(r["critic"])
        st.markdown("</div>", unsafe_allow_html=True)


# ── Chat Interface ────────────────────────────────────────────────────────────
if st.session_state.done and st.session_state.rag_chain:
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">Chat with your Report</div>', unsafe_allow_html=True)
    
    # Display chat messages from history on app rerun
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # React to user input
    if prompt := st.chat_input("Ask a question about the report..."):
        # Display user message in chat message container
        st.chat_message("user").markdown(prompt)
        # Add user message to chat history
        st.session_state.chat_history.append({"role": "user", "content": prompt})

        # Display assistant response in chat message container
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = st.session_state.rag_chain.invoke({"input": prompt})
                answer = response["answer"]
                st.markdown(answer)
        # Add assistant response to chat history
        st.session_state.chat_history.append({"role": "assistant", "content": answer})


# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="notice">
    ResearchMind · Powered by LangChain multi-agent pipeline · Built with Streamlit
</div>
""", unsafe_allow_html=True)