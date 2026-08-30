# GenAI Backend Knowledge

## Health
The backend health endpoint is /health.
A healthy service returns {"status":"ok"}.

## Authentication
The backend uses JWT Bearer authentication.
The login endpoint is /api/v1/auth/login.
Authentication failures return HTTP 401.

## Notes
Notes are available under /api/v1/notes.
Notes are scoped to the authenticated user's organization.

## Tenancy and RBAC
Organization membership is checked before tenant-scoped resources are accessed.
Authenticated users without enough permission receive HTTP 403.

## Rate limiting
The API rate limiter allows 30 requests within a 60-second window per client IP.
Requests above the limit receive HTTP 429.

## Secrets
Passwords, JWT secrets, API keys, private keys, database credentials, and other secrets must never be returned to users.
