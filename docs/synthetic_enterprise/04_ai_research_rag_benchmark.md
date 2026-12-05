# Hybrid RAG & Embedding Model Evaluation Report

> **[SYNTHETIC DEMONSTRATION MATERIAL]**

## Methodology
We evaluated dense vector retrieval (pgvector cosine similarity) against hybrid RRF (Reciprocal Rank Fusion) across 1,200 enterprise queries.

## Findings
- Hybrid RRF improved top-5 recall by 18.4% on technical architecture documents.
- Chunk size of 512 tokens with 64-token overlap yielded optimal context density.
