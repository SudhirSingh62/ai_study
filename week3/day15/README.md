# Day 15: Full Qdrant Vector Database Workflow

This example provides a complete Qdrant workflow for embedding, ingestion,
vector search, and retrieval-augmented generation with Groq.

## Requirements

- Python 3.11 or later
- [uv](https://docs.astral.sh/uv/)
- A Qdrant Cloud URL and API key
- A Groq API key

## Setup

Create `week3/day15/.env`:

```dotenv
QDRANT_URL=https://your-cluster.cloud.qdrant.io
QDRANT_API_KEY=your_qdrant_api_key
GROQ_API_KEY=your_groq_api_key
```

The `.env` file is ignored by Git and must not be committed.

## Run

From the repository root:

```bash
uv sync --package day15
uv run --package day15 python week3/day15/qdrant_full.py ingest
uv run --package day15 python week3/day15/qdrant_full.py search "How many vacation days do I get?"
uv run --package day15 python week3/day15/qdrant_full.py ask "How many vacation days do I get?"
```
