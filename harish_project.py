import streamlit as st
from transformers import pipeline
import PyPDF2
import docx

@st.cache_resource
def load_model():
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    return summarizer

summarizer = load_model()

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def extract_text_from_docx(file):
    doc = docx.Document(file)
    return "\n".join([p.text for p in doc.paragraphs])

st.set_page_config(page_title="HARISH PROJECT", layout="centered")

# Display logo above title
st.image("logo.png", width=250)

st.markdown("<h1 style='text-align:center; color:#1F618D;'>🧠 HARISH PROJECT</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#5D6D7E;'>An NLP-powered Text Summarizer built using Python & Transformers ⚡</p>", unsafe_allow_html=True)

uploaded_file = st.file_uploader("📄 Upload a file (.txt, .pdf, .docx):", type=["txt", "pdf", "docx"])
text_input = st.text_area("💬 Or paste text here:", height=200)

text = ""
if uploaded_file is not None:
    file_type = uploaded_file.name.split('.')[-1].lower()

    if file_type == "pdf":
        text = extract_text_from_pdf(uploaded_file)
    elif file_type == "docx":
        text = extract_text_from_docx(uploaded_file)
    elif file_type == "txt":
        text = uploaded_file.read().decode("utf-8")
    else:
        st.error("❌ Unsupported file type.")

    st.success("✅ File uploaded and text extracted successfully!")

elif text_input.strip():
    text = text_input.strip()

with st.expander("⚙️ Advanced Settings"):
    max_len = st.slider("Maximum summary length:", 50, 500, 150)
    min_len = st.slider("Minimum summary length:", 10, 200, 50)

if st.button("🚀 Generate Summary"):
    if len(text) < 50:
        st.warning("⚠️ Please provide at least a few sentences of text.")
    else:
        with st.spinner("🤖 Summarizing... Please wait ⏳"):
            summary = summarizer(
                text,
                max_length=max_len,
                min_length=min_len,
                do_sample=False
            )[0]['summary_text']

        st.balloons()
        st.subheader("📝 Summary Result")
        st.success(summary)

        st.download_button(
            label="💾 Download Summary",
            data=summary,
            file_name="harish_summary.txt",
            mime="text/plain"
        )

st.markdown("---")
st.markdown("<p style='text-align:center; color:gray;'>Made with ❤️ by Harish | Powered by NLP & Streamlit | © 2025</p>", unsafe_allow_html=True)
