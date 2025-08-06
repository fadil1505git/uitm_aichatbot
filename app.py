from crawler import crawl_faq
from pdf_loader import load_pdf_faq
from vector_store import create_vector_db
import os
import time
import requests

def wait_for_ollama(timeout=120):
    start = time.time()
    while time.time() - start < timeout:
        try:
            if requests.get("http://localhost:11434/").ok:
                print("✅ Ollama is ready!")
                return True
        except:
            time.sleep(2)
    raise Exception("❌ Ollama not available after timeout.")

def initialize_knowledge_base(pdf_path="/app/faq.pdf"):
    print("🔧 Waiting for Ollama...")
    wait_for_ollama()

    print("🌐 Crawling https://mysiswa.uitm.edu.my/soalan-lazim...")
    docs = crawl_faq()

    if os.path.exists(pdf_path):
        print(f"📄 Loading PDF: {pdf_path}")
        docs += load_pdf_faq(pdf_path)
    else:
        print(f"⚠️  PDF '{pdf_path}' not found. Using web content only.")

    if not docs:
        raise ValueError("❌ No documents loaded. Check network and file.")

    print(f"✅ Loaded {len(docs)} documents. Building vector database...")
    db = create_vector_db(docs)
    print("🚀 Knowledge base built and saved at /app/data/chroma_db")
    return db

if __name__ == "__main__":
    try:
        db = initialize_knowledge_base()
        # Touch a flag file so Streamlit knows we're ready
        open("/app/data/db_ready.flag", "w").close()
    except Exception as e:
        print(f"❌ Initialization failed: {e}")
        exit(1)
