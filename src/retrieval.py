import numpy as np
from sentence_transformers import SentenceTransformer
from rank_bm25 import BM25Okapi

class HybridRetriever:
    def __init__(self, documents):
        self.documents = documents
        self.texts = [d["title"] + " " + d["text"] for d in documents]

        self.embed_model = SentenceTransformer("all-MiniLM-L6-v2")
        self.embeddings = self.embed_model.encode(self.texts)

        tokenized = [t.lower().split() for t in self.texts]
        self.bm25 = BM25Okapi(tokenized)

    def retrieve(self, query, top_k=5):
        query_vec = self.embed_model.encode([query])[0]

        semantic_scores = np.dot(self.embeddings, query_vec)
        keyword_scores = self.bm25.get_scores(query.lower().split())

        combined_scores = semantic_scores + keyword_scores
        top_indices = combined_scores.argsort()[-top_k:][::-1]

        return [self.documents[i] for i in top_indices]
