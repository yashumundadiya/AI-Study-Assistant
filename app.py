import os
import streamlit as st
from pypdf import PdfReader
from google import genai

st.set_page_config(page_title="AI Study Assistant", page_icon="📚", layout="wide")

st.title("📚 AI Study Assistant")
st.caption("Upload your study material, ask questions, create summaries and practise with quizzes.")

def get_api_key():
    try:
        return st.secrets.get("GEMINI_API_KEY", "") or os.getenv("GEMINI_API_KEY", "")
    except Exception:
        return os.getenv("GEMINI_API_KEY", "")

def extract_pdf_text(uploaded_file):
    reader = PdfReader(uploaded_file)
    pages = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            pages.append(f"[Page {page_number}]\n{text}")
    return "\n\n".join(pages)

def ask_gemini(prompt, document_text, api_key):
    client = genai.Client(api_key=api_key)
    model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
    # Keep the prompt bounded so very large PDFs do not overwhelm the request.
    context = document_text[:80000]
    response = client.models.generate_content(
        model=model,
        contents=f"""You are a friendly, accurate study assistant.
Use the student's uploaded study material as the main source.
If the answer is not present in the material, clearly say so and then provide a general explanation if useful.
Explain in clear, beginner-friendly language.

STUDY MATERIAL:
{context}

STUDENT REQUEST:
{prompt}
"""
    )
    return response.text or "The AI returned an empty response. Please try again."
    client = genai.Client(api_key=api_key)
   model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
    # Keep the prompt bounded so very large PDFs do not overwhelm the request.
    context = document_text[:80000]
    response = client.models.generate_content(
        model=model,
        contents=f"""You are a friendly, accurate study assistant.
Use the student's uploaded study material as the main source.
If the answer is not present in the material, clearly say so and then provide a general explanation if useful.
Explain in clear, beginner-friendly language.

STUDY MATERIAL:
{context}

STUDENT REQUEST:
{prompt}
"""
    )
    return response.text or "The AI returned an empty response. Please try again."

with st.sidebar:
    st.header("⚙️ Settings")
    st.write("Add your Gemini API key to enable AI features.")
    st.caption("Get a key from Google AI Studio, then add it to `.streamlit/secrets.toml` or your environment.")
    st.info("Your PDF is processed by this app and its text is sent to the Gemini API when you ask a question.")

api_key = get_api_key()
uploaded_file = st.file_uploader("Upload your notes (PDF)", type=["pdf"])

if "document_text" not in st.session_state:
    st.session_state.document_text = ""
if "document_name" not in st.session_state:
    st.session_state.document_name = ""

if uploaded_file:
    try:
        extracted = extract_pdf_text(uploaded_file)
        if not extracted.strip():
            st.error("No selectable text was found. This may be a scanned PDF; OCR is not included yet.")
        else:
            st.session_state.document_text = extracted
            st.session_state.document_name = uploaded_file.name
            st.success(f"Loaded {uploaded_file.name} — {len(extracted):,} characters extracted.")
    except Exception as error:
        st.error(f"Could not read this PDF: {error}")

if st.session_state.document_text:
    st.subheader(f"📄 Current document: {st.session_state.document_name}")
    with st.expander("Preview extracted text"):
        st.text(st.session_state.document_text[:5000])

    if not api_key:
        st.warning("AI features are not enabled yet. Add your Gemini API key to continue.")
    else:
        tab_chat, tab_summary, tab_quiz = st.tabs(["💬 Ask questions", "📝 Summarise", "🧠 Generate quiz"])

        with tab_chat:
            question = st.text_area("What would you like to know?", placeholder="Explain the main concepts in Unit 1...")
            if st.button("Ask AI", type="primary", key="ask") and question.strip():
                with st.spinner("Reading your notes and preparing an answer..."):
                    try:
                        st.markdown(ask_gemini(question, st.session_state.document_text, api_key))
                    except Exception as error:
                        st.error(f"AI request failed: {error}")

        with tab_summary:
            summary_style = st.selectbox("Summary style", ["Simple explanation", "Exam-ready notes", "Short revision points"])
            if st.button("Create summary", type="primary"):
                prompt = f"Create {summary_style.lower()} from this study material. Use clear headings and important points."
                with st.spinner("Creating your summary..."):
                    try:
                        st.markdown(ask_gemini(prompt, st.session_state.document_text, api_key))
                    except Exception as error:
                        st.error(f"AI request failed: {error}")

        with tab_quiz:
            number = st.selectbox("Number of questions", [5, 10, 15, 20])
            level = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"])
            if st.button("Generate quiz", type="primary"):
                prompt = (
                    f"Create {number} {level.lower()} multiple-choice questions from the material. "
                    "For each question provide four options (A-D), the correct answer, and a brief explanation. "
                    "Put the answer key after all questions."
                )
                with st.spinner("Preparing your quiz..."):
                    try:
                        st.markdown(ask_gemini(prompt, st.session_state.document_text, api_key))
                    except Exception as error:
                        st.error(f"AI request failed: {error}")
else:
    st.info("👆 Upload a PDF to get started.")
    st.markdown("""
    **What you can do:**
    - Ask questions about your notes
    - Generate easy-to-understand summaries
    - Create multiple-choice practice quizzes
    """)
