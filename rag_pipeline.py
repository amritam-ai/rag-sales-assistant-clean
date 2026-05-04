from openai import OpenAI
import numpy as np
import json

client = OpenAI()

# Load embeddings
with open("embeddings.json", "r") as f:
    data = json.load(f)

texts = [item["text"] for item in data]
embeddings = [item["embedding"] for item in data]

# Cosine similarity
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Ask user query
query = input("Enter your question: ")

# Convert query to embedding
response = client.embeddings.create(
    model="text-embedding-3-small",
    input=query
)
query_embedding = response.data[0].embedding

# Find relevant chunks
scores = []

for i, emb in enumerate(embeddings):
    score = cosine_similarity(query_embedding, emb)
    scores.append((score, texts[i]))

scores.sort(reverse=True, key=lambda x: x[0])

top_chunks = [text for _, text in scores[:3]]

# Combine context
context = "\n\n".join(top_chunks)

# Send to LLM
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "You are a sales analyst. Use ONLY the provided context to answer."
        },
        {
            "role": "user",
            "content": f"Context:\n{context}\n\nQuestion: {query}"
        }
    ]
)

# Output answer
print("\nFinal Answer:\n")
print(response.choices[0].message.content)