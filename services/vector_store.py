import numpy as np
import pickle
import os

STORE_PATH = "data/vector_store.pkl"

docs = []
vecs = []


def add(vectors, chunks):
    for v, c in zip(vectors, chunks):
        vecs.append(np.array(v))
        docs.append(c)

    save_store()


def search(q_vec, k=4):
    if not vecs:
        return []

    q_vec = np.array(q_vec)

    sims = [np.dot(q_vec, v) for v in vecs]
    idx = np.argsort(sims)[-k:][::-1]

    return [docs[i] for i in idx]


def save_store():
    os.makedirs("data", exist_ok=True)
    with open(STORE_PATH, "wb") as f:
        pickle.dump((docs, vecs), f)


def load_store():
    global docs, vecs

    if os.path.exists(STORE_PATH):
        with open(STORE_PATH, "rb") as f:
            docs, vecs = pickle.load(f)



load_store()
