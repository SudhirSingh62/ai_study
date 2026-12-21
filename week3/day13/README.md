# Day 13: Retrieval-Augmented Generation

This example implements a small retrieval-augmented generation (RAG) flow over
a hard-coded set of employee-policy documents. It embeds the documents with
`all-MiniLM-L6-v2`, retrieves the single most similar document for a question
using cosine similarity, and asks a Groq chat model to answer using only that
document as context.

## Requirements

- Python 3.11 or later
- [uv](https://docs.astral.sh/uv/)
- A Groq API key

## Setup

From the repository root, add your key to `week3/day13/.env`:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

The `.env` file is ignored by Git and should not be committed.

## Run

From the repository root:

```bash
uv sync --package day13
uv run --package day13 python week3/day13/full_rag.py
```

On the first run, Sentence Transformers downloads the `all-MiniLM-L6-v2`
embedding model. The script sends its hard-coded sample question to Groq and
prints the generated answer.

## Customize

Edit the `documents` list and `query` in `full_rag.py` to try other questions
and source text. Retrieval currently returns only the single best-matching
document.
