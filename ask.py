import chromadb
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic()

chroma = chromadb.PersistentClient(path="db")
collection = chroma.get_collection("docs")

def ask(question) :
    result = collection.query(query_texts=[question],n_results=3)
    chunks = result["documents"][0]
    context = ""
    for n,doc in enumerate(chunks,1):
        context += f"[{n}] {doc}\n\n"
    prompt = f"Chỉ dựa vào context dưới đây để trả lời. Nếu context không có thông tin, nói không biết. Trích số đoạn đã dùng.\n\nContext:\n{context}\n\nCâu hỏi: {question}"   
    response =  client.messages.create(model="claude-haiku-4-5-20251001",max_tokens=1000, messages=[{"role":"user","content": prompt}]) 
    answer = response.content[0].text
    print(answer)


if __name__ == "__main__" :
    ask("đi ngủ thì ngủ ở đau") 