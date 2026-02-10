from pinecone import Pinecone
from langchain_pinecone import PineconeVectorStore
from langchain_community.embeddings import HuggingFaceEmbeddings
import os

class VectorStoreService:
    def __init__(self):
        # Using HuggingFace for FREE embeddings (no OpenAI cost)
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
        self.index_name = "resume-index"

    def get_matching_skills(self, job_description):
        """Finds relevant sections of your resume based on the job description."""
        vectorstore = PineconeVectorStore(
            index_name=self.index_name, 
            embedding=self.embeddings,
            pinecone_api_key=os.getenv("PINECONE_API_KEY")
        )
        
        # Search for top 2 matching 'experience fragments'
        docs = vectorstore.similarity_search(job_description, k=2)
        return " ".join([d.page_content for d in docs])