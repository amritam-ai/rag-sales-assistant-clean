from openai import OpenAI
import json

client = OpenAI()

# ✅ Read chunks (READ mode)
with open("chunks.txt", "r") as f:
    chunks = [c for c in f.read().split("\n\n") if c.strip() != ""]

data = []

for chunk in chunks:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=chunk
    )
    
    embedding = response.data[0].embedding
    
    data.append({
        "text": chunk,
        "embedding": embedding
    })

# ✅ Save embeddings (WRITE mode, same folder)
with open("embeddings.json", "w") as f:
    json.dump(data, f)

print("Embeddings saved!")