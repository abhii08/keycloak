# FastAPI + Keycloak + Postgres Starter

A production-ready FastAPI application with Keycloak authentication and PostgreSQL database, all running in Docker.

## Features

- **FastAPI** - Modern Python web framework
- **Keycloak** - Enterprise-grade authentication and authorization
- **PostgreSQL** - Reliable relational database
- **SQLAlchemy** - ORM for database operations
- **Alembic** - Database migrations
- **Docker Compose** - Easy deployment and development

## Project Structure

```
.
├── app/
│   ├── main.py              # Application entrypoint
│   ├── config.py            # Configuration and environment variables
│   ├── database.py          # Database connection setup
│   ├── routers/             # API route handlers
│   │   ├── auth.py          # Authentication endpoints
│   │   ├── profile.py       # Protected profile endpoint
│   │   └── todos.py         # Todo CRUD endpoints
│   ├── services/            # Business logic
│   │   ├── auth.py          # Keycloak integration
│   │   └── todo.py          # Todo operations
│   ├── schemas/             # Pydantic models
│   │   └── todo.py          # Todo schemas
│   ├── models/              # SQLAlchemy models
│   │   └── todo.py          # Todo database model
│   └── alembic/             # Database migrations
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── .env
```

## Quick Start

### 1. Clone and Setup

```bash
# Copy environment variables
cp .env.example .env

# Start all services
docker-compose up --build
```

### 2. Configure Keycloak

Once Keycloak is running, you need to set up a realm and client:

1. Access Keycloak admin console at `http://localhost:8080`
2. Login with credentials from `.env` (default: admin/admin123)
3. Create a new realm named `myrealm`
4. Create a new client:
   - Client ID: `fastapi-client`
   - Client Protocol: `openid-connect`
   - Access Type: `confidential`
   - Valid Redirect URIs: `*`
   - Save and copy the client secret from the Credentials tab
5. Update `.env` with the actual `KEYCLOAK_CLIENT_SECRET`
6. Create a test user in the Users section
7. Restart FastAPI service: `docker-compose restart fastapi`

### 3. Test the API

Access the interactive API documentation at `http://localhost:8000/docs`

## API Endpoints

### Authentication

- `POST /auth/login` - Login with username and password
- `POST /auth/refresh` - Refresh access token
- `POST /auth/logout` - Logout user

### Profile (Protected)

- `GET /profile/me` - Get current user profile (requires authentication)

### Todos (Protected)

- `GET /todos/` - List all todos
- `POST /todos/` - Create a new todo
- `GET /todos/{id}` - Get a specific todo
- `PUT /todos/{id}` - Update a todo
- `DELETE /todos/{id}` - Delete a todo

## Usage Example

### 1. Login

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "your-username", "password": "your-password"}'
```

Response:
```json
{
  "access_token": "eyJhbGc...",
  "refresh_token": "eyJhbGc...",
  "token_type": "bearer"
}
```

### 2. Access Protected Endpoint

```bash
curl -X GET "http://localhost:8000/profile/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 3. Create a Todo

```bash
curl -X POST "http://localhost:8000/todos/" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My First Todo",
    "description": "This is a test todo",
    "completed": false
  }'
```

## Database Migrations

```bash
# Generate a new migration
docker-compose exec fastapi alembic revision --autogenerate -m "description"

# Apply migrations
docker-compose exec fastapi alembic upgrade head

# Rollback migration
docker-compose exec fastapi alembic downgrade -1
```

## Development

The FastAPI application has hot-reload enabled. Simply edit files in the `app/` directory and changes will be reflected automatically.

## Environment Variables

Key configuration options in `.env`:

- `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD` - PostgreSQL credentials
- `KEYCLOAK_ADMIN`, `KEYCLOAK_ADMIN_PASSWORD` - Keycloak admin credentials
- `KEYCLOAK_SERVER_URL` - Keycloak server URL
- `KEYCLOAK_REALM` - Keycloak realm name
- `KEYCLOAK_CLIENT_ID`, `KEYCLOAK_CLIENT_SECRET` - OAuth2 client credentials

## Troubleshooting

### Keycloak not starting

Wait for PostgreSQL to be ready. The healthcheck should handle this automatically.

### Authentication errors

1. Verify Keycloak realm and client are configured correctly
2. Ensure `KEYCLOAK_CLIENT_SECRET` matches the value in Keycloak admin console
3. Check that the user exists in Keycloak

### Database connection errors

1. Verify PostgreSQL is running: `docker-compose ps`
2. Check database credentials in `.env`
3. Ensure database name matches in all configurations

## Production Considerations

Before deploying to production:

1. Change all default passwords in `.env`
2. Use proper SSL certificates
3. Configure Keycloak in production mode (remove `start-dev`)
4. Set up proper CORS policies
5. Enable rate limiting
6. Use separate databases for Keycloak and application
7. Implement proper logging and monitoring
8. Use secrets management (e.g., Docker secrets, Vault)