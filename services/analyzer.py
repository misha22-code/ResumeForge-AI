def chunk_text(text, size=600, overlap=120):
    text = text.strip()

    if not text:
        return []

    chunks = []
    i = 0

    while i < len(text):
        chunks.append(text[i:i+size])
        i += size - overlap

    return chunks
