# Getting Started

This guide walks through setting up the local environment, installing dependencies, and running **Bookly**.

---

## Prerequisites

- **Python 3.10+** (recommended for modern type hints and FastAPI/Pydantic v2 support)
- `pip` and `venv`

---

## 1. Create & Activate a Virtual Environment

Isolating project dependencies in a virtual environment prevents version conflicts across projects:

```bash
python3 -m venv venv
source venv/bin/activate
```

> On Windows (PowerShell): `.\venv\Scripts\Activate.ps1`

---

## 2. Install Dependencies

Install the pinned dependencies from [`requirements.txt`](../../requirements.txt):

```bash
pip install -r requirements.txt
```

Or install FastAPI with standard CLI/server extras from scratch:

```bash
pip install "fastapi[standard]"
```

### Key Packages in `requirements.txt`
- **`fastapi` (`0.168.4`)** — Web framework, dependency injection, OpenAPI generation.
- **`pydantic` (`2.14.4`) & `pydantic_core` (`2.50.5`)** — Rust-accelerated data validation and serialization.
- **`starlette` (`1.11.2`)** — Underlying ASGI toolkit handling routing, requests, and responses.
- **`anyio` (`4.16.0`)** — Async concurrency primitives and threadpool offloading.

---

## 3. Run the Server

### Development Mode (Hot Reload)
```bash
fastapi dev src/__init__.py
```
Starts the server at `http://127.0.0.1:8000` and automatically reloads whenever you edit a Python file.

### Production Mode
```bash
fastapi run src/__init__.py
```
Runs without file-watching overhead, binding to `0.0.0.0:8000` for container/server deployments.

---

## 4. Explore Interactive API Docs

FastAPI automatically generates an OpenAPI 3.x specification from your route signatures, type hints, and Pydantic models:

- **Swagger UI** (interactive try-it-out): `http://127.0.0.1:8000/docs`
- **ReDoc** (clean API reference): `http://127.0.0.1:8000/redoc`
- **Raw OpenAPI JSON**: `http://127.0.0.1:8000/openapi.json`

