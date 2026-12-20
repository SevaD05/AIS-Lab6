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
- OpenAPI
- Swagger UI
- GitHub Pages
- GitHub Container Registry (GHCR)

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
├── docs/
│   ├── index.html
│   └── openapi.json
├── .github/
│   └── workflows/
│       ├── tests.yml
│       ├── deploy-docs.yml
│       └── docker-publish.yml
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## API Documentation

The public API documentation is available through GitHub Pages:

https://sevad05.github.io/AIS-Lab6/

The documentation uses Swagger UI and an OpenAPI specification.

After starting the application locally, the following endpoints are also available:

- http://localhost:8000/docs — Swagger UI documentation
- http://localhost:8000/ — API welcome message

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/phrases/` | Get all idioms |
| GET | `/phrases/{phrase_id}` | Get an idiom by ID |
| GET | `/phrases/search?q=cat` | Search by English expression |
| GET | `/phrases/search/ru?q=умереть` | Search by Russian meaning or equivalent |

## Running with Docker Compose

Build and start the application:

```powershell
docker compose up -d --build
```

Stop the application:

```powershell
docker compose down
```

## Docker Image

The Docker image is publicly available through GitHub Container Registry.

Image:

`ghcr.io/sevad05/ais-lab6:latest`

Download the image:

```powershell
docker pull ghcr.io/sevad05/ais-lab6:latest
```

## Running Tests

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run tests:

```powershell
python -m pytest -v
```

The test suite checks the API welcome endpoint, retrieval of all idioms, retrieval by ID, handling of nonexistent idioms, and English and Russian search functionality.

## Continuous Integration and Deployment

GitHub Actions provides three automated workflows:

- `tests.yml` — runs automated tests when changes are pushed to the main branch or when a pull request is created.
- `deploy-docs.yml` — publishes API documentation to GitHub Pages when changes are pushed to the main branch.
- `docker-publish.yml` — builds and publishes the Docker image to GitHub Container Registry when changes are pushed to the main branch.

The Docker image is published using the GitHub Actions `GITHUB_TOKEN` with package write permissions.

## Database

The application uses SQLite.

Database file:

`data/phrases.db`

The database stores English idioms, their meanings, Russian equivalents, and usage examples.