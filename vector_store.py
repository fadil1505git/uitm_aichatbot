from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter

def create_vector_db(documents, db_path="/app/data/chroma_db"):
    embedding = OllamaEmbeddings(model="qwen2")
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    split_docs = splitter.split_documents(documents)

    print(f"📊 Creating vector DB with {len(split_docs)} chunks...")
    vectorstore = Chroma.from_documents(
        documents=split_docs,
        embedding=embedding,
        persist_directory=db_path
    )
    vectorstore.persist()  # Save to disk
    print("✅ Vector database saved.")
    return vectorstore
