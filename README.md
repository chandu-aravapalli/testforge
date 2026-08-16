# TestForge SDET Automation Framework

A production-style Software Test Engineer / SDET portfolio project demonstrating automated
UI, API, database, integration, security, performance, and CI/CD testing.

## Tech Stack
- Python 3.12
- PyTest
- Playwright
- Requests
- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker / Docker Compose
- GitHub Actions
- Locust
- Allure-ready reporting
- Kubernetes manifests

## Test Coverage
- UI automation
- REST API testing
- Database validation
- Integration testing
- Authentication and authorization tests
- Input validation and basic security regression tests
- Performance/load testing
- Smoke and regression markers
- Screenshots on UI failure
- CI quality gate

## Local Run

```bash
docker compose up --build -d
pip install -r requirements.txt
playwright install chromium
pytest
```

Run only smoke tests:

```bash
pytest -m smoke
```

Run API tests:

```bash
pytest tests/api
```

Run UI tests:

```bash
pytest tests/ui
```

Run load testing:

```bash
locust -f tests/performance/locustfile.py --host=http://localhost:8000
```

## Example Architecture

Browser -> React-style demo UI -> FastAPI -> PostgreSQL
              |                    |
          Playwright            API Tests
                                   |
                              DB Validation

GitHub Actions runs automated regression checks for every push and pull request.
