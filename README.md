# TN Zone Weather Live
Zone-wise Tamil Nadu weather, auto-refreshes every 60 seconds (Flask + Open-Meteo, no API key needed).

## Run locally (VS Code)
    python -m venv .venv && .venv\Scripts\activate    # Linux/Mac: source .venv/bin/activate
    pip install -r requirements.txt
    python app.py        # http://localhost:8000
    pytest -q

## Docker
    docker build -t weather . && docker run -p 8000:8000 weather

## CI/CD (GitHub Actions)
1. Push to GitHub (branch `main`).
2. Repo Secrets: `ANTHROPIC_API_KEY` (AI review), `EC2_HOST`, `EC2_USER`, `EC2_SSH_KEY` (deploy).
3. EC2 la Docker install pannanum, port 80 open pannanum (Security Group). GHCR package public aaga vachuko, illana EC2 la `docker login ghcr.io` pannu.
4. PR -> tests + AI review. Merge to main -> test -> Docker build -> GHCR -> EC2 deploy.

Zones add/edit panna `app.py` la `ZONES` list maathu.
