# GenAI Backend Skeleton – Current Architecture

```mermaid
flowchart TD
    A[Client / Postman / Swagger] --> B[FastAPI app.main:app]
    B --> C[Middleware]
    C --> C1[Request ID + Logging]
    C --> C2[Rate Limiting]
    C --> D[Authentication / Authorization]
    D --> D1[JWT Authentication]
    D --> D2[Organization Membership]
    D --> D3[RBAC]
    D --> E[API Routes]
    E --> E1[Auth]
    E --> E2[Users]
    E --> E3[Notes]
    E --> E4[Workspaces]
    E --> E5[Memberships]
    E --> F[SQLAlchemy ORM]
    F --> G[(SQLite notes.db)]
    E --> H[Daily Quota]
    I[Alembic] --> G
```

## Current Implementation

This diagram represents the backend as it currently exists.

PostgreSQL and DigitalOcean infrastructure are intentionally not shown because they have not been implemented yet.
