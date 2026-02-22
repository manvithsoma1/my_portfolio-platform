import chromadb
from chromadb.config import Settings
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class AIService:
    def __init__(self):
        persist_path = os.getenv("CHROMA_PERSISTENCE", "./chroma_data")
        self.chroma_client = chromadb.PersistentClient(path=persist_path)
        self.collection = self.chroma_client.get_or_create_collection(name="portfolio_projects")


    def get_embedding(self, text):
        text = text.replace("\n", " ")
        return client.embeddings.create(input=[text], model="text-embedding-3-small").data[0].embedding

    def index_project(self, project_id, content, metadata=None):
        embedding = self.get_embedding(content)
        self.collection.add(
            ids=[str(project_id)],
            embeddings=[embedding],
            documents=[content],
            metadatas=[metadata] if metadata else None
        )

    def query_projects(self, query_text, n_results=3):
        query_embedding = self.get_embedding(query_text)
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        return results

    def generate_answer(self, query, context):
        prompt = f"""You are an AI assistant for a Data Science professional's portfolio. 
        Answer the following question using ONLY the provided project context.
        If the answer is not in the context, respond EXACTLY with: "I have not implemented that yet."

        Context:
        {context}

        Question: {query}
        Answer:"""

        response = client.chat.completions.create(
            model="gpt-4-turbo-preview",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )
        return response.choices[0].message.content

ai_service = AIService()
