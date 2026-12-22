# Async, Coroutines & ASGI

FastAPI is built on **Starlette** (ASGI web framework) and **AnyIO** (async concurrency library). Understanding how Python's event loop executes your route handlers is essential for writing fast, non-blocking APIs.

---

## Coroutines vs. Normal Functions

In [`src/__init__.py`](../../src/__init__.py) and [`src/books/routes.py`](../../src/books/routes.py), endpoints are declared with `async def`:

```python
@app.get("/")
async def read_root():
    return {"message": "Hello World"}
```

- **`def` (regular function)**: Executes synchronously from start to finish.
- **`async def` (coroutine function)**: Calling it returns a **coroutine object** rather than executing immediately. When awaited by an **event loop**, it can pause at `await` points (such as network/DB I/O) and yield control so other requests can be served concurrently.

---

## How FastAPI Executes `async def` vs. `def`

This is one of the most important FastAPI internals to know:

| Route Signature | Where FastAPI Runs It | Best For |
| :--- | :--- | :--- |
| `async def handler()` | **Directly on the main event loop** | Non-blocking async I/O (`await httpx.get(...)`, `await db.execute(...)`) |
| `def handler()` | **In an AnyIO worker threadpool** | Blocking I/O (`requests.get(...)`, synchronous DB drivers, file I/O) |

### The #1 Pitfall: Blocking the Event Loop
If you declare `async def` and call a **blocking** operation inside it (like `time.sleep(5)` or synchronous `requests.get(...)`), you freeze the entire event loop. **No other request** on that worker can make progress until the blocking call finishes.

- If your libraries are async-native (`httpx`, `asyncpg`, `motor`), use `async def` + `await`.
- If your libraries are synchronous (`requests`, `psycopg2`, CPU-heavy loops), use plain `def` so FastAPI automatically offloads it to the threadpool—or offload explicitly via `anyio.to_thread.run_sync`.

---

## `fastapi dev` vs. `fastapi run`

FastAPI's CLI wraps **Uvicorn** (the ASGI server) with sensible defaults for each environment:

| Command | Mode | Reload | Typical Use |
| :--- | :--- | :--- | :--- |
| `fastapi dev` | Development | Auto-reload on file save | Local coding & debugging (binds `127.0.0.1:8000`) |
| `fastapi run` | Production | Disabled | Serving traffic (binds `0.0.0.0:8000`, supports `--workers`) |

### Why Disable Reload in Production?
Auto-reload watches the filesystem for changes and spawns/restarts child processes, adding overhead and instability under load. In production, you run `fastapi run` (often behind a reverse proxy like Nginx/Caddy or inside a container) with multiple worker processes to utilize multiple CPU cores.

