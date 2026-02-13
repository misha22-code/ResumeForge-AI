from sentence_transformers import SentenceTransformer
from config import EMBED_MODEL
import numpy as np

model = SentenceTransformer(EMBED_MODEL)


def embed_texts(texts):
    return model.encode(texts, normalize_embeddings=True)


def embed_query(text):
    return model.encode([text], normalize_embeddings=True)[0]
