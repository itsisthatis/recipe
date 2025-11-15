<!-- 

Backend:

1. cd recipes-backend
2. python3 -m venv .venv && source .venv/bin/activate
3. pip install -r requirements.txt
4. uvicorn app.main:app --reload
5. Open http://localhost:8000/docs  (Swagger)

Load data once and test the Backend:
curl -X POST http://localhost:8000/admin/load-recipes

Search:
1. http://localhost:8000/recipes/search?q=chicken
2. http://localhost:8000/recipes/1
3. ctr c - quit

REST APIs:
1. POST /admin/load-recipes — orchestrates bulk load from https://dummyjson.com/recipes into an in-memory DB
2. GET /recipes/{id} — fetch by ID
3. GET /recipes/search?q=... — free text search over **name** and cuisine (uses SQLite FTS5)

SQLite instead of H2 (alt to Python):
H2 is Java-native. For Python, a realistic in-memory analogue is SQLite with FTS5, using a shared in-memory DB via StaticPool.

Features checklist:
1. Clean code: modular, logging, handlers, Pydantic validation, env-based config
2. Resilient + optimized upstream calls: discovery + paged pulls, retries (tenacity), timeouts
3. RESTful endpoints, documented via OpenAPI/Swagger at `/docs`
4. Unit tests (pytest)
5. Externalized config via pydantic-settings

Run:
1. python -m venv .venv && source .venv/bin/activate
2. pip install -r requirements.txt
3. uvicorn app.main:app --reload 

-->