from sentence_transformers import SentenceTransformer
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class SearchEngine:
    def __init__(self, index_df: pd.DataFrame, model: SentenceTransformer):
        if "text" not in index_df.columns:
            raise ValueError("Index DataFrame must have a 'text' column")
        
        self.index = index_df
        self.model = model

        # Precompute embeddings if not present
        if "embedding" not in self.index.columns:
            self.index['embedding'] = self.index['text'].apply(lambda x: model.encode([x])[0])
        
        self.index_vecs = np.array(self.index['embedding'].to_list())

    def search(self, query: str, top_k: int = 5):
        query_vec = self.model.encode([query])
        similarities = cosine_similarity(query_vec, self.index_vecs)[0]

        # Sort indices by similarity
        top_indices = similarities.argsort()[::-1]

        # Keep only results that contain the query substring
        filtered_indices = [
            i for i in top_indices
            if query.lower() in str(self.index.iloc[i]['text']).lower()
        ][:top_k]

        results = self.index.iloc[filtered_indices].copy()
        results['score'] = similarities[filtered_indices]
        return results[['text', 'score']]

def build_index(csv_path="data/train.csv"):
    df = pd.read_csv(csv_path)

    # Ensure the text column exists
    if "TITLE" in df.columns:
        df = df.rename(columns={"TITLE": "text"})
    
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    
    if "embedding" not in df.columns:
        df['embedding'] = df['text'].apply(lambda x: model.encode([x])[0])
    
    return SearchEngine(df, model)
