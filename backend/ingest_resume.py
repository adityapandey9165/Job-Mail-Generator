import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore

load_dotenv()

def ingest_my_resume(file_path):
    # 1. Load your PDF
    loader = PyPDFLoader(file_path)
    data = loader.load()

    # 2. Split into chunks (Interview tip: Mention "Overlapping chunks" for context)
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = text_splitter.split_documents(data)

    # 3. Embed and Upload (Using FREE HuggingFace model)
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    PineconeVectorStore.from_documents(
        docs, 
        embeddings, 
        index_name="resume-index",
        pinecone_api_key=os.getenv("PINECONE_API_KEY")
    )
    print("✅ Resume uploaded to Pinecone!")

if __name__ == "__main__":
    ingest_my_resume("my_resume.pdf") # Put your PDF in the backend folder