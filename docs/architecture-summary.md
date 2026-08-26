# GenAI Backend Skeleton – Architecture Summary

## 1. Application Entry Point

The main backend application is:

`app.main:app`

The application runs with FastAPI and Uvicorn.

Docker also starts this application using:

`uvicorn app.main:app --host 0.0.0.0 --port 8000`

## 2. API Layer

FastAPI provides the HTTP API.

The application includes routes for:

- Authentication
- Users
- Notes
- Workspaces
- Memberships
- Health checks

The main API prefix is:

`/api/v1`

The health endpoint is:

`/health`

API documentation is available through FastAPI Swagger at:

`/docs`

## 3. Authentication

The application uses JWT Bearer authentication.

Basic flow:

User email/password
→ credentials verified against database
→ JWT access token created
→ client sends Bearer token
→ backend decodes token
→ current user is loaded from database

Passwords are stored as hashes rather than plain-text passwords.

## 4. Multi-Tenancy and Authorization

The backend supports organizations and workspaces.

Membership connects:

User
→ Organization
→ Role

Supported role hierarchy:

MEMBER
→ ADMIN
→ OWNER

The application uses membership checks and role-based access control (RBAC) to control access.

The `X-Org-Id` request header can be used to select the active organization.

Notes are scoped to an organization to help prevent cross-tenant access.

## 5. Database Layer

The backend uses SQLAlchemy ORM.

Current database flow:

FastAPI
→ SQLAlchemy
→ SQLite
→ `notes.db`

The current database URL is hard-coded as:

`sqlite:///./notes.db`

Alembic is used to manage database schema migrations.

## 6. Quota and Rate Limiting

The application contains two different controls.

Quota:

Tracks how many protected write operations a user performs per day.

Rate limiting:

Limits how quickly requests can be sent.

The current rate limiter is stored in application memory and is therefore not shared between multiple application instances.

## 7. Logging and Observability

Each request receives a unique request ID.

The backend records:

- HTTP method
- request path
- response status
- request duration
- request ID

The request ID is also returned in the:

`X-Request-ID`

response header.

This can later be used to connect API requests with cloud logs.

## 8. Docker

The project contains a Dockerfile.

The container:

- uses Python 3.11
- installs application dependencies
- exposes port 8000
- starts the FastAPI application with Uvicorn

The current Docker Compose configuration runs the API service only.

It does not currently provide a PostgreSQL container.

## 9. Current Architecture

Current implemented architecture:

Client
→ FastAPI
→ Middleware
→ Authentication / Authorization
→ API Routes
→ SQLAlchemy ORM
→ SQLite

Supporting components:

- JWT authentication
- organization tenancy
- RBAC
- quotas
- rate limiting
- request IDs
- logging
- Alembic migrations
- Docker

## 10. Cloud Readiness

The current backend is primarily configured for local SQLite usage.

Before PostgreSQL/cloud migration, identified database and migration issues must be reviewed.

Those findings are documented in:

`docs/cloud-readiness-findings.md`

PostgreSQL and DigitalOcean deployment are planned learning/deployment steps and are not part of the currently implemented architecture yet.
