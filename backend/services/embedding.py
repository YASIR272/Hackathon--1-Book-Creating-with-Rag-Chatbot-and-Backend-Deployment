import os
from typing import List
import requests
from dotenv import load_dotenv
from transformers import AutoTokenizer, AutoModel
import torch
import numpy as np

load_dotenv()

class EmbeddingService:
    def __init__(self):
        # For now, using a local model as a placeholder for Qwen embeddings
        # In a real implementation, this would connect to Qwen API
        self.model_name = "sentence-transformers/all-MiniLM-L6-v2"  # Using this as a placeholder
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModel.from_pretrained(self.model_name)

    def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for a single text using the model"""
        inputs = self.tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=512)

        with torch.no_grad():
            outputs = self.model(**inputs)
            # Use mean pooling to get the sentence embedding
            embedding = outputs.last_hidden_state.mean(dim=1).squeeze().numpy()

        # Normalize the embedding
        embedding = embedding / np.linalg.norm(embedding)
        return embedding.tolist()

    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts"""
        embeddings = []
        for text in texts:
            embeddings.append(self.generate_embedding(text))
        return embeddings

# Global instance
embedding_service = EmbeddingService()