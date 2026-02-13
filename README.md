📄 ResumeForge AI — RAG-Powered Resume Analyzer

ResumeForge AI is an AI-powered resume analysis system built using FastAPI + Streamlit + Sentence Transformers + RAG pipeline.
It allows users to upload resumes and perform intelligent resume Q&A, ATS score analysis, and interview question generation using LLM-based reasoning over resume content.

This project demonstrates practical implementation of:

Retrieval Augmented Generation (RAG)

Vector embeddings

Semantic search

Resume parsing

LLM prompt engineering

API + Frontend integration

🚀 Features
✅ Resume Upload & Indexing

Upload PDF or DOCX resumes

Automatic text extraction

Smart chunking with overlap

SentenceTransformer embeddings

Vector storage for semantic search

💬 Resume Question Answering (RAG QA)

Ask natural language questions about resume

Semantic retrieval of relevant chunks

LLM answers strictly from resume context

Chat-style interface with memory

📊 ATS Score Checker

Job-role based ATS match evaluation

Skill gap detection

Missing keyword identification

Resume improvement suggestions

🎯 Interview Question Generator

Role-specific interview questions

AI-generated sample answers

Based on candidate resume + target role

🎨 Streamlit Frontend

Multi-page UI

Chat interface

ATS analysis viewer

Interview QA viewer

Styled layout & responsive components

🧠 Architecture Overview
Resume Upload
   ↓
Text Extraction (PDF/DOCX)
   ↓
Chunking + Overlap
   ↓
SentenceTransformer Embeddings
   ↓
Vector Store (NumPy similarity)
   ↓
Top-K Semantic Retrieval
   ↓
LLM Prompt with Context
   ↓
AI Response


This is a classic RAG pipeline implementation.

🛠️ Tech Stack
Backend

FastAPI

Python

SentenceTransformers

NumPy

Pydantic

PDF/DOCX parsers

Requests

Frontend

Streamlit

Chat UI components

Session state handling

AI / NLP

Embedding model (SentenceTransformer)

LLM via API

Prompt-based reasoning

Semantic similarity search

📁 Project Structure
resume_ai/
│
├── main.py
├── routes.py
├── models.py
├── config.py
│
├── services/
│   ├── resume_parser.py
│   ├── analyzer.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── llm_service.py
│
├── uploads/
├── app.py              ← Streamlit frontend
├── requirements.txt
└── README.md

⚙️ Installation
1️⃣ Clone Repo
git clone <your-repo-url>
cd resume_ai

2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate     # Windows
source venv/bin/activate  # Mac/Linux

3️⃣ Install Dependencies
pip install -r requirements.txt

🔑 Environment Setup

Add your LLM API key inside:

services/llm_service.py


or config file (depending on your setup).

▶️ Run Backend Server
uvicorn main:app --reload


Backend will run at:

http://127.0.0.1:8000


Test:

http://127.0.0.1:8000/docs


Swagger UI will open.

🖥️ Run Frontend (Streamlit)

Open new terminal:

streamlit run app.py


App opens at:

http://localhost:8501

📌 How To Use
Step 1 — Upload Resume

Open Streamlit app

Go to Upload Resume

Upload PDF/DOCX

Resume is indexed into vector store

Step 2 — Ask Resume Questions

Example:

What are my technical skills?
What projects are listed?
What tools do I know?


Uses RAG pipeline for contextual answers.

Step 3 — ATS Score Check

Enter job role:

Data Scientist
Backend Developer
AI Engineer
QA Engineer


Returns:

ATS score

Missing skills

Improvements

Step 4 — Interview Question Generator

Enter role → generates:

5 role-based interview questions

Sample answers

Resume-aligned

🧪 Example API Calls
Upload Resume
POST /upload


Form file upload

Ask Question
POST /ask
{
  "question": "What are my skills?"
}

ATS Score
POST /ats-score
{
  "job_role": "Data Scientist"
}

Interview QA
POST /interview-qa
{
  "job_role": "ML Engineer"
}

🎥 Demo Video Flow (Suggested)

For LinkedIn / Portfolio demo:

Start backend

Start Streamlit

Upload resume

Ask question

Show answer

ATS score check

Interview QA generation

Show chat UI

Show RAG explanation briefly

📚 Learning Concepts Demonstrated

RAG pipeline

Vector similarity search

Resume parsing

Prompt engineering

API design

Frontend-backend integration

Embedding models

Chunking strategy

Session state handling

Chat UI logic

🔮 Possible Future Improvements

Persistent vector database (FAISS / Chroma)

User authentication

Resume rewriting

JD vs Resume comparison

Skill extraction graphs

Deployment on cloud

Multi-resume comparison

Export ATS report as PDF

👩‍💻 Author

Aqsa Noor
AI & Software Learning Enthusiast
Projects focused on AI + RAG + Resume Intelligence Systems