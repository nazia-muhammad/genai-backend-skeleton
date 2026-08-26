# GenAI Backend Skeleton – Cloud Readiness Findings

## Finding 1 – Foreign Key Type Mismatch

Status: Verified finding – not fixed yet.

`notes.org_id` and `notes.workspace_id` are defined as Integer in the current Note model/migration, while `organizations.id` and `workspaces.id` use String UUIDs.

This needs to be reviewed and corrected before PostgreSQL migration because PostgreSQL enforces data types more strictly than SQLite.

## Finding 2 – Migration Chain Requires Review

Status: Verified investigation – not fixed yet.

The existing Alembic migration history contains a destructive schema-reset pattern.

Migration `c22408131a4d` drops the existing `users` and `notes` tables during upgrade.

The following migration `6d6c5af8f647` recreates `users`, `notes`, `quotas`, and adds the tenancy tables.

This migration sequence must be reviewed before running the full migration chain against a fresh cloud/PostgreSQL database.

## Additional Finding – Membership User ID Type

Status: Verified finding – not fixed yet.

In migration `6d6c5af8f647`, `users.id` is Integer while `memberships.user_id` is defined as String.

This type relationship should also be reviewed before PostgreSQL migration.
