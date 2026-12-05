# AUREN Enterprise Seeding Strategy

1. **Idempotency**: Deterministic UUIDs/IDs and `ON CONFLICT DO NOTHING` / API existence checks; never overwrite existing owner (`pramanbhogal13@gmail.com`) or existing tenant.
2. **Real Auth & APIs**: Use Go/bcrypt password hashing for users; use `/api/v1/knowledge-bases/:id/knowledge/file` (real Docreader + chunking + pgvector embedding pipeline) for documents.
3. **Synthetic Labeling**: Mark synthetic demonstration records (agents, automations, audit logs, historical runs) clearly in metadata/descriptions.
4. **Verification**: Query Postgres counts, test RAG semantic search via API, verify frontend pages, and run `make seed-enterprise` (with `--dry-run` support).
