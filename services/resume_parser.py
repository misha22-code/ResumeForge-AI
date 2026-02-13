from pypdf import PdfReader
from docx import Document

def read_pdf(path):
    reader = PdfReader(path)
    return "\n".join([p.extract_text() or "" for p in reader.pages])

def read_docx(path):
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs])
