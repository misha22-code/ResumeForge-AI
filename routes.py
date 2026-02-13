from fastapi import APIRouter, UploadFile, File, HTTPException
import os

from config import UPLOAD_DIR, TOP_K
from models import AskRequest, ATSRequest, QARequest

from services.resume_parser import read_pdf, read_docx
from services.analyzer import chunk_text
from services.embeddings import embed_texts, embed_query
from services.vector_store import add, search
from services.llm_service import ask_llm

router = APIRouter()


@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):

    os.makedirs(UPLOAD_DIR, exist_ok=True)
    path = os.path.join(UPLOAD_DIR, file.filename)

    with open(path, "wb") as f:
        f.write(await file.read())

    if file.filename.lower().endswith(".pdf"):
        text = read_pdf(path)
    elif file.filename.lower().endswith(".docx"):
        text = read_docx(path)
    else:
        raise HTTPException(400, "Only PDF/DOCX allowed")

    chunks = chunk_text(text)
    vecs = embed_texts(chunks)

    add(vecs, chunks)

    return {
        "message": "Resume indexed",
        "chunks": len(chunks)
    }




@router.post("/ask")
def ask(req: AskRequest):

    q_vec = embed_query(req.question)
    chunks = search(q_vec, k=TOP_K)

    if not chunks:
        return {"answer": "Upload resume first"}

    context = "\n".join(chunks)

    prompt = f"""
Answer using ONLY resume context.

Resume:
{context}

Question:
{req.question}
"""

    answer = ask_llm(prompt)

    return {
        "answer": answer,
        "sources": chunks
    }




@router.get("/summary")
def summary():

    chunks = search(embed_query("summary"), k=TOP_K)

    if not chunks:
        return {"error": "Upload resume first"}

    context = "\n".join(chunks)

    prompt = f"Write professional resume summary:\n{context}"

    return {"summary": ask_llm(prompt)}




@router.post("/ats-score")
def ats(req: ATSRequest):

    q_vec = embed_query(req.job_role)
    chunks = search(q_vec, k=TOP_K)

    if not chunks:
        return {"error": "Upload resume first"}

    context = "\n".join(chunks)

    prompt = f"""
Evaluate ATS match score (0-100).
List missing skills.
Give improvements.

Resume:
{context}

Role:
{req.job_role}
"""

    return {"analysis": ask_llm(prompt)}




@router.post("/interview-qa")
def interview(req: QARequest):

    q_vec = embed_query(req.job_role)
    chunks = search(q_vec, k=TOP_K)

    if not chunks:
        return {"error": "Upload resume first"}

    context = "\n".join(chunks)

    prompt = f"""
Generate 5 interview questions + sample answers.

Resume:
{context}

Role:
{req.job_role}
"""

    return {"qa": ask_llm(prompt)}
