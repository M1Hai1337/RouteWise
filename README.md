# RouteWise

Weather-aware truck routing: React (Vite) frontend + Django REST backend.

## Run with Docker

### Development (hot reload)

```bash
docker compose up --build
```

- Frontend: http://localhost:5173 (Vite proxies `/api` to Django)
- Backend: http://localhost:8000
- Postgres runs in the `db` service; migrations run automatically on start.

Backend secrets/API keys go in `backend/.env` (see `backend/.env.example`).

### Production

```bash
cp .env.example .env   # set POSTGRES_PASSWORD, DJANGO_SECRET_KEY, hosts
docker compose -f docker-compose.prod.yml up --build -d
```

- App: http://localhost (nginx serves the React build and proxies `/api`, `/admin`, `/static` to gunicorn)

### Useful commands

```bash
docker compose exec backend python manage.py createsuperuser
docker compose exec backend pytest
docker compose logs -f backend
docker compose down        # add -v to also delete the database volume
```

## Run without Docker

```bash
# backend
cd backend && python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt && python manage.py migrate && python manage.py runserver

# frontend
cd frontend && npm install && npm run dev
```
