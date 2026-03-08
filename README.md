# Feature Flag API

A minimal back-end API to turn features on/off without deploying new code. Built with Python and FastAPI. Part of my back-end learning journey.

## What it does

- **GET /flags** – List all feature flags
- **GET /flags/{name}** – Get one flag by name (404 if not found)
- **PATCH /flags** – Create or update a flag (body: `name`, `enabled`, optional `description`)

Your app or pipeline can call these endpoints to read and update flags; no redeploy needed.

## Setup

1. Create a virtual environment and install dependencies:

   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. (Optional) Set the database path via environment:

   ```bash
   export DATABASE_PATH=./flags.db
   ```

   If not set, the app uses `flags.db` in the current directory.

## Run

From the project root:

```bash
uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000
- Interactive docs: http://127.0.0.1:8000/docs

## Demo: see it work (no redeploy)

This proves the point: **toggle a feature on/off without restarting or redeploying anything.**

1. **Start the API** (in one terminal):
   ```bash
   uvicorn app.main:app --reload
   ```

2. **Run the demo app** (in another terminal, same project root):
   ```bash
   python demo_app.py
   ```
   You should see: `--> Using OLD checkout flow (flag is OFF or not set)`.

3. **Turn the feature ON** via the API (no code change, no restart):
   ```bash
   curl -X PATCH http://127.0.0.1:8000/flags \
     -H "Content-Type: application/json" \
     -d '{"name": "new-checkout", "enabled": true}'
   ```

4. **Run the demo app again** (same command as step 2):
   ```bash
   python demo_app.py
   ```
   Now you should see: `--> Using NEW checkout flow (flag is ON)`.

The app didn’t restart and you didn’t deploy new code — only the flag state changed. That’s the use case.

---

## Example requests

List all flags:

```bash
curl http://127.0.0.1:8000/flags
```

Get one flag:

```bash
curl http://127.0.0.1:8000/flags/new-checkout
```

Create or update a flag:

```bash
curl -X PATCH http://127.0.0.1:8000/flags \
  -H "Content-Type: application/json" \
  -d '{"name": "new-checkout", "enabled": true, "description": "New checkout flow"}'
```

## Project layout

- `demo_app.py` – Demo client: reads a flag and behaves differently (use this to show the system working)
- `app/main.py` – FastAPI app and routes
- `app/models.py` – Pydantic request/response models
- `app/service.py` – Business logic (calls repository)
- `app/repository.py` – SQLite access only
- `app/config.py` – Loads `DATABASE_PATH` from environment
