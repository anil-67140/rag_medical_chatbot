# Architecture

[← Back to README](../README.md)

```mermaid
flowchart TB
    U([Browser]) -->|POST /get| F[Flask app]
    F --> CH[LangChain retrieval chain]
    CH --> EM[MiniLM embeddings<br/>runs in the app]
    CH --> PC[(Pinecone index<br/>medical-chatbot)]
    CH --> GM[Gemini API]
    IDX[store_index.py] --> PC
    PDF[(data/*.pdf)] --> IDX
```

| Component | Role |
|---|---|
| `app.py` | Serves the chat page and runs the chain |
| `store_index.py` | One-time indexing |
| `src/helper.py` | PDF loading, chunking, embedding model |
| `src/prompt.py` | System prompt |

Embeddings are computed locally. Questions and retrieved passages are sent to the Gemini API, and vectors and text are stored in Pinecone.
