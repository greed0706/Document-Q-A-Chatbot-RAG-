from pypdf import PdfReader

def read_pdf(path) :
    full_text = ""
    reader = PdfReader(path)
    page = reader.pages
    for i in page :
        full_text += i.extract_text() or ""
    return full_text
    
def chunk_text(text,size=1000,overlap=200) :
    chunk = []
    for i in range(0,len(text),size-overlap):
        x = text[i: i+size]
        chunk.append(x)
    return chunk
    
if __name__== "__main__" :
    text = read_pdf("test.pdf")
    chunks = chunk_text(text)
    