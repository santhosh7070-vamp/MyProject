import streamlit as st


def inject_styles():
    dark = st.session_state.get("dark_mode", True)

    if dark:
        bg = "#0f1115"
        card = "rgba(255,255,255,0.06)"
        text = "#e6e9ef"
        border = "rgba(255,255,255,0.10)"
        field = "#1a1d24"
        link_hover = "rgba(255,255,255,0.08)"
        shadow = "rgba(0,0,0,.35)"
    else:
        bg = "#f4f6fb"
        card = "rgba(255,255,255,0.92)"
        text = "#16181d"
        border = "rgba(0,0,0,0.10)"
        field = "#ffffff"
        link_hover = "rgba(0,0,0,0.06)"
        shadow = "rgba(0,0,0,.15)"

    st.markdown(
        f"""
<style>
html, body, .stApp, [data-testid="stAppViewContainer"] {{
    background: {bg} !important;
    color: {text};
}}

[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stSidebar"],
[data-testid="collapsedControl"] {{ display: none !important; }}

.block-container {{ padding-top: 1rem; }}

[data-stale="true"] {{ opacity: 1 !important; filter: none !important; }}

.stApp p, .stApp label, .stApp span,
.stApp h1, .stApp h2, .stApp h3, .stApp h4,
[data-testid="stMarkdownContainer"],
[data-testid="stMetricValue"],
[data-testid="stMetricLabel"],
[data-testid="stCaptionContainer"] {{ color: {text}; }}

[data-testid="stPageLink"] a {{
    display: flex;
    justify-content: center;
    padding: .45rem .7rem;
    border-radius: 12px;
    white-space: nowrap;
    text-decoration: none;
    transition: background .15s ease;
}}
[data-testid="stPageLink"] a:hover {{ background: {link_hover}; }}
[data-testid="stPageLink"] a[aria-current="page"] {{
    background: linear-gradient(135deg, #22c55e, #0ea5e9);
}}
[data-testid="stPageLink"] a[aria-current="page"] * {{ color: #fff !important; }}

[data-testid="stFileUploaderDropzone"],
[data-testid="stChatInput"],
[data-testid="stChatInput"] textarea,
.stTextInput input {{
    background: {field} !important;
    color: {text} !important;
}}

.bento {{
    background: {card};
    border: 1px solid {border};
    border-radius: 18px;
    padding: 1.2rem;
    transition: box-shadow .2s ease;
}}
.bento:hover {{ transform: none; box-shadow: 0 12px 28px {shadow}; }}
.bento img {{ image-rendering: auto; }}

.hero {{
    background: linear-gradient(135deg, #22c55e 0%, #0ea5e9 100%);
    padding: 2.6rem 2rem;
    border-radius: 22px;
    margin-bottom: 1.6rem;
}}
.hero h1, .hero p {{ color: #fff !important; margin: 0 0 .4rem 0; }}
.hero h1 {{ font-size: 2.4rem; }}
.hero p {{ font-size: 1.05rem; opacity: .92; }}

.section-title {{
    font-size: 1.4rem;
    font-weight: 800;
    margin: 1.4rem 0 .9rem 0;
    color: {text};
}}
</style>
""",
        unsafe_allow_html=True,
    )


def render_hero():
    st.markdown(
        """
<div class="hero">
    <h1>🥗 Food Scanner AI</h1>
    <p>Snap a meal, get instant nutrition, and ask questions about what you eat.</p>
</div>
""",
        unsafe_allow_html=True,
    )