# Chez Mon Libraire API (minimal FastAPI project)

Petite API de démonstration.

Installation:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Lancer le serveur en développement:

```bash
uvicorn app.main:app --reload
```

Routes:

- `/` : page d'accueil
- `/api/v1/health` : health check
