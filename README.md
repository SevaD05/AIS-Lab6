# Idiomix — Dictionary API

## Project Description

Idiomix is an English-Russian idiom dictionary implemented as a REST API using FastAPI.

The application provides idiom definitions, Russian equivalents, usage examples, and search functionality.

The database is based on SQLite and contains 31 English idioms.

## Technologies

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest
- Docker
- Docker Compose
- GitHub Actions

## Project Structure

```text
AIS-Lab6/
├── app/
│   ├── routers/
│   │   └── phrases.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── data/
│   └── phrases.db
├── tests/
│   └── test_idioms.py
├── .github/
│   └── workflows/
│       └── tests.yml
├── .gitignore
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Running with Docker Compose

Build and start the application:

```powershell
docker compose up -d --build
```

Stop the application:

```powershell
docker compose down
```

## API Documentation

After starting the application, open:

- http://localhost:8000/docs — Swagger documentation
- http://localhost:8000/ — API welcome message

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/phrases/` | Get all idioms |
| GET | `/phrases/{phrase_id}` | Get an idiom by ID |
| GET | `/phrases/search?q=cat` | Search by English expression |
| GET | `/phrases/search/ru?q=умереть` | Search by Russian meaning or equivalent |

## Running Tests

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run tests:

```powershell
python -m pytest -v
```

## Continuous Integration

GitHub Actions automatically runs the test suite when changes are pushed to the `main` branch or when a pull request is created.

Workflow file:

`.github/workflows/tests.yml`

## Database

The application uses SQLite.

Database file:

`data/phrases.db`

The database stores English idioms, their meanings, Russian equivalents, and usage examples.