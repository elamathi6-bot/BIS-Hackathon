from src.pdf_parser import extract_text
from src.preprocess import clean_text
from src.embed import model
from src.indexer import build_index

import faiss
import pickle

# Step 1: Read PDF
text = extract_text("data/BIS.pdf")

# Step 2: Clean
cleaned = clean_text(text)

# Step 3: Split into chunks (basic version)
import re

raw_chunks = re.split(r'(IS\s\d+[^I]*)', cleaned)

chunks = []
for i in range(1, len(raw_chunks), 2):
    chunk = raw_chunks[i]
    if i+1 < len(raw_chunks):
        chunk += raw_chunks[i+1]

    if len(chunk) > 100:
        chunks.append(chunk.strip())

# Step 4: Embeddings
embeddings = model.encode(chunks)

# Step 5: Build index
index = build_index(embeddings)

# Step 6: Save
with open("data/chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)

faiss.write_index(index, "data/index.faiss")

print("Data built successfully!")