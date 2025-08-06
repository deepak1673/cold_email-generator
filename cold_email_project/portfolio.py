import pandas as pd
import chromadb
import uuid
import os

class Portfolio:
    def __init__(self, file_path="resource/my_portfolio.csv"):
        self.file_path = file_path

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Portfolio CSV not found at: {os.path.abspath(file_path)}")

        self.data = pd.read_csv(file_path)
        self.chroma_client = chromadb.PersistentClient('vectorstore')
        self.collection = self.chroma_client.get_or_create_collection(name="portfolio")

    def load_portfolio(self):
        if not self.collection.count():
            for _, row in self.data.iterrows():
                self.collection.add(
                    documents=[row["Techstack"]],
                    metadatas=[{"links": row["Links"]}],
                    ids=[str(uuid.uuid4())]
                )

    def query_links(self, skills):
        if not skills:
            return []
        results = self.collection.query(query_texts=skills, n_results=2)
        return [meta.get("links", "") for meta in results.get("metadatas", [])]
