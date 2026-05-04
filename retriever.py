from openai import OpenAI
import numpy as np
import json

client = OpenAI()

# Load embeddings
with open("embeddings.json", "r") as f:
    data = json.load(f)

texts = [item["text"] for item in data]
embeddings = [item["embedding"] for item in data]

# Ask user question
query = input("Enter your question: ")

response = client.embeddings.create(
    model="text-embedding-3-small",
    input=query
)

query_embedding = response.data[0].embedding

# Cosine similarity
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Score all chunks
scores = []

for i, emb in enumerate(embeddings):
    score = cosine_similarity(query_embedding, emb)
    scores.append((score, texts[i]))

# Sort best first
scores.sort(reverse=True, key=lambda x: x[0])

# Show top 3
print("\nTop relevant chunks:\n")

for score, text in scores[:3]:
    print(f"Score: {score:.4f}")
    print(text)
    print("-" * 50)