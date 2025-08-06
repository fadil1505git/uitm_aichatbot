from langchain.prompts import PromptTemplate
from langchain_community.llms import Ollama

# Use lightweight Qwen2 model
llm = Ollama(model="qwen2:7b-instruct-q4_K_M", temperature=0.1)

prompt_template = """
Anda adalah chatbot rasmi untuk pelajar UiTM. Jawab soalan berdasarkan konteks sahaja.
Jika maklumat tidak tersedia, jawab: "Maaf, maklumat tidak tersedia."

Konteks:
{context}

Soalan: {question}
Jawapan dalam Bahasa Melayu:
"""

PROMPT = PromptTemplate(template=prompt_template, input_variables=["context", "question"])

def get_answer(question, vectorstore):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 2})
    docs = retriever.get_relevant_documents(question)
    context = "\\n\\n".join([d.page_content for d in docs])
    chain = PROMPT | llm
    return chain.invoke({"context": context, "question": question})
