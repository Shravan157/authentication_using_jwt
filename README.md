# Authentication Using JWT

Authentication Using JWT is a FastAPI application that provides username/password registration, bcrypt password hashing, JWT login, and authenticated access to the current user. It uses SQLAlchemy with PostgreSQL for persistence and Pytest for unit, service, and API testing.

## Tech Stack

- Backend: Python 3.12, FastAPI, Uvicorn
- Authentication: PyJWT, bcrypt, OAuth2 password flow
- Validation: Pydantic
- Database: PostgreSQL, SQLAlchemy, psycopg
- Configuration: python-dotenv
- Testing: Pytest, FastAPI TestClient, HTTPX

## Features

- Register a user with a unique username and a password containing 8 to 40 characters.
- Store passwords as bcrypt hashes rather than plain text.
- Authenticate a username and password.
- Generate and decode signed JWT access tokens.
- Retrieve the logged-in user's profile with a bearer token.
- Validate duplicate usernames and incorrect credentials with explicit HTTP errors.
- Health and welcome endpoints for basic service checks.

## Architecture

The FastAPI application starts in `app/main.py`, registers the route modules, and creates database tables from SQLAlchemy metadata. Authentication routes validate requests, use service functions to create or authenticate users, and delegate password and JWT operations to `auth_service.py`.

PostgreSQL stores users through the `UserORM` model. A database session is created for each request and closed afterward. Protected routes use OAuth2 bearer authentication, decode the JWT username, and load the corresponding database record.

```text
HTTP request
    |
    v
FastAPI route
    |
    v
Pydantic schema + SQLAlchemy session
    |
    v
Service layer
    |
    +--> bcrypt password hashing/verification
    +--> JWT generation/decoding
    +--> user database operations
    |
    v
PostgreSQL
```

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Return a welcome message |
| `GET` | `/health` | Return service health status |
| `POST` | `/auth/register` | Register a new user |
| `POST` | `/auth/login` | Authenticate and return a JWT |
| `GET` | `/users/me` | Return the authenticated user's profile |

## Setup

1. Install Python 3.12 and PostgreSQL.

2. Clone the repository and enter the project directory:

```bash
git clone https://github.com/Shravan157/authentication_using_jwt.git
cd authentication_using_jwt
```

3. Install dependencies with uv:

```bash
uv sync
```

4. Copy the environment template and update the values:

```bash
cp .env.example .env
```

Configure these variables:

```dotenv
DATABASE_URL=postgresql+psycopg://postgres:change-me@localhost:5432/auth_db
TEST_DATABASE_URL=postgresql+psycopg://postgres:change-me@localhost:5432/auth_test_db
EXPIRE_TIME=30
ALGORITHM=HS256
SECRET_KEY=replace-with-a-long-random-secret
```

`DATABASE_URL` points to the application database. `TEST_DATABASE_URL` points to a separate database used by the test suite. `EXPIRE_TIME` is the JWT lifetime in minutes.

5. Create the PostgreSQL application and test databases. The application calls `Base.metadata.create_all()` at startup, so it creates the user table when it starts if it does not already exist.

6. Start the API:

```bash
uv run uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the interactive Swagger UI.

## Usage

Register a user:

```bash
curl -X POST "http://127.0.0.1:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"correct-horse-123"}'
```

Log in using form data:

```bash
curl -X POST "http://127.0.0.1:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=alice&password=correct-horse-123"
```

The login response contains `access_token` and `token_type`. Use the token as a bearer token:

```bash
curl "http://127.0.0.1:8000/users/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Testing

Run the complete test suite:

```bash
uv run pytest
```

The suite contains 14 tests across three areas:

### Authentication Service Tests

`app/tests/test_auth_service.py` verifies the security helpers directly:

- Password hashing does not return the original password.
- `verify_password()` accepts the correct password.
- `verify_password()` rejects an incorrect password.
- A generated JWT contains and returns the username through `decode_access_token()`.

These tests cover pure security behavior without HTTP requests or database persistence.

### User Service Tests

`app/tests/test_user_service.py` verifies database-backed service methods:

- `get_user_by_username()` returns the correct user.
- `authenticate_user()` accepts the correct password.
- `authenticate_user()` rejects an incorrect password.
- User creation stores a hashed password.

The tests use an actual SQLAlchemy session connected to the test database.

### API Tests

`app/tests/test_auth_api.py` uses FastAPI's `TestClient` to exercise complete HTTP flows:

- Successful registration with a `201` response.
- Duplicate registration with a `409` response.
- Successful login with an access token.
- Retrieval of the authenticated user with `/users/me`.
- Unauthorized access when no bearer token is supplied.
- Login rejection for an incorrect password.
- The `/health` endpoint.

API requests do not connect to the application's normal database. `conftest.py` replaces the `get_db` dependency with a test database session.

### Pytest Fixtures and Test Isolation

`app/tests/conftest.py` provides:

- `create_schema_once`: a session-scoped, autouse fixture that creates all SQLAlchemy tables once before tests and drops them after the test session.
- `db_session`: a function-scoped database fixture that opens a connection and transaction for each test, creates a SQLAlchemy session bound to that connection, and rolls the transaction back afterward.
- `client`: a function-scoped FastAPI fixture that overrides `get_db`, creates a `TestClient`, yields it to the test, and clears dependency overrides afterward.

The transaction and dependency-overrides setup keeps database changes and FastAPI dependency state isolated between tests.

## Project Structure

```text
app/
  config.py             Environment variable loading
  database.py           SQLAlchemy engine and database session
  main.py               FastAPI application entry point
  models/               SQLAlchemy database models
  routes/               API route modules
  schemas/              Pydantic request and response models
  services/             Authentication and user operations
  tests/                Pytest fixtures and test modules
.env.example            Example environment configuration
pyproject.toml          Project metadata and dependencies
uv.lock                 Locked dependency versions
```


uv add alembic 

alembic init migrations

Inside the env.py file 
-> target_metadata = Base.metadata
-> config = context.config

-> config.set_main_option(
	"sqlalchemy.url",
	settings.database.url.get_secret_value().replace("%","%%")
)


alembic.current

alembic revision --autogenerate -m "initial_schema"

alembic upgrade head

## Known Limitations

- The application does not implement refresh tokens or JWT revocation.
- There is no account lockout or rate limiting for repeated login attempts.
