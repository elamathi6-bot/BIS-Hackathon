def retrieve(query, model, index, chunks):
    q_emb = model.encode([query])
    D, I = index.search(q_emb, 10)
    return [chunks[i] for i in I[0]]