# TeamBoard API

A professional Knowledge Base API built with Django and PostgreSQL.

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
docker-compose up -d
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

1. Import `teamboard.postman_collection.json` into Postman.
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
