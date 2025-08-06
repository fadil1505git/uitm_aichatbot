import requests
from bs4 import BeautifulSoup
from langchain.docstore.document import Document

def crawl_faq():
    url = "https://mysiswa.uitm.edu.my/soalan-lazim"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except Exception as e:
        print(f"❌ Failed to crawl website: {e}")
        return []

    soup = BeautifulSoup(response.text, 'html.parser')
    faq_items = soup.select('.panel.panel-default') or soup.select('.faq-item')

    docs = []
    for item in faq_items:
        question_elem = item.select_one('.panel-title a') or item.select_one('h3')
        answer_elem = item.select_one('.panel-body') or item.select_one('.answer')

        if question_elem and answer_elem:
            question = question_elem.get_text(strip=True)
            answer = answer_elem.get_text(strip=True)
            full_text = f"Pertanyaan: {question}\\nJawapan: {answer}"
            docs.append(Document(page_content=full_text, metadata={"source": url}))
    return docs
