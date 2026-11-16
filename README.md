# TeamBoard API

A Django + PostgreSQL knowledge-base API with JWT auth, auto-generated API keys, usage logging and an admin usage dashboard.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Django](https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=flat-square)

## Quick Start Guide

### 1. Set up the environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Start the database
Make sure Docker is running, then start the Postgres container:
```bash
cp .env.example .env   # then set DB_PASSWORD
docker compose up -d
```

### 3. Initialize the app
Apply migrations and seed the database with initial Q&A entries:
```bash
python manage.py migrate
python manage.py seed_kb
```

### 4. Run the server
Start the API on port 8001:
```bash
python manage.py runserver 8001
```

## Testing with Postman

1. Import `TeamBoard API.postman_collection.json` into Postman.
2. The collection is pre-set to use `http://127.0.0.1:8001`.
3. Use the **Auth** folder to Register and Login.
4. For Admin features, promote a user first:
   ```bash
   python manage.py promote_to_admin <username>
   ```

## Key Components
- **Auto API Keys**: Generated automatically on registration.
- **JWT Auth**: Secure access to all endpoints.
- **Usage Logs**: Every query is saved for admin review.
- **Admin Dashboard**: Real-time stats available for admin users.

---

## License

MIT. See [LICENSE](LICENSE).

## Author

**Ankit Surana** · Data & AI Engineer · [ankitsurana.dev](https://ankitsurana.dev) · [LinkedIn](https://www.linkedin.com/in/ankitsurana002/) · [GitHub](https://github.com/AnkitSurana)
