import chromadb
from pypdf import PdfReader
from config import client, EMBED_MODEL

store = chromadb.PersistentClient(path="chroma_db").get_or_create_collection("docs")

def embed(texts):
    res = client().embeddings.create(model=EMBED_MODEL, input=texts)
    return [d.embedding for d in res.data]

def add_document(file):
    if file.name.lower().endswith(".pdf"):
        text = "\n".join(p.extract_text() or "" for p in PdfReader(file).pages)
    else:
        text = file.getvalue().decode("utf-8", errors="ignore")
    chunks = [text[i:i + 1000] for i in range(0, len(text), 850) if text[i:i + 1000].strip()]
    if not chunks:
        raise ValueError("No readable text found (scanned PDF?).")
    vectors = []
    for i in range(0, len(chunks), 100):
        vectors += embed(chunks[i:i + 100])
    delete_document(file.name)
    store.add(ids=[f"{file.name}-{i}" for i in range(len(chunks))], documents=chunks,
              embeddings=vectors, metadatas=[{"source": file.name}] * len(chunks))
    return len(chunks)

def search(question):
    if store.count() == 0:
        return "No company documents are available."
    res = store.query(query_embeddings=embed([question]), n_results=4)
    return "\n---\n".join(f"[{m['source']}] {d}" for d, m in
                          zip(res["documents"][0], res["metadatas"][0]))

def list_documents():
    return sorted({m["source"] for m in store.get()["metadatas"]})

def delete_document(name):
    store.delete(where={"source": name})