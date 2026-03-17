import os
from supabase import create_client, Client
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import SupabaseVectorStore
from dotenv import load_dotenv

load_dotenv()

# Initialize Supabase
supabase_url = os.environ.get("SUPABASE_URL")
supabase_key = os.environ.get("SUPABASE_SERVICE_KEY") # Use Service Role Key for backend
supabase: Client = create_client(supabase_url, supabase_key)

# Initialize Embeddings (The AI's "Internal Dictionary")
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

class FridayMemory:
    def __init__(self):
        self.vector_store = SupabaseVectorStore(
            client=supabase,
            embedding=embeddings,
            table_name="memories",
            query_name="match_memories",
        )

    def save_memory(self, text: str, metadata: dict = None):
        """Saves a new fact or conversation piece."""
        self.vector_store.add_texts([text], [metadata] if metadata else None)
        print(f"✅ Memory Stored: {text[:50]}...")

    def recall(self, query: str, limit: int = 3):
        """Retrieves the most relevant past memories."""
        results = self.vector_store.similarity_search(query, k=limit)
        return [doc.page_content for doc in results]

# Quick Test
if __name__ == "__main__":
    memory = FridayMemory()
    memory.save_memory("The user is building a J.A.R.V.I.S inspired AI project in 2026.")
    print("Recalling...", memory.recall("What is the user working on?"))
