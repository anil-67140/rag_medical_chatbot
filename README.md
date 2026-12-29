# 🩺 Medical Chatbot: RAG with Gemini and Pinecone

Ask a medical question and get a short answer based on passages retrieved from your own reference PDFs.

![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-RAG-1C3C3C)
![Gemini](https://img.shields.io/badge/LLM-Gemini-4285F4?logo=google&logoColor=white)
![Pinecone](https://img.shields.io/badge/Vector%20DB-Pinecone-000000)
![Flask](https://img.shields.io/badge/Web-Flask-000000?logo=flask&logoColor=white)
![Docker](https://img.shields.io/badge/Deploy-Docker%20%2B%20AWS-2496ED?logo=docker&logoColor=white)

> ⚠️ **For education only.** This is not medical advice, diagnosis or emergency help. Talk to a qualified health professional.

## Features

- **Retrieval-augmented answers** from your own PDF documents
- **Semantic search** with Hugging Face embeddings and Pinecone
- **Concise answers** of up to three sentences from Gemini
- **Web chat** built with Flask
- **CI/CD** that builds a Docker image, pushes it to AWS ECR and deploys it to EC2

## How it works

```mermaid
flowchart LR
    subgraph Indexing["Indexing (run once)"]
        P[PDF files] --> C[Chunks] --> E[Embeddings]
    end
    subgraph Chat["Every question"]
        Q([Question]) --> R[Retrieve top 3]
        R --> G[Gemini] --> A([Answer])
    end
    E --> V[(Pinecone)]
    V --> R
```

## Documentation

| Page | What it covers |
|---|---|
| [Architecture](docs/architecture.md) | Components and services |
| [Ingestion pipeline](docs/ingestion-pipeline.md) | From PDF to vector index |
| [Query flow](docs/query-flow.md) | What happens on each question |
| [Deployment](docs/deployment.md) | CI/CD to AWS |
| [Safety and limitations](docs/safety-and-limitations.md) | What the chatbot does not do |

## Tech stack

| Part | Tool |
|---|---|
| Framework | LangChain |
| Model | Gemini (`gemini-3.5-flash-lite`, temperature 0.3) |
| Embeddings | `all-MiniLM-L6-v2` (384 dimensions) |
| Vector database | Pinecone, cosine similarity |
| Web | Flask |
| Deployment | Docker, AWS ECR and EC2, GitHub Actions |

## Quick start

You need Python 3.10, a [Pinecone](https://www.pinecone.io) key and a [Google AI Studio](https://aistudio.google.com/app/apikey) key.

```bash
git clone https://github.com/anil-67140/rag-medical-chatbot.git
cd rag-medical-chatbot

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file:

```env
PINECONE_API_KEY=your_pinecone_key
GOOGLE_API_KEY=your_google_key
```

Put PDFs you have the right to use in `data/`, then build the index once and start the app:

```bash
python store_index.py
python app.py
```

Open <http://localhost:8080>.

> Running `store_index.py` again uploads the same chunks a second time. Run it only for a new or emptied index.

## Docker

```bash
docker build -t medicalbot .
docker run -p 8080:8080 --env-file .env medicalbot
```

## Project structure

```
├── app.py              # Flask app and RAG chain
├── store_index.py      # Builds the Pinecone index
├── src/
│   ├── helper.py       # Loading, chunking, embeddings
│   └── prompt.py       # System prompt
├── templates/ static/  # Chat interface
├── research/           # Experiment notebook
├── data/               # Your PDFs (not committed)
├── Dockerfile
└── .github/workflows/  # CI/CD
```
