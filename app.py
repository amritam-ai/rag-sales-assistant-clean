import streamlit as st
from openai import OpenAI
import numpy as np
import json

client = OpenAI()

# Page config
st.set_page_config(page_title="Sales RAG Assistant", layout="wide")

# Title
st.title("📊 Sales Intelligence Assistant")
st.markdown("Ask questions about your sales data and get insights instantly.")

# Load embeddings
with open("embeddings.json", "r") as f:
    data = json.load(f)

texts = [item["text"] for item in data]
embeddings = [item["embedding"] for item in data]

# Cosine similarity
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Sidebar examples
st.sidebar.header("💡 Example Questions")
st.sidebar.write("- Which region performs best?")
st.sidebar.write("- Which campaign is underperforming?")
st.sidebar.write("- What customer insights can you provide?")

# Input box
query = st.text_input("🔍 Ask your question:")

if query:
    with st.spinner("Analyzing data..."):
        # Convert query to embedding
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=query
        )
        query_embedding = response.data[0].embedding

        # Retrieve chunks
        scores = []

        for i, emb in enumerate(embeddings):
            score = cosine_similarity(query_embedding, emb)
            scores.append((score, texts[i]))

        scores.sort(reverse=True, key=lambda x: x[0])

        top_chunks = [text for _, text in scores[:3]]
        context = "\n\n".join(top_chunks)

        # LLM response
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": """
You are a sales analyst.

Rules:
- Use ONLY the provided context
- Do NOT hallucinate
- If not enough data, say so

Format:
Summary:
Key Insights:
Recommendation:
"""
                },
                {
                    "role": "user",
                    "content": f"Context:\n{context}\n\nQuestion: {query}"
                }
            ]
        )

        answer = response.choices[0].message.content

    # Output
    st.subheader("📌 Insights")
    st.write(answer)

    # Optional: show retrieved context
    with st.expander("🔍 View Retrieved Data"):
        for chunk in top_chunks:
            st.write(chunk)
            st.markdown("---")