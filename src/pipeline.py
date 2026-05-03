import pickle
import faiss
from src.retrieve import retrieve
from src.embed import model

# Load FAISS index
index = faiss.read_index("data/index.faiss")

# Load chunks
with open("data/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

def recommend(query):
    results = retrieve(query, model, index, chunks)

    query_lower = query.lower()
    filtered = []

    for r in results:
        if any(word in r.lower() for word in query_lower.split()):
            filtered.append(r)

    if len(filtered) < 3:
        filtered = results

    standards = []
    for r in filtered:
        std = r.split("\n")[0]

        if std.startswith("IS") and std not in standards:
            standards.append(std)

    return standards[:5]