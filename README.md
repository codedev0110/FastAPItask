# FastAPI Clean Backend

Production-ready FastAPI backend with clean architecture, JWT auth, contact endpoint with background task, PostgreSQL, Alembic, Docker, Kubernetes manifests, and pytest tests.

## Project Structure

```text
app/
  main.py
  core/
  db/
  models/
  schemas/
  services/
  api/routes/
  utils/
alembic/
tests/
k8s/
```

## Prerequisites

- Python 3.11+
- Docker + Docker Compose

## Local Setup (without Docker)

1. Create and activate virtualenv.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Configure environment:
   ```bash
   cp .env.example .env
   ```
4. Run migrations:
   ```bash
   alembic upgrade head
   ```
5. Start API:
   ```bash
   uvicorn app.main:app --reload
   ```

## Run with Docker

```bash
docker-compose up --build
```

API: `http://localhost:8000`
Docs: `http://localhost:8000/docs`

## Run Tests

```bash
pytest
```

Tests use a separate SQLite test database (`test.db`) via dependency override.

## API Endpoints

- `POST /api/auth/register` - Register user
- `POST /api/auth/login` - Login and receive JWT
- `POST /api/contact` - Submit contact message (email simulation in background task)
- `GET /health` - Health check

## Kubernetes Deployment

Apply manifests:

```bash
kubectl apply -f k8s/secret.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/postgres.yaml
kubectl apply -f k8s/app-deployment.yaml
kubectl apply -f k8s/app-service.yaml
```

Before applying, update image in `k8s/app-deployment.yaml` to your pushed container image.
