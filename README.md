# Fleet Management MVP — Starter

This repo boots a minimal Fleet Management MVP using **FastAPI + PostgreSQL + Redis + Next.js** with Docker.

## Quick Start

1. **Download and unzip** this project.
2. In the root, copy `.env.example` to `.env` and adjust secrets if you like.
3. Run:
   ```bash
   docker compose up --build
   ```
4. Open **API docs** at http://localhost:8000/docs
5. Open the **Web** at http://localhost:3000
6. On the web page, click **Sign up**, then **Login**, then go to **/vehicles** to add a unit.

## Notes
- For schema evolution switch from `create_all` to Alembic migrations.
- Add real RBAC, maintenance, inspections, fuel, and alerts per the blueprint.
- Change `API_JWT_SECRET` in `.env` to a strong random value before deploying.
