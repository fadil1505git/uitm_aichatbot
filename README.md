# 🤖 UiTM FAQ Chatbot (Dockerized)

Chatbot rasmi UiTM menggunakan **Qwen via Ollama**, menjawab soalan berdasarkan:
- Website: [https://mysiswa.uitm.edu.my/soalan-lazim](https://mysiswa.uitm.edu.my/soalan-lazim)
- PDF Tempatan (`faq.pdf`)

### 🚀 Ciri
- Jawapan pantas (<2 saat)
- Tiada halusinasi (hanya daripada sumber)
- Boleh berjalan secara offline
- Mudah dideploi di VM

### 🛠️ Cara Gunakan

1. Simpan PDF FAQ sebagai `faq.pdf` dalam folder ini.
2. Build dan jalankan:
   ```bash
   docker-compose up --build
