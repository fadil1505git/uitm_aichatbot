from langchain_community.document_loaders import PyPDFLoader

def load_pdf_faq(pdf_path="/app/faq.pdf"):
    try:
        loader = PyPDFLoader(pdf_path)
        pages = loader.load()
        return pages
    except Exception as e:
        print(f"⚠️ PDF not found or error: {e}")
        return []
