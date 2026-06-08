# Document Q&A Chatbot (RAG)

Tóm tắt truy vấn nội dung ở 1 file pdf bằng AI- deploy file . chuyển nội dung đó thành Tiếng VIệt.bản tóm tắt ở dem.gif

# Tính Năng 

- đọc file tư đọng (bằng pypdf)
- Tóm tắt bằng Cladue(streaming - chữ hiện dần)
- chuyển mọi nội dung thành Tiếng Việt
- có thể check nội dung tóm tắt bằng file gốc

## Tech Stack

Python · Anthropic API (Claude Haiku) · yt-dlp · Streamlit

# Cách chạy

* Tạo và kichs hoạt virtual environment
* Cài thư viện
* Tạo file `.env` từ `.env.example`, điền `ANTHROPIC_API_KEY` của bạn.
* chạy app:

# Giới hạn

- Chỉ có thể đọc được file pdf
- file tối đá 200mb
