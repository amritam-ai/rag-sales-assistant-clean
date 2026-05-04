
# Sales Intelligence Assistant (RAG System)

## Overview

This project is a Retrieval-Augmented Generation (RAG) system that allows users to ask business questions about sales data and receive data-grounded insights.

Live Demo Link 
https://rag-sales-assistant.streamlit.app/

## Problem

Business users struggle to quickly extract insights from structured sales data. Analysis often requires manual filtering, dashboards, or SQL queries, which slows down decision-making.

## Solution

This project implements a Retrieval-Augmented Generation (RAG) system that allows users to ask natural language questions. The system retrieves relevant data and uses an LLM to generate accurate, context-based insights.

## Architecture

The system follows a Retrieval-Augmented Generation (RAG) pipeline:

1. Data Generation
   Synthetic sales dataset created with regions, campaigns, and customer data

2. Chunking
   Each row is converted into natural language text

3. Embeddings
   Text chunks are converted into vector representations

4. Retrieval
   Relevant chunks are selected using cosine similarity

5. Generation
   LLM generates structured answers using retrieved context

## Key Features

* Semantic search using embeddings (meaning-based retrieval)
* Context-grounded responses to reduce hallucination
* Structured output (Summary, Key Insights, Recommendation)
* Retrieval filtering using similarity thresholds
* End-to-end RAG pipeline built from scratch

## Example Questions

* Which region performs best?
* Which campaign is underperforming?
* What customer type generates more revenue?
* Which region shows declining performance?
* What insights can be derived from campaign performance?

## Tech Stack

* Python
* Pandas
* NumPy
* OpenAI API (Embeddings + LLM)

## Learnings

* How embeddings enable semantic search
* Importance of chunking strategy in RAG systems
* How retrieval quality impacts final output
* Using prompt constraints to reduce hallucination
* Building an end-to-end AI system from data to insights

## Future Improvements

* Add predictive analytics using machine learning
* Improve chunking strategies (grouping related rows)
* Add evaluation layer to measure answer quality
* Build a user interface (e.g., Streamlit)
* Integrate with real-world datasets instead of synthetic data


