import streamlit as st
from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import CountVectorizer
from sumy.summarizers.text_rank import TextRankSummarizer
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
st.set_page_config(page_title="SmartSummarizer AI🎯", layout="wide")
st.markdown("Developed by Rajanna Banerjee 🚀")
st.markdown(
    "An AI-powered application that generates concise summaries and extracts key insights from text and PDF documents."
)
# -------- FUNCTIONS -------- #

def text_summary(text):
    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer = TextRankSummarizer()
    summary = summarizer(parser.document, 3)
    return " ".join(str(sentence) for sentence in summary)

def extract_text_from_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def extract_keywords(text, num_keywords=5):
    vectorizer = CountVectorizer(stop_words='english')
    X = vectorizer.fit_transform([text])
    words = vectorizer.get_feature_names_out()
    counts = X.toarray().sum(axis=0)
    word_freq = dict(zip(words, counts))
    sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
    return [w[0] for w in sorted_words[:num_keywords]]

# -------- SIDEBAR -------- #

st.sidebar.title("Settings")
choice = st.sidebar.radio("Select Mode", ["Text", "PDF"])

# -------- TEXT MODE -------- #

if choice == "Text":
    st.title("SmartSummarizer AI 🎯")

    input_text = st.text_area("Enter your text here", height=250)

    if st.button("Summarize Text"):
        if input_text.strip() == "":
            st.warning("Please enter some text")
        else:
            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Original Text")
                st.info(input_text)

            with col2:
                st.subheader("✨ Generated Summary")
                summary = text_summary(input_text)
                st.success(summary)

            st.subheader("🔑 Keywords")
            keywords = extract_keywords(input_text)
            st.write(", ".join(keywords))

            st.subheader("📊 Metrics")
            st.write(f"Original Length: {len(input_text)}")
            st.write(f"Summary Length: {len(summary)}")
            st.write(f"Compression Ratio: {len(summary)/len(input_text):.2f}")

            st.download_button("Download Summary", summary, file_name="summary.txt")

# -------- PDF MODE -------- #

elif choice == "PDF":
    st.title("📄 PDF Summarizer")

    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

    if uploaded_file is not None:
        text = extract_text_from_pdf(uploaded_file)

        if st.button("Summarize PDF"):
            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Extracted Text")
                st.info(text[:2000])

            with col2:
                st.subheader("✨ Generated Summary")
                summary = text_summary(text)
                st.success(summary)

            st.subheader("🔑 Keywords")
            keywords = extract_keywords(text)
            st.write(", ".join(keywords))

            st.subheader("📊 Metrics")
            st.write(f"Original Length: {len(text)}")
            st.write(f"Summary Length: {len(summary)}")
            st.write(f"Compression Ratio: {len(summary)/len(text):.2f}")

            st.download_button("Download Summary", summary, file_name="pdf_summary.txt")


            st.markdown("---")
st.markdown("© 2026 Rajanna Banerjee | AI Project")