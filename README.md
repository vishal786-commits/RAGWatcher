# RAGWatcher

**An enterprise-grade Retrieval Augmented Generation (RAG) platform.**

RAGWatcher is a reusable *Enterprise Knowledge Retrieval Platform*. The chatbot is
one small feature — the real product is the **RAG infrastructure**: production
retrieval, layered evaluation, observability, monitoring, experiment tracking and
benchmarking, built with clean, modular, strictly-typed software engineering.

It is completely generic. Point it at any folder of documents (`RAGWATCHER_DATASET_DIR`)
and it works — there is no domain-specific branding or logic anywhere in the codebase.

> **Status:** the ingestion → embed → store pipeline and query-time retrieval /
> generation are implemented on a LangChain + LangGraph stack (see
> [Implementation stack](#architecture)). Evaluation, monitoring, experiments and
> benchmarking remain typed placeholders (`NotImplementedYetError` / neutral stubs)
> to be filled in phase by phase.

---

## Table of contents

- [Architecture](#architecture)
- [RAG pipeline](#rag-pipeline)
- [Folder structure](#folder-structure)
- [Quick start](#quick-start)
- [Environment variables](#environment-variables)
- [Docker](#docker)
- [Development workflow](#development-workflow)
- [Evaluation strategy](#evaluation-strategy)
- [Monitoring strategy](#monitoring-strategy)
- [Roadmap](#roadmap)
- [Future improvements](#future-improvements)
- [License](#license)

---

## Architecture

```mermaid
flowchart TB
    subgraph Client
        FE[Vanilla JS Frontend]
    end

    subgraph API[FastAPI application]
        R[Routers: chat · upload · documents · search<br/>evaluation · monitoring · analytics · benchmark · experiments · health]
    end

    subgraph Services[Service layer]
        CHAT[ChatService]
        ING[DocumentParser · ChunkService · EmbeddingService]
        RET[Retriever · Reranker · GenerationService]
        OPS[Evaluation · Monitoring · Analytics · Experiment · Benchmark]
    end

    subgraph Core[Core]
        PIPE[RAGPipeline orchestrator]
        IFACE[Interfaces / Protocols]
        TYPES[Shared types]
    end

    subgraph Infra[Infrastructure]
        VDB[(Pinecone<br/>vector store)]
        LLM[(OpenAI<br/>Responses + Embeddings)]
        DB[(SQLite → PostgreSQL)]
    end

    FE -->|HTTP /api| R --> Services --> Core
    RET --> LLM
    ING --> LLM
    RET --> VDB
    ING --> VDB
    OPS --> DB
    PIPE --> IFACE
```

The design favours **scalability, testability and extensibility**: every swappable
component (embeddings, retrieval, reranking, generation, evaluators) is defined by
a `Protocol` in `core/interfaces.py` and injected via FastAPI dependencies, so
implementations can be replaced without touching orchestration.

**Implementation stack.** The concrete pipeline components are built on
**LangChain** and **LangGraph**, kept *behind* the `Protocol` interfaces so the API,
persistence, evaluation and monitoring layers stay framework-agnostic:

- Ingestion/chunking — `PyPDFLoader` + `RecursiveCharacterTextSplitter`
- Embeddings — `langchain-openai` `OpenAIEmbeddings`
- Vector store — `langchain-pinecone` `PineconeVectorStore` (index creation via the raw `pinecone` SDK)
- Generation — `langchain-openai` `ChatOpenAI`
- Query orchestration — a LangGraph `StateGraph` inside `core/pipeline.py`
  (`retrieve → rerank → build context → generate → evaluate`), which still returns a
  framework-agnostic `PipelineContext` for observability.

## RAG pipeline

```mermaid
flowchart LR
    U[PDF Upload] --> P[Parse] --> C[Clean] --> CH[Chunk] --> M[Metadata]
    M --> E[Embed] --> S[(Pinecone Store)]
    Q[Query] --> RT[Retrieve] --> H[Hybrid*] --> RR[Rerank]
    RR --> CB[Context Builder] --> PB[Prompt Builder] --> G[OpenAI Response]
    G --> EV[Evaluation] --> L[Logging] --> D[Dashboard]
```

`*` hybrid retrieval is scaffolded for a future phase. Each stage is its own module.

## Folder structure

```
RAGWatcher/
├── src/ragwatcher/
│   ├── app.py                  # FastAPI application factory
│   ├── config/                 # pydantic-settings configuration
│   ├── logging/                # structlog setup + request-context middleware
│   ├── core/                   # interfaces, types, exceptions, DI, pipeline
│   ├── api/                    # routers (one module per resource)
│   ├── schemas/                # Pydantic request/response models
│   ├── models/                 # SQLAlchemy ORM models
│   ├── database/               # engine, session, base
│   ├── repositories/           # generic + per-model repositories
│   ├── services/               # application services
│   ├── ingestion/              # document discovery + parsing
│   ├── chunking/               # chunking strategies
│   ├── embeddings/             # embedding providers
│   ├── retrieval/              # dense + hybrid retrievers
│   ├── reranking/              # rerankers
│   ├── generation/             # answer generators
│   ├── prompts/                # prompt builder + versioned templates
│   ├── evaluation/             # the 10 evaluation layers
│   ├── monitoring/             # monitoring aggregations
│   ├── experiments/            # experiment tracking
│   ├── benchmark/              # benchmark datasets + independent runner
│   ├── analytics/              # usage analytics
│   └── utils/                  # ids, timing, tokens, cost
├── frontend/                   # vanilla HTML/CSS/JS (8 pages, no build step)
├── scripts/                    # init_db, ingest, run_eval, run_benchmark
├── tests/                      # pytest suite mirroring the package
├── docker/Dockerfile
├── docker-compose.yml
├── .devcontainer/
├── .github/workflows/ci.yml
└── dataset/                    # sample document corpus (swap freely)
```

## Quick start

Requires [uv](https://docs.astral.sh/uv/) and Python 3.13.

```bash
# 1. Install dependencies (creates .venv)
uv sync --extra dev

# 2. Configure
cp .env.example .env        # then edit values as needed

# 3. Initialise the database (dev helper)
uv run python scripts/init_db.py

# 4. Run the API + frontend
uv run python -m ragwatcher
#    → API:      http://localhost:8000/api
#    → Frontend: http://localhost:8000/
#    → Docs:     http://localhost:8000/docs
#    → Health:   http://localhost:8000/health
```

The app boots with **no network calls** — OpenAI and Pinecone clients are created
lazily, so you can explore the structure without any API keys.

## Environment variables

All configuration is prefixed `RAGWATCHER_` and read from the environment or `.env`.
See [`.env.example`](.env.example) for the full list. Key settings:

| Variable | Default | Purpose |
| --- | --- | --- |
| `RAGWATCHER_ENVIRONMENT` | `development` | `development` \| `staging` \| `production` |
| `RAGWATCHER_LOG_FORMAT` | `console` | `console` \| `json` |
| `RAGWATCHER_DATABASE_URL` | `sqlite:///./ragwatcher.db` | Swap for a Postgres URL, no code change |
| `RAGWATCHER_DATASET_DIR` | `./dataset` | Corpus folder (any documents) |
| `RAGWATCHER_OPENAI_API_KEY` | — | OpenAI key (Responses + Embeddings) |
| `RAGWATCHER_OPENAI_MODEL` | `gpt-4o-mini` | Generation model |
| `RAGWATCHER_OPENAI_EMBEDDING_MODEL` | `text-embedding-3-small` | Embedding model |
| `RAGWATCHER_PINECONE_API_KEY` | — | Pinecone key |
| `RAGWATCHER_PINECONE_INDEX` | `ragwatcher` | Vector index name |
| `RAGWATCHER_CHUNK_SIZE` / `_OVERLAP` | `1000` / `150` | Chunking defaults |
| `RAGWATCHER_TOP_K` / `_RERANK_TOP_N` | `5` / `3` | Retrieval defaults |

## Docker

```bash
docker compose up --build
# API + frontend on http://localhost:8000
```

The compose file ships a commented-out PostgreSQL service; switch
`RAGWATCHER_DATABASE_URL` to it to migrate off SQLite with no code changes.

## Development workflow

```bash
uv run ruff check .        # lint
uv run ruff check --fix .  # autofix
uv run black .             # format
uv run mypy src            # strict type check
uv run pytest              # tests
```

CI runs all of the above plus a Docker build on every push/PR
(`.github/workflows/ci.yml`).

## Evaluation strategy

RAGWatcher is built around **ten evaluation layers**, all present as interfaces from
day one (`src/ragwatcher/evaluation/`):

1. **Retrieval** — context precision/recall/relevance, precision@k, recall@k, hit rate, MRR, nDCG
2. **Generation** — faithfulness, answer relevance/correctness, groundedness, completeness, helpfulness, naturalness
3. **End-to-end** — task success, citation accuracy, latency, cost, response time, pipeline success rate
4. **RAGAs** — faithfulness, context precision/recall, answer relevancy, context utilization, noise sensitivity, answer correctness
5. **Operational** — latency breakdown, tokens, cost, error/timeout/cache rates
6. **Monitoring** — rolled-up averages and trends (see below)
7. **Experiment tracking** — compare configs (embeddings, chunking, prompts, retriever/reranker, LLM, top-k)
8. **Benchmarking** — labelled datasets with an independent runner
9. **Human evaluation** — manual reviewer ratings
10. **Observability** — full, replayable request traces

Every metric is registered in `evaluation/registry.py`, so the `EvaluationService`
can resolve and run metrics by name or by layer.

## Monitoring strategy

The `MonitoringService` exposes aggregate health and quality signals — average
latency, cost, faithfulness, retrieval score, context precision/recall, answer
relevance, error rate — plus top questions, frequently failed queries, most/least
retrieved documents, and daily/weekly trends. Every request can be persisted as a
`RequestLog` (question, retrieved chunks, scores, prompt, model, response, latency,
cost, evaluation scores, timestamp, request id) for complete observability.

## Roadmap

- [x] Implement PDF parsing + cleaning (`ingestion`) — LangChain `PyPDFLoader`
- [x] Implement recursive chunking + metadata (`chunking`) — `RecursiveCharacterTextSplitter`
- [x] Wire OpenAI embeddings + Pinecone upsert/query (`embeddings`, `services/pinecone_service`)
- [x] Implement dense retrieval + context building (`retrieval`)
- [x] Ingestion orchestrator + SQLite persistence (`services/ingestion_service`, `scripts/ingest.py`)
- [x] LangGraph query orchestration (`core/pipeline`)
- [x] Wire OpenAI generation (`generation`) — `ChatOpenAI` (citations still pending)
- [ ] Implement evaluation scoring across layers
- [ ] Populate monitoring/analytics aggregations
- [ ] Experiment runner + benchmark runner execution
- [ ] Alembic migrations; PostgreSQL
- [ ] Hybrid retrieval (dense + sparse fusion)
- [ ] Authentication
- [ ] AWS deployment (ECR + ECS/App Runner) in CI

## Future improvements

- Streaming responses (SSE) in the chat UI
- Caching layer for embeddings and generations
- Response cost/latency budgets and alerting
- Multi-tenant corpora and per-tenant indexes
- Prompt A/B testing tied to experiment tracking

## License

Released under the [MIT License](LICENSE) © 2026 Vishal Gopalkrishna.

---

_Built as a demonstration of production AI engineering: architecture first, business logic second._
