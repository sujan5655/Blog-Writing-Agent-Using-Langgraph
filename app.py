# import streamlit as st
# import os 
# from dotenv import load_dotenv
# # -----------------------------------------
# # 2. LOAD ENVIRONMENT VARIABLES
# # -----------------------------------------
# load_dotenv(override=True)
# api_key = os.getenv("OPENAI_API_KEY")


# # Verify OpenAI API key
# if not os.getenv("OPENAI_API_KEY"):
#     st.error("OPENAI_API_KEY is missing. Check your .env file.")
#     st.stop()

# print("API Key Loaded:", bool(api_key))

# # Import LangGraph agent
# from agent import run




# # -----------------------------------------
# # 1. PAGE CONFIGURATION
# # -----------------------------------------
# st.set_page_config(
#   page_title="AI Blog Writer",
#     page_icon="✍️",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )


# st.title("AI Blog Writer")
# st.write("Generate research-backed technical blogs""using LangGraph AI agents")

# st.divider()


# topic=st.text_area(
#   "Enter your blog topic ",
#   placeholder="Example: The Future of AI agents",
#   height=120
# )


# generate_button=st.button(
#   "Generate Blog",
#   type="primary",
#   use_container_width=True
# )


# if generate_button:
#   if not topic.strip():
#     st.warning("Please enter a blog topic")
#   else:
#     with st.spinner("AI agents are generating your blog..."):
#       result=run(topic)
#     st.success("Blog generated successfully")
#     final_blog=result.get("final","")
#     if final_blog:
#       st.divider()
#       st.subheader("Generated Blog")
#       st.markdown(final_blog)
#     else:
#       st.error("No blog content was generated")
#     image_specs=result.get("image_specs",[])
#     if image_specs:
#       st.divider()
#       st.subheader("Generated Images")
#       for spec in image_specs:
#         image_path=os.path.join(
#           "images",
#           spec["filename"]
#         )
#         if os.path.exists(image_path):
#           st.image(
#             image_path,
#             caption=spec.get("caption",""),
#             use_container_width=True
#           )
#     st.divider()
#     st.download_button(
#       label="Download Blog",
#       data=final_blog,
#       file_name="generated_blog.md",
#       mime="text/markdown",
#       use_container_width=True
#     )








from pathlib import Path
import os
import re

import streamlit as st
from dotenv import load_dotenv

# ---------------------------------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------------------------------
st.set_page_config(
    page_title="BlogCraft AI | Writing Studio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent
IMAGES_DIR = BASE_DIR / "images"

# Load the project's .env before importing the agent.
load_dotenv(BASE_DIR / ".env", override=True)
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error(
        "OpenAI API key not found. Add OPENAI_API_KEY=your_key to the .env "
        "file in your project folder, then restart the app."
    )
    st.stop()

# Import only after environment variables are loaded.
from agent import run


# ---------------------------------------------------------
# 2. CUSTOM DESIGN SYSTEM
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --ink: #20213A;
        --muted: #777A91;
        --purple: #7357E8;
        --purple-dark: #5D43CF;
        --line: #EAE8F3;
        --surface: #FFFFFF;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 82% 3%, rgba(226, 218, 255, .45), transparent 25rem),
            #F8F7FC;
        color: var(--ink);
    }

    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stToolbar"] { right: 1rem; }

    .block-container {
        max-width: 1440px;
        padding: 2rem 3rem 3.5rem;
    }

    [data-testid="stSidebar"] {
        background: #24213D;
        border-right: 1px solid rgba(255,255,255,.08);
    }
    [data-testid="stSidebar"] * { color: #F4F1FF; }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #BDB8D5;
    }
    [data-testid="stSidebar"] hr {
        border-color: rgba(255,255,255,.13);
    }
    [data-testid="stSidebar"] .stButton button {
        border: 1px solid rgba(255,255,255,.18);
        background: rgba(255,255,255,.08);
        color: white;
    }
    [data-testid="stSidebar"] .stButton button:hover {
        border-color: #B8A8FF;
        background: rgba(255,255,255,.14);
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 11px;
        padding: 8px 2px 18px;
    }
    .brand-mark {
        width: 42px;
        height: 42px;
        display: grid;
        place-items: center;
        border-radius: 14px;
        color: white;
        font-size: 23px;
        font-weight: 800;
        background: linear-gradient(135deg, #A78BFA, #6D55E8 58%, #4F46C9);
        box-shadow: 0 8px 22px rgba(112, 85, 232, .32);
    }
    .brand-name {
        font: 800 19px 'Manrope', sans-serif;
        letter-spacing: -.6px;
        color: white;
    }
    .brand-caption {
        color: #BDB8D5;
        font-size: 11px;
        margin-top: 1px;
    }
    .side-label {
        color: #A9A3C4;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin: 18px 0 10px;
    }
    .workflow-item {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 9px 10px;
        margin: 5px 0;
        border-radius: 10px;
        background: rgba(255,255,255,.055);
        color: #EAE7F8;
        font-size: 12px;
    }
    .workflow-icon {
        width: 27px;
        height: 27px;
        display: grid;
        place-items: center;
        border-radius: 8px;
        background: rgba(167,139,250,.19);
    }
    .side-tech {
        color: #C7C2DA;
        font-size: 12px;
        line-height: 2;
    }

    .topline {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin: 0 0 20px;
    }
    .eyebrow {
        color: #7866D8;
        text-transform: uppercase;
        letter-spacing: 1.8px;
        font-size: 10px;
        font-weight: 800;
    }
    .top-title {
        font: 800 25px 'Manrope', sans-serif;
        color: var(--ink);
        letter-spacing: -1px;
        margin-top: 4px;
    }
    .api-pill {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 8px 13px;
        border-radius: 30px;
        background: #ECFDF5;
        color: #16845B;
        border: 1px solid #C8F1DE;
        font-size: 11px;
        font-weight: 700;
    }
    .api-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #22C58B;
        box-shadow: 0 0 0 4px rgba(34,197,139,.12);
    }

    .hero {
        position: relative;
        overflow: hidden;
        display: grid;
        grid-template-columns: minmax(0, 1.35fr) minmax(250px, .65fr);
        align-items: center;
        gap: 28px;
        min-height: 230px;
        padding: 27px 34px;
        border-radius: 22px;
        color: white;
        background: linear-gradient(112deg, #5542C9 0%, #795CEB 53%, #A17BEF 100%);
        box-shadow: 0 13px 30px rgba(98, 75, 202, .16);
        margin-bottom: 22px;
    }
    .hero-copy { position: relative; z-index: 2; }
    .hero-visual {
        position: relative;
        z-index: 1;
        min-height: 174px;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .hero-orbit {
        position: absolute;
        width: 190px;
        height: 150px;
        border: 1px solid rgba(255,255,255,.2);
        border-radius: 50%;
        transform: rotate(-22deg);
    }
    .hero-paper {
        position: relative;
        width: min(100%, 265px);
        padding: 17px 18px 15px;
        border: 1px solid rgba(255,255,255,.55);
        border-radius: 15px;
        background: rgba(255,255,255,.94);
        box-shadow: 0 15px 35px rgba(43, 27, 116, .22);
        transform: rotate(2deg);
    }
    .paper-top {
        display: flex;
        align-items: center;
        justify-content: space-between;
        color: #7967D6;
        font-size: 9px;
        font-weight: 800;
        letter-spacing: 1.2px;
        margin-bottom: 13px;
    }
    .paper-title {
        color: #292743;
        font: 800 16px 'Manrope', sans-serif;
        line-height: 1.25;
        margin-bottom: 11px;
    }
    .paper-line {
        height: 6px;
        border-radius: 8px;
        background: #EAE7F7;
        margin: 7px 0;
    }
    .paper-line.short { width: 62%; }
    .paper-tags {
        display: flex;
        gap: 6px;
        margin-top: 13px;
    }
    .paper-tag {
        padding: 5px 8px;
        border-radius: 20px;
        background: #F0ECFF;
        color: #7059D6;
        font-size: 8px;
        font-weight: 700;
    }
    .hero-spark {
        position: absolute;
        color: rgba(255,255,255,.45);
        font-size: 48px;
    }
    .hero-spark.one { top: 1px; right: 8px; }
    .hero-spark.two { bottom: 0; left: 4px; font-size: 27px; }
    .hero-kicker {
        color: #E5DEFF;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1.8px;
        text-transform: uppercase;
        margin-bottom: 12px;
    }
    .hero h1 {
        color: white;
        font: 800 clamp(28px, 3vw, 39px) 'Manrope', sans-serif;
        letter-spacing: -1.7px;
        line-height: 1.15;
        margin: 0 0 11px;
        max-width: 690px;
    }
    .hero p {
        color: #EEE9FF;
        font-size: 14px;
        line-height: 1.7;
        margin: 0;
        max-width: 610px;
    }
    .hero-tag {
        display: inline-block;
        margin-top: 20px;
        padding: 7px 12px;
        border: 1px solid rgba(255,255,255,.25);
        border-radius: 30px;
        background: rgba(255,255,255,.12);
        color: white;
        font-size: 11px;
        font-weight: 700;
    }

    .section-head {
        font: 800 19px 'Manrope', sans-serif;
        color: var(--ink);
        letter-spacing: -.5px;
        margin: 5px 0 4px;
    }
    .section-sub {
        color: var(--muted);
        font-size: 12px;
        margin-bottom: 16px;
    }
    .feature-card {
        min-height: 143px;
        padding: 19px 20px;
        border: 1px solid var(--line);
        border-radius: 17px;
        background: rgba(255,255,255,.88);
        box-shadow: 0 5px 18px rgba(37, 31, 77, .035);
        transition: transform .2s ease, box-shadow .2s ease;
    }
    .feature-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 25px rgba(37, 31, 77, .08);
    }
    .feature-icon {
        display: grid;
        place-items: center;
        width: 38px;
        height: 38px;
        border-radius: 12px;
        font-size: 18px;
        margin-bottom: 12px;
    }
    .feature-card h3 {
        color: #292743;
        font: 800 13px 'Manrope', sans-serif;
        margin: 0 0 6px;
    }
    .feature-card p {
        color: #77778E;
        font-size: 11px;
        line-height: 1.55;
        margin: 0;
    }
    .lavender { background: #F0EBFF; }
    .peach { background: #FFF0E8; }
    .mint { background: #E6F8F1; }

    .workspace {
        border: 1px solid var(--line);
        border-radius: 20px;
        padding: 23px 24px 20px;
        background: white;
        box-shadow: 0 8px 28px rgba(37, 31, 77, .045);
    }
    .workspace-label {
        display: flex;
        align-items: center;
        gap: 9px;
        font: 800 16px 'Manrope', sans-serif;
        color: #292743;
        margin-bottom: 5px;
    }
    .workspace-hint {
        color: #85849A;
        font-size: 11px;
        margin-bottom: 18px;
    }

    .stTextArea label, .stTextInput label {
        color: #37344F !important;
        font-size: 12px !important;
        font-weight: 700 !important;
    }
    .stTextArea textarea {
        background: #FBFAFE !important;
        border: 1px solid #E5E1F0 !important;
        border-radius: 13px !important;
        color: #282640 !important;
        font-size: 13px !important;
        line-height: 1.6 !important;
        padding: 14px !important;
    }
    .stTextArea textarea:focus {
        border-color: #8B75ED !important;
        box-shadow: 0 0 0 3px rgba(139,117,237,.12) !important;
    }
    .stButton > button, .stFormSubmitButton > button {
        border-radius: 11px !important;
        min-height: 43px;
        font-weight: 700 !important;
        font-size: 12px !important;
        transition: all .2s ease;
    }
    .stFormSubmitButton > button[kind="primary"] {
        color: white !important;
        border: 0 !important;
        background: linear-gradient(100deg, #6B54DF, #9274EE) !important;
        box-shadow: 0 7px 16px rgba(107,84,223,.2);
    }
    .stFormSubmitButton > button[kind="primary"]:hover {
        border: 0 !important;
        filter: brightness(1.06);
        transform: translateY(-1px);
    }
    .stDownloadButton > button {
        background: #6B54DF !important;
        color: white !important;
        border: 0 !important;
    }

    .tip-card {
        padding: 17px;
        border-radius: 15px;
        background: linear-gradient(135deg, #FFF6ED, #FFF0E9);
        border: 1px solid #F9E2D4;
        margin-top: 8px;
    }
    .tip-card strong {
        display: block;
        color: #8E5438;
        font-size: 12px;
        margin-bottom: 6px;
    }
    .tip-card span {
        color: #986F5D;
        font-size: 11px;
        line-height: 1.6;
    }

    .result-heading {
        font: 800 20px 'Manrope', sans-serif;
        color: #292743;
        letter-spacing: -.5px;
    }
    .result-meta {
        color: #85849A;
        font-size: 11px;
        margin-top: 4px;
    }
    .blog-output {
        background: white;
        border: 1px solid var(--line);
        border-radius: 17px;
        padding: 25px 28px;
        line-height: 1.8;
    }
    .footer {
        text-align: center;
        color: #A09DB2;
        font-size: 10px;
        padding: 38px 0 5px;
    }
    div[data-testid="stStatusWidget"] {
        border-radius: 14px;
        border: 1px solid #E8E3F7;
    }
    @media (max-width: 900px) {
        .block-container { padding: 1.2rem 1rem 2rem; }
        .hero {
            grid-template-columns: minmax(0, 1fr);
            min-height: 0;
            padding: 25px 23px;
        }
        .hero-visual { display: none; }
        .workspace { padding: 18px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# 3. SESSION STATE
# ---------------------------------------------------------
if "blog_result" not in st.session_state:
    st.session_state.blog_result = None
if "image_specs" not in st.session_state:
    st.session_state.image_specs = []
if "blog_topic" not in st.session_state:
    st.session_state.blog_topic = ""
if "topic_input" not in st.session_state:
    st.session_state.topic_input = ""


# ---------------------------------------------------------
# 4. SIDEBAR
# ---------------------------------------------------------
with st.sidebar:
    st.markdown(
        """
        <div class="brand">
            <div class="brand-mark">✦</div>
            <div>
                <div class="brand-name">BlogCraft AI</div>
                <div class="brand-caption">Your intelligent writing studio</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="side-label">Your workspace</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="workflow-item"><span class="workflow-icon">🔎</span> Research agent</div>
        <div class="workflow-item"><span class="workflow-icon">🧭</span> Content planning</div>
        <div class="workflow-item"><span class="workflow-icon">✍️</span> AI writing team</div>
        <div class="workflow-item"><span class="workflow-icon">🧩</span> Content assembly</div>
        <div class="workflow-item"><span class="workflow-icon">🎨</span> Image generation</div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="side-label">Powered by</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="side-tech">
            ◈ &nbsp; LangGraph<br>
            ◈ &nbsp; OpenAI<br>
            ◈ &nbsp; Tavily Search<br>
            ◈ &nbsp; Streamlit & Python
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()
    st.markdown('<div class="side-label">Current document</div>', unsafe_allow_html=True)
    if st.session_state.blog_result:
        st.success("Blog ready")
        st.caption(st.session_state.blog_topic)
        if st.button("Clear current blog", use_container_width=True):
            st.session_state.blog_result = None
            st.session_state.image_specs = []
            st.session_state.blog_topic = ""
            st.rerun()
    else:
        st.caption("No generated blog yet. Start by entering a topic.")

    st.markdown("<br>", unsafe_allow_html=True)
    st.caption("BLOGCRAFT AI  ·  VERSION 1.0")


# ---------------------------------------------------------
# 5. MAIN HEADER + HERO
# ---------------------------------------------------------
left, right = st.columns([3, 1])
with left:
    st.markdown(
        """
        <div class="topline">
            <div>
                <div class="eyebrow">AI CONTENT STUDIO</div>
                <div class="top-title">Your creative workspace</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with right:
    st.markdown(
        '<div style="text-align:right;padding-top:12px">'
        '<span class="api-pill"><span class="api-dot"></span> AI engine connected</span>'
        '</div>',
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <section class="hero">
        <div class="hero-copy">
            <div class="hero-kicker">✦ &nbsp; Ideas into impactful stories</div>
            <h1>Great ideas deserve<br>great writing.</h1>
            <p>
                Research, structure and create thoughtful blog articles with your
                AI writing team. Start with a topic — BlogCraft takes it from there.
            </p>
            <span class="hero-tag">✍️ &nbsp; Research-backed content, made simpler</span>
        </div>
        <div class="hero-visual" aria-hidden="true">
            <div class="hero-orbit"></div>
            <span class="hero-spark one">✦</span>
            <span class="hero-spark two">✧</span>
            <div class="hero-paper">
                <div class="paper-top"><span>✦ BLOGCRAFT STUDIO</span><span>✍</span></div>
                <div class="paper-title">Your next great<br>article starts here.</div>
                <div class="paper-line"></div>
                <div class="paper-line"></div>
                <div class="paper-line short"></div>
                <div class="paper-tags">
                    <span class="paper-tag">Research</span>
                    <span class="paper-tag">Writing</span>
                    <span class="paper-tag">Ideas</span>
                </div>
            </div>
        </div>
    </section>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# 6. FEATURE OVERVIEW
# ---------------------------------------------------------
st.markdown('<div class="section-head">Everything working together</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-sub">A complete content workflow, powered by specialized AI agents.</div>',
    unsafe_allow_html=True,
)

f1, f2, f3 = st.columns(3)
with f1:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon lavender">🔎</div>
            <h3>Research with context</h3>
            <p>Gather useful information and supporting sources before the writing begins.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with f2:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon peach">🧠</div>
            <h3>Intelligent writing team</h3>
            <p>Plan the article and create structured sections with your LangGraph agents.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with f3:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon mint">🎨</div>
            <h3>Visual storytelling</h3>
            <p>Add relevant generated visuals to make your technical articles more engaging.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)


# ---------------------------------------------------------
# 7. BLOG CREATION WORKSPACE
# ---------------------------------------------------------
create_col, tip_col = st.columns([1.75, 1], gap="large")
with create_col:
    with st.container(border=True):

        st.markdown(
            """
            <div class="workspace-label">
                ✨ &nbsp; Create a new blog
            </div>
            <div class="workspace-hint">
                Describe what you want to write about.
                Be as specific as you like.
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.form("blog_generation_form"):
            topic = st.text_area(
                "What should your blog be about?",
                key="topic_input",
                placeholder="Enter your blog topic...",
                height=155,
            )

            st.caption(
                "Tip: Include your target audience and key questions."
            )

            generate_button = st.form_submit_button(
                "✦ Generate my blog",
                type="primary",
                use_container_width=True,
            )

with tip_col:
    st.markdown(
        """
        <div class="tip-card">
            <strong>💡 Make your topic stronger</strong>
            <span>
                Instead of a broad topic like “Artificial Intelligence”, try
                “How AI agents automate customer support for small businesses”.
                Specific topics usually lead to more focused articles.
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        """
        <div class="feature-card" style="min-height:0">
            <div style="font-size:19px;margin-bottom:9px">⚡</div>
            <h3>Your AI workflow</h3>
            <p>1. Research the topic<br>2. Plan the article<br>3. Write each section<br>
            4. Assemble the final blog<br>5. Prepare supporting visuals</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# 8. GENERATE BLOG
# ---------------------------------------------------------
if generate_button:
    if not topic.strip():
        st.warning("Please enter a blog topic before generating.")
    else:
        try:
            with st.status("Your AI writing team is getting to work...", expanded=True) as status:
                st.write("🔎 Researching your topic...")
                st.write("🧭 Planning the article structure...")
                st.write("✍️ Writing and assembling the sections...")
                st.write("🎨 Preparing supporting visuals...")
                result = run(topic.strip())
                status.update(
                    label="Your blog has been generated!",
                    state="complete",
                    expanded=False,
                )

            final_blog = result.get("final", "")
            if not final_blog:
                st.error("The workflow completed, but no final blog content was returned.")
            else:
                st.session_state.blog_result = final_blog
                st.session_state.blog_topic = topic.strip()
                st.session_state.image_specs = result.get("image_specs", [])
                st.success("Your new blog is ready below.")
        except Exception as exc:
            st.error("Something went wrong while generating your blog.")
            with st.expander("View technical error"):
                st.exception(exc)




def render_blog_with_images(blog_markdown, image_specs):
    import re

    pattern = r'!\[([^\]]*)\]\(images/([^)]+)\)'

    parts = re.split(pattern, blog_markdown)

    image_map = {
        spec["filename"]: spec
        for spec in image_specs
        if spec.get("filename")
    }

    # Markdown image syntax splits into:
    # text, alt text, filename, text, alt text, filename...
    for i in range(0, len(parts), 3):
        text_part = parts[i]

        if text_part.strip():
            st.markdown(text_part)

        if i + 2 < len(parts):
            alt_text = parts[i + 1]
            filename = parts[i + 2]

            image_path = IMAGES_DIR / filename

            if image_path.is_file():
                st.image(
                    str(image_path),
                    caption=image_map.get(
                        filename, {}
                    ).get("caption", alt_text),
                    use_container_width=True
                )
            else:
                st.warning(
                    f"Image not found: {filename}"
                )

# ---------------------------------------------------------
# 9. GENERATED BLOG + IMAGES
# ---------------------------------------------------------
if st.session_state.blog_result:
    st.markdown("<br>", unsafe_allow_html=True)
    st.divider()

    result_left, result_right = st.columns([3, 1])
    with result_left:
        st.markdown('<div class="result-heading">Your article is ready ✨</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="result-meta">Topic: {st.session_state.blog_topic}</div>',
            unsafe_allow_html=True,
        )
    with result_right:
        st.markdown(
            '<div style="text-align:right;padding-top:7px">'
            '<span class="api-pill">✓ Generation complete</span></div>',
            unsafe_allow_html=True,
        )

    preview_tab, images_tab = st.tabs(["📄  Article preview", "🎨  Generated visuals"])
    with preview_tab:
     st.markdown('<div class="blog-output">', unsafe_allow_html=True)

     render_blog_with_images(
        st.session_state.blog_result,
        st.session_state.image_specs
    )

     st.markdown("</div>", unsafe_allow_html=True)

     with images_tab:
        image_specs = st.session_state.image_specs
        if not image_specs:
            st.info("No images were generated for this article.")
        else:
            image_cols = st.columns(2)
            for index, spec in enumerate(image_specs):
                filename = spec.get("filename", "")
                image_path = IMAGES_DIR / filename
                with image_cols[index % 2]:
                    if filename and image_path.is_file():
                        st.image(
                            str(image_path),
                            caption=spec.get("caption", ""),
                            use_container_width=True,
                        )
                    else:
                        st.warning(f"Image file not found: {filename or 'missing filename'}")

    st.divider()
    st.markdown('<div class="section-head">Take your content with you</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-sub">Export your article or clear the workspace to start again.</div>',
        unsafe_allow_html=True,
    )

    download_col, clear_col = st.columns([2, 1])
    safe_filename = re.sub(
        r"[^a-zA-Z0-9_-]+",
        "_",
        st.session_state.blog_topic,
    ).strip("_")

    with download_col:
        st.download_button(
            "⬇️  Download article as Markdown",
            data=st.session_state.blog_result,
            file_name=f"{safe_filename or 'blog'}.md",
            mime="text/markdown",
            use_container_width=True,
        )
    with clear_col:
        if st.button("↻  Start a new blog", use_container_width=True):
            st.session_state.blog_result = None
            st.session_state.image_specs = []
            st.session_state.blog_topic = ""
            st.session_state.topic_input = ""
            st.rerun()


# ---------------------------------------------------------
# 10. FOOTER
# ---------------------------------------------------------
st.markdown(
    """
    <div class="footer">
        Made for curious minds and better ideas &nbsp; ✦ &nbsp;
        BlogCraft AI · Streamlit + LangGraph + OpenAI
    </div>
    """,
    unsafe_allow_html=True,
)
