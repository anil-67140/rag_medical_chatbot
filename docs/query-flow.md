# Query flow

[← Back to README](../README.md)

```mermaid
sequenceDiagram
    actor U as User
    participant F as Flask
    participant P as Pinecone
    participant G as Gemini

    U->>F: Question
    F->>F: Embed question
    F->>P: Similarity search (k = 3)
    P-->>F: Three passages
    F->>G: System prompt, passages, question
    G-->>F: Answer
    F-->>U: Answer
```

The system prompt tells the model to use the retrieved context, to say when it does not know, and to use at most three sentences.

Each question is independent: there is no conversation memory.
