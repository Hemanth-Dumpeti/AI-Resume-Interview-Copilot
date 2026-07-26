# 🤖 AI Resume & Interview Copilot

> An AI-powered Resume Analyzer that evaluates ATS compatibility, provides personalized resume improvements, generates interview questions, and creates downloadable professional reports using Large Language Models.

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit)
![Groq](https://img.shields.io/badge/Groq-LLM-orange?style=for-the-badge)
![LangChain](https://img.shields.io/badge/LangChain-AI-green?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)

---

## 📌 Overview

AI Resume & Interview Copilot is an intelligent career assistant designed to help job seekers optimize their resumes and prepare for technical interviews.

The application analyzes uploaded resumes against a Job Description using AI, calculates an ATS compatibility score, identifies missing skills, suggests improvements, generates interview questions, and allows users to download a professional ATS report.

This project demonstrates practical applications of **Generative AI**, **LLMs**, **Prompt Engineering**, **Document Processing**, and **Retrieval-Augmented Generation (RAG)** concepts.

---

## ✨ Features

- 📄 Upload Resume (PDF)
- 📖 Automatic Resume Text Extraction
- 🎯 AI-Based ATS Score Analysis
- 💪 Resume Strength Identification
- ⚠️ Missing Skills Detection
- 📝 Personalized Resume Improvement Suggestions
- 🎤 AI-Generated Interview Questions
- 📥 Download Professional ATS Report (PDF)
- 🤖 Powered by Groq Llama 3.3
- 🎨 Clean and Interactive Streamlit Dashboard

---

## 🛠️ Tech Stack

### Programming Language
- Python 3.12

### Frontend
- Streamlit

### AI & LLM
- Groq API
- Llama 3.3 70B
- LangChain

### Document Processing
- PyPDF

### PDF Generation
- ReportLab

### Machine Learning / NLP
- HuggingFace Sentence Transformers
- FAISS Vector Database (RAG)

### Other Libraries
- NumPy
- Pandas
- Python Dotenv

---

# 📂 Project Structure

```text
AI-Resume-Copilot/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── uploads/
│
├── src/
│   ├── ats_engine.py
│   ├── llm.py
│   ├── parser.py
│   ├── pdf_reader.py
│   ├── rag.py
│   ├── report.py
│   └── prompts.py
│
└── screenshots/
```

---

# 🚀 Installation

## Clone the Repository

```bash
git clone https://github.com/yourusername/AI-Resume-Copilot.git

cd AI-Resume-Copilot
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a **.env** file in the root directory.

```env
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

---

## Run the Application

```bash
streamlit run app.py
```

---

# 🖥️ Application Workflow

```text
Upload Resume
        │
        ▼
Extract PDF Text
        │
        ▼
AI ATS Analysis
        │
        ▼
ATS Score
        │
        ├──────────────► Strengths
        │
        ├──────────────► Missing Skills
        │
        ├──────────────► Resume Improvements
        │
        ├──────────────► Interview Questions
        │
        ▼
Download ATS Report
```

---

# 📊 Future Improvements

- Resume Chat using RAG
- Multiple Resume Comparison
- Resume Keyword Optimization
- Cover Letter Generator
- LinkedIn Profile Analyzer
- Resume Version History
- Multi-language Support
- Deployment on Streamlit Cloud

---

# 💡 Learning Outcomes

This project helped strengthen my understanding of:

- Large Language Models (LLMs)
- Prompt Engineering
- Resume Parsing
- ATS Optimization
- PDF Processing
- Streamlit Application Development
- LangChain Framework
- Retrieval-Augmented Generation (RAG)
- AI-powered Career Assistance

---

# 📸 Screenshots

> Add screenshots of the application here.

Example:

```
screenshots/
│
├── home.png
├── ats_score.png
├── interview_questions.png
└── report_download.png
```

---

# 🤝 Contributing

Contributions, suggestions, and feature requests are always welcome.

Feel free to fork this repository and submit a pull request.

---

# 👨‍💻 Author

**Hemanth Dumpeti**

Computer Science Engineering Student

Passionate about Artificial Intelligence, Machine Learning, Python Development, and Generative AI.

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

It motivates me to continue building AI-powered applications.

---

## 📜 License

This project is licensed under the MIT License.
