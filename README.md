# FastAPI Clean Backend

Bu layihə FastAPI ilə yazılmış sadə və işlək backend-dir. İçində authentication sistemi, contact endpoint, SQLite database və testlər var.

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

* Python 3.11 və ya daha yuxarı
* Virtual environment (venv)
* (istəyə görə) Docker

## Local Setup (Docker olmadan)

1. Virtual environment yarat və aktiv et
2. Lazımi kitabxanaları yüklə:

```bash
pip install -r requirements.txt
```

3. `.env` faylını yarat:

```bash
cp .env.example .env
```

4. (əgər istifadə olunursa) migration işə sal:

```bash
alembic upgrade head
```

5. Serveri başlad:

```bash
uvicorn app.main:app --reload
```

## Run with Docker

```bash
docker-compose up --build
```

## API URL-lər

* API: http://localhost:8000
* Docs: http://localhost:8000/docs

## Testləri işə salmaq

```bash
pytest
```

## Qeyd

Bu layihədə database olaraq SQLite istifadə olunur (`sqlite:///./test.db`). Bu local işləmək üçün kifayətdir.

## API Endpoint-lər

* POST /api/auth/register — istifadəçi qeydiyyatı
* POST /api/auth/login — login və JWT token alma
* POST /api/contact — mesaj göndərmək (email mock edilir)
* GET /health — sistemin işlək olub-olmadığını yoxlamaq üçün

## Kubernetes Deployment

```bash
kubectl apply -f k8s/secret.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/postgres.yaml
kubectl apply -f k8s/app-deployment.yaml
kubectl apply -f k8s/app-service.yaml
```

Qeyd: `k8s/app-deployment.yaml` faylında image hissəsini öz Docker image ilə dəyişmək lazımdır.
