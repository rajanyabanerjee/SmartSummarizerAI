# 🧠 SmartSummarizer AI

🚀 **AI-Powered Text & PDF Summarization Web App**
Developed by **Rajanna Banerjee**

---

## 📌 Overview

**SmartSummarizer AI** is a lightweight and efficient web application that generates **concise summaries** and extracts **key insights** from both raw text and PDF documents.

It leverages **Natural Language Processing (NLP)** techniques to help users quickly understand large amounts of content.

---
## 💡 Why I Built This

While working with large notes and PDFs during my coursework, I realized how time-consuming it is to extract key information.  
This project was built to automate that process using NLP techniques and provide quick, meaningful summaries.

## ✨ Features

* 📝 **Text Summarization** – Generate summaries from user input
* 📄 **PDF Summarization** – Upload and summarize PDF files
* 🔍 **Keyword Extraction** – Identify important terms from content
* 📊 **Analysis Metrics** – View compression ratio and text statistics
* ⬇️ **Download Option** – Export summaries as `.txt` files
* ⚡ **Fast Processing** – Uses TextRank algorithm for quick results

---

## 🛠️ Tech Stack

* **Frontend & App Framework:** Streamlit
* **NLP Library:** Sumy (TextRank Algorithm)
* **Machine Learning:** Scikit-learn (Keyword Extraction)
* **PDF Processing:** PyPDF2
* **Language Processing:** NLTK

---

## 📂 Project Structure

```
summarizer-main/
│── app.py
│── requirements.txt
│── README.md
│── venv/
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/smart-summarizer-ai.git
cd smart-summarizer-ai
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Download NLTK Data

```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab')"
```

---

### 5️⃣ Run the App

```bash
streamlit run app.py
```

---

## 🧪 Usage

* Select **Text Mode** → Paste your content → Click *Summarize*
* Select **PDF Mode** → Upload file → Click *Summarize*
* View:

  * Summary
  * Keywords
  * Metrics
* Download results instantly

---

## 📊 Example Output

* ✔ Concise summary of long text
* ✔ Top keywords extracted
* ✔ Compression ratio displayed

---

## 🚀 Future Improvements

* 🤖 Transformer-based summarization (BART / T5)
* 🌐 Multi-language support
* 🎨 Enhanced UI/UX design
* ☁️ Cloud deployment (Streamlit Cloud / Render)

---

## 🎯 Project Highlights (for Resume)

* Built an end-to-end **NLP-based summarization system**
* Integrated **text processing, keyword extraction, and PDF parsing**
* Designed an interactive UI using **Streamlit**
* Implemented **TextRank algorithm** for efficient summarization

---

## 🙌 Acknowledgements

* Sumy NLP Library
* NLTK
* Streamlit

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!
