# FlowGate — AI Cost, Rate-Limit & Smart Model-Routing Gateway

**FlowGate** is a smart API gateway built with **FastAPI** (and a planned **React + TypeScript** console) that sits between client applications and AI/LLM providers (such as Google Gemini, local Ollama, OpenAI-compatible APIs, or built-in $0 simulated providers).

Instead of every app calling AI APIs directly with no limits, caching, or fallback, **all requests flow through FlowGate first**.

---

## Why FlowGate Exists (Real-World Scenario)

Imagine a company (**ShopFast**) runs a Customer Support Bot and an Internal Coding Assistant. Without a gateway:
- Users accidentally paste emails, phone numbers, or API keys into prompts (**PII/secret leaks**).
- Hundreds of users ask the same question in slightly different words (*"How do I reset my password?"* vs *"Forgot password steps?"*), paying full API cost every time (**wasted spend & slow responses**).
- A buggy client loop floods the API (**runaway costs / rate-limit crashes**).
- Simple questions go to expensive flagship models instead of fast, cheap ones.
- When Provider A goes down, the app crashes instead of failing over to Provider B.

### Request Flow Through FlowGate

```text
Client App / Playground
        │
        ▼
┌───────────────────────────────────────────────────────────────────┐
│                      FlowGate Gateway (FastAPI)                   │
│                                                                   │
│  1. Tenant Auth ────────► Verify X-API-Key & load tenant policy   │
│  2. Rate Limiter ───────► Token bucket check (429 if exhausted)   │
│  3. Guardrails ─────────► Block injections (403) & mask PII       │
│  4. Semantic Cache ─────► Similar prompt cached? Return in ~15ms  │
│  5. Complexity Router ──► Route simple -> Fast, hard -> Reasoning │
│  6. Circuit Breaker ────► Primary fails -> Auto failover to Backup│
│  7. Telemetry Logger ───► Save latency, tokens, cost & trace JSON │
└───────────────────────────────────────────────────────────────────┘
```

---

## Core Modules (Planned & In Progress)

| Module | What It Does | Status |
| :--- | :--- | :--- |
| **FastAPI App, Config & Health** | ASGI app factory, CORS, `pydantic-settings` env config, `GET /`, `GET /health` | Implemented (Milestone 1) |
| **Database & Tenant CRUD** | SQLAlchemy 2.0 models, `lifespan` table init, `yield` DB sessions, API key management | Planned (Milestone 2) |
| **Auth & Token-Bucket Rate Limiter** | `X-API-Key` SHA-256 auth dependency + per-tenant `asyncio.Lock` token bucket (`429` + headers) | Planned (Milestone 3) |
| **Guardrails, Semantic Cache & Router** | PII masking, injection blocking, cosine-similarity cache, prompt complexity scoring | Planned (Milestone 4) |
| **Circuit Breaker, Failover & SSE** | `CLOSED -> OPEN -> HALF_OPEN` state machine, provider adapters, SSE streaming, analytics | Planned (Milestone 5) |
| **React + TypeScript Console** | 4-tab UI (Observability Dashboard, Playground + Trace, Logs, Tenants & Cache) + Docker | Planned (Milestone 6) |

---

## 6-Milestone Build & Learning Roadmap

This project is being built incrementally so every stage also teaches core FastAPI concepts in practice:

1. **Milestone 1 (Done): FastAPI Foundations** — `FastAPI()`, `APIRouter`, `pydantic-settings`, Pydantic `BaseModel` (`response_model`), `Depends()`, and `TestClient`.
2. **Milestone 2: Database & `lifespan`** — SQLAlchemy 2.0 ORM, `lifespan` startup/shutdown, `yield` dependencies (`get_db()`), and Tenant API key CRUD.
3. **Milestone 3: Custom Auth & Rate Limiting** — Header authentication dependency (`Security` / `Header`) + concurrency-safe token-bucket rate limiter returning `429` with `Retry-After` and `X-RateLimit-*` headers.
4. **Milestone 4: Core Gateway Services** — PII guardrails, lightweight pure-Python semantic cache, complexity router, circuit breaker, and pluggable $0 AI providers (`sim-fast`, `sim-pro`, Gemini free tier, Ollama).
5. **Milestone 5: Gateway Endpoint, SSE Streaming & Analytics** — `POST /api/v1/gateway/completions` with `StreamingResponse` (SSE), telemetry logs, and provider fault-injection endpoints.
6. **Milestone 6: React TypeScript UI & Docker** — Interactive 4-tab observability console + `docker-compose.yml`.

---

## Current Project Structure

```text
flowgate/
├── .gitignore
├── LOGBOOK.md                        # Dated change log & milestone journal
├── README.md                         # Project overview & architecture guide
└── backend/
    ├── .env.example                  # Environment variable template
    ├── pyproject.toml                # Project metadata & pytest configuration
    ├── requirements.txt              # Python dependencies
    ├── app/
    │   ├── __init__.py
    │   ├── main.py                   # FastAPI app factory, CORS, GET /
    │   ├── core/
    │   │   ├── __init__.py
    │   │   └── config.py             # pydantic-settings configuration
    │   ├── routers/
    │   │   ├── __init__.py
    │   │   └── health.py             # GET /health endpoint
    │   └── schemas/
    │       ├── __init__.py
    │       └── health.py             # RootResponse & HealthResponse schemas
    └── tests/
        ├── __init__.py
        └── test_health.py            # TestClient tests for / and /health
```

---

## Setup & Running Locally (Milestone 1)

### 1. Create virtual environment & install dependencies

```bash
cd /Users/riteshrane/flowgate/backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

*(Optional)* Copy `.env.example` to `.env` if you want to customize settings or add a free `GEMINI_API_KEY`:

```bash
cp .env.example .env
```

### 2. Start the FastAPI server

```bash
cd /Users/riteshrane/flowgate/backend
.venv/bin/uvicorn app.main:app --reload
```

- API root: `http://127.0.0.1:8000/`
- Health check: `http://127.0.0.1:8000/health`
- Interactive Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc UI: `http://127.0.0.1:8000/redoc`

### 3. Run the test suite

```bash
cd /Users/riteshrane/flowgate/backend
.venv/bin/pytest -v
```
