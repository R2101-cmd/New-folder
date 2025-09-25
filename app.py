import streamlit as st
from paper_ingest import extract_text_from_pdf, fetch_arxiv_pdf
from embedder import chunk_text, embed_text
from llm_interface import ask_ollama
import tempfile
import time

st.markdown("""
    <style>
    .stApp {
        background: url("https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=1500&q=80");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    body, .stApp { color: #e2e2e2 !important; }
    h1, .stTitle { color: #CABFFF !important; text-shadow: 0 2px 12px #222; }
    .banner {
        background: linear-gradient(90deg, #23235B 0%, #8F5CFF 100%);
        color: #FFD700;
        padding: 18px 30px;
        border-radius: 20px;
        font-size: 1.3em;
        box-shadow: 0 4px 24px 0 rgb(130 70 255 / 10%);
        margin-bottom: 22px;
        text-align: center;
        font-weight: bold;
        letter-spacing: 1px;
    }
    .section-card {
        background: rgba(30, 22, 54, 0.90);
        border-radius: 18px;
        box-shadow: 0 4px 24px 0 rgb(127 97 255 / 14%);
        padding: 18px;
        margin-bottom: 18px;
    }
    .stButton>button {
        background: linear-gradient(90deg, #8F5CFF 0%, #23235B 100%);
        color: #FFD700;
        border-radius: 25px;
        border: none;
        padding: 0.65em 2.2em;
        font-size: 1.13em;
        font-weight: bold;
        box-shadow: 0 4px 16px rgba(130,70,255,0.17);
        transition: transform 0.2s;
        margin-bottom:10px;
    }
    .stButton>button:hover {
        background: linear-gradient(90deg, #FFD700 0%, #8F5CFF 100%);
        color: #23235B;
        transform: scale(1.08);
        box-shadow: 0 8px 32px rgba(130,70,255,0.22);
    }
    .stTextArea textarea {
        background: #18112A;
        color: #e2e2e2;
        border: 2px solid #8F5CFF;
        border-radius: 10px;
        font-size: 1.09em;
        font-family: 'Roboto', monospace;
    }
    .css-1d391kg, .css-1v0mbdj, .stSidebar {
        background: linear-gradient(135deg, #23235B 0%, #8F5CFF 100%) !important;
        color: #FFD700 !important;
    }
    </style>
    <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700&family=Roboto:wght@400&display=swap" rel="stylesheet">
""", unsafe_allow_html=True)

# --- Sidebar Branding ---
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/992/992700.png", width=60)
st.sidebar.markdown('<div class="banner">🧑‍🔬 <b>PaperPilot</b></div>', unsafe_allow_html=True)
st.sidebar.markdown("**AI-powered scientific research assistant**")
st.sidebar.markdown("---")
st.sidebar.markdown("**Instructions:**\n- Upload or fetch a paper\n- Preview extraction\n- Try AI actions!\n\n---\n**Made by AlgoWarriors**")

# --- Main Banner ---
st.markdown('<div class="banner">🚀 Scientific Research LLM Assistant<br><span style="font-size:1rem;">Accelerate your discoveries with AI-powered reading & writing!</span></div>', unsafe_allow_html=True)

# --- Paper Upload Section ---
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.subheader("1️⃣ Load Paper")

upload_option = st.radio("Choose input method:", ["📤 Upload PDF", "🌐 Fetch from arXiv"])

if 'paper_text' not in st.session_state:
    st.session_state.paper_text = ""
if 'paper_title' not in st.session_state:
    st.session_state.paper_title = ""

def reset_paper():
    st.session_state.paper_text = ""
    st.session_state.paper_title = ""

if upload_option == "📤 Upload PDF":
    uploaded_file = st.file_uploader("Upload a PDF", type="pdf", on_change=reset_paper)
    if uploaded_file:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            tmp_file.write(uploaded_file.read())
            tmp_file_path = tmp_file.name
        try:
            st.session_state.paper_text = extract_text_from_pdf(tmp_file_path)
            st.session_state.paper_title = uploaded_file.name
            st.success(f"PDF '{uploaded_file.name}' uploaded and extracted.")
        except Exception as e:
            st.error(f"Failed to extract text from PDF: {e}")
elif upload_option == "🌐 Fetch from arXiv":
    query = st.text_input("Enter arXiv search query or paper title/ID")
    if st.button("Fetch Paper"):
        with st.spinner("🔄 Fetching from arXiv..."):
            st.progress(0)
            for percent_complete in range(1, 101, 10):
                time.sleep(0.03)
                st.progress(percent_complete)
            try:
                pdf_path, title, paper = fetch_arxiv_pdf(query)
                if pdf_path:
                    st.session_state.paper_text = extract_text_from_pdf(pdf_path)
                    st.session_state.paper_title = title
                    st.success(f"Fetched: {title}")
                else:
                    st.session_state.paper_text = ""
                    st.session_state.paper_title = ""
                    st.error("No paper found for that query!")
            except Exception as e:
                st.session_state.paper_text = ""
                st.session_state.paper_title = ""
                st.error(f"Error fetching or extracting arXiv paper: {e}")
st.markdown('</div>', unsafe_allow_html=True)

# --- Extracted Text Section ---
if st.session_state.paper_text:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("2️⃣ Preview Extracted Text")
    # Font size increased for the paper title (line 54 change)
    st.markdown(
        f"<span style='font-size:1.5em; font-weight:700; color:#FFD700;'>Paper: {st.session_state.paper_title}</span>",
        unsafe_allow_html=True
    )
    st.text_area("Extracted Text (first 800 chars)", st.session_state.paper_text[:800], height=180)
    with st.expander("📖 Show full extracted text"):
        st.write(st.session_state.paper_text)
    st.markdown('</div>', unsafe_allow_html=True)

    chunks = chunk_text(st.session_state.paper_text)

    # --- AI Actions Section ---
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("3️⃣ AI Actions")

    def run_ollama_action(prompt, spinner_message, output_label):
        try:
            with st.spinner(spinner_message):
                output = ask_ollama(prompt)
            st.markdown(f"**{output_label}:**")
            st.markdown(f"<div style='background:#18112A;border-radius:10px;padding:12px;margin-bottom:10px;color:#FFD700;'>{output}</div>", unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Error communicating with Ollama: {e}")

    ai_col1, ai_col2 = st.columns(2)

    with ai_col1:
        st.markdown("##### 🧪 Generate Hypothesis")
        if st.button("Generate Hypothesis"):
            prompt = (
                f"Read this research paper and suggest a novel research hypothesis. "
                f"Paper content:\n{st.session_state.paper_text[:2000]}"
            )
            run_ollama_action(prompt, "✨ Ollama is thinking...", "Hypothesis Suggestion")

        st.markdown("##### 💡 Grant Proposal")
        if st.button("Draft Grant Proposal"):
            prompt = (
                f"Based on this research paper, draft a brief grant proposal. "
                f"Include motivation, objectives, and expected outcomes. "
                f"Paper content:\n{st.session_state.paper_text[:2000]}"
            )
            run_ollama_action(prompt, "💸 Ollama is drafting proposal...", "Grant Proposal Draft")

    with ai_col2:
        st.markdown("##### 📝 Literature Review")
        if st.button("Automate Literature Review"):
            prompt = (
                f"Write a concise literature review based on this paper. "
                f"Focus on research gaps and opportunities. "
                f"Paper content:\n{st.session_state.paper_text[:2000]}"
            )
            run_ollama_action(prompt, "📚 Ollama is generating a literature review...", "Literature Review")

        st.markdown("##### 🔍 Ask About the Paper")
        question = st.text_input("Your question about the paper")
        if st.button("Get Answer") and question.strip():
            prompt = f"Answer this question about the following paper:\nQuestion: {question}\nPaper content:\n{st.session_state.paper_text[:2000]}"
            run_ollama_action(prompt, "🤖 Ollama is answering...", "Answer")

    st.markdown('</div>', unsafe_allow_html=True)
else:
    st.info("Please upload a PDF or fetch a paper from arXiv to enable AI actions.")