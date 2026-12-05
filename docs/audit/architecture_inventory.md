# AUREN Architecture Inventory

## Platform Overview
- **Backend**: Go (`cmd/`, `internal/handler/`, `internal/application/service/`, `internal/application/repository/`, `internal/router/`, `internal/types/`)
- **Frontend**: Vue 3 + TypeScript + Vite + TDesign (`frontend/src/views/`, `frontend/src/components/`, `frontend/src/router/`)
- **Docreader**: Python gRPC/HTTP service (`docreader/`) for PDF, DOCX, XLSX, CSV, MD, TXT, JSON parsing & chunking
- **MCP Server**: Python (`mcp-server/auren_mcp_server.py`)
- **Database**: PostgreSQL 16 + pgvector + PostGIS (`auren-postgres`, database `WeKnora`)
- **Cache/Queue**: Redis (`auren-redis`) + Asynq background workers
- **Docker Services**: `auren-app` (Go API :8088), `auren-frontend` (Nginx :80), `auren-postgres`, `auren-redis`, `auren-docreader`
