import chromadb 
from load_pdf import read_pdf,chunk_text

client = chromadb.PersistentClient(path="db")
collection = client.get_or_create_collection("docs")

text = read_pdf("test.pdf")
chunks = chunk_text(text)

ids = [f"chunk-{i}" for i in range(len(chunks))]

collection.upsert(documents=chunks, ids=ids)

results = collection.query(query_texts=["WHat is an embedding"],n_results=2)
print(results)