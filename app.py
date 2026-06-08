try:
    __import__("pysqlite3")
    import sys
    sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")
except ImportError:
    pass


import streamlit as st
import chromadb

from load_pdf import read_pdf, chunk_text
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

claude = Anthropic()
chroma = chromadb.PersistentClient(path="db")
collection = chroma.get_or_create_collection("docs")

st.title("Hỏi đáp tài liệu PDF")

uploaded = st.file_uploader("tải liệu tải lên PDF", type="pdf")

if uploaded:
    text = read_pdf(uploaded)
    chunks= chunk_text(text)
    ids = [f"chunk-{i}" for i in range(len(chunks))]
    collection.upsert(documents=chunks,ids=ids)
    st.success(f"Đã index {len(chunks)} đoạn")
    

question = st.chat_input("Hỏi về tài liệu...")

if question:
    st.chat_message("user").write(question)
    result = collection.query(query_texts=[question],n_results=3)
    chunks = result["documents"][0]
    context = ""
    for n, doc in enumerate(chunks,1):
        context += f"[{n}] {doc}\n\n"
    prompt = f"Chỉ dựa vào context dưới đây để trả lời. Nếu context không có thông tin, nói không biết. Trích số đoạn đã dùng.\n\nContext:\n{context}\n\nCâu hỏi: {question}" 
    response = claude.messages.create(model="claude-haiku-4-5-20251001", max_tokens=1000, messages=[{"role":"user","content": prompt}])
    answer = response.content[0].text
    st.chat_message("assistant").write(answer)
    
    with st.expander("Xem nguồn"):
        for n, doc in enumerate(chunks, 1):
            st.markdown(f"**[{n}]** {doc}")