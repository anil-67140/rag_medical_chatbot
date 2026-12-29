# Ingestion pipeline

[← Back to README](../README.md)

```mermaid
flowchart LR
    A[PDF files] --> B[PyPDFLoader<br/>one document per page]
    B --> C[Keep only<br/>source metadata]
    C --> D[Split<br/>500 characters<br/>20 overlap]
    D --> E[Embed<br/>384 dimensions]
    E --> F{Index exists?}
    F -->|No| G[Create serverless index]
    G --> H[(Pinecone)]
    F -->|Yes| H
```

In the development notebook, a 637-page reference produced 5,860 chunks.

The index is AWS `us-east-1`, cosine metric. Its dimension must match the embedding model.
