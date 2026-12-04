# RouteWise

Weather-aware truck routing: React (Vite) frontend + Django REST backend.

## Architecture

- Backend: layered clean architecture (api → services → domain, integrations as adapters). See [backend/ARCHITECTURE.md](backend/ARCHITECTURE.md).
- Frontend: Atomic Design + BEM (enforced by stylelint). See [frontend/ARCHITECTURE.md](frontend/ARCHITECTURE.md).

## Run with Docker

### Development (hot reload)

```bash
docker compose up --build
```

- Frontend: http://localhost:5173 (Vite proxies `/api` to Django)
- Backend API: http://localhost:8000/api/
- API docs (Swagger): http://localhost:8000/api/docs/ (also ReDoc at `/api/redoc/`, schema at `/api/schema/`)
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

# after adding npm packages (the container keeps its own node_modules)
docker compose up -d --build --renew-anon-volumes frontend
# after adding pip packages
docker compose up -d --build backend
```

## Run without Docker

```bash
# backend
cd backend && python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt && python manage.py migrate && python manage.py runserver

# frontend
cd frontend && npm install && npm run dev
```
