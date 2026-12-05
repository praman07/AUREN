# Enterprise Architecture & Infrastructure Specification

> **[SYNTHETIC DEMONSTRATION MATERIAL]**

## Core Services
- **API Gateway & Core**: Go (Gin) on port 8088.
- **Frontend**: Vue 3 + TypeScript + TDesign served via Nginx.
- **Database**: PostgreSQL 16 with `pgvector` and `PostGIS`.
- **Document Pipeline**: Python `docreader` service for PDF, DOCX, XLSX, CSV, Markdown, and JSON.
- **Queue**: Redis + Asynq for asynchronous chunking and embedding.
