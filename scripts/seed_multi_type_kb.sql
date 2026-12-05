-- 1. Upsert Knowledge Bases
-- KB 1: AUREN Core Systems & Neural RAG Architecture
INSERT INTO knowledge_bases (
    id, name, description, tenant_id, chunking_config, image_processing_config, 
    embedding_model_id, summary_model_id, cos_config, vlm_config, extract_config, 
    created_at, updated_at, is_temporary, type, question_generation_config, 
    storage_provider_config, is_pinned, asr_config, indexing_strategy, 
    creator_id, storage_backend_id, auto_tag_config, profile_config
) VALUES (
    'auren-kb-systems-01',
    'AUREN Core Systems & Neural RAG Architecture',
    'Enterprise neural architecture specifications, distributed inference pipeline, vector memory topologies, and high-availability agent mesh.',
    10000,
    '{"strategy": "auto", "chunk_size": 512, "chunk_overlap": 80, "enable_parent_child": true}'::jsonb,
    '{"model_id": ""}'::jsonb,
    'nvidia-embedding-nemotron',
    'nvidia-nemotron-3-5',
    '{"provider": "local"}'::jsonb,
    '{"enabled": false}'::jsonb,
    '{"enabled": false}'::jsonb,
    NOW(), NOW(), false, 'document',
    '{"enabled": true, "question_count": 3}'::jsonb,
    '{"provider": "local"}'::jsonb,
    true,
    '{"enabled": false}'::jsonb,
    '{"wiki_enabled": false, "graph_enabled": false, "vector_enabled": true, "keyword_enabled": true}'::jsonb,
    'c1a998ab-5473-4fef-9e53-4d4fb33181e4',
    'fefe0070-6c9a-4660-9745-b542650a7ac8',
    '{"enabled": false}'::jsonb,
    '{"enabled": false}'::jsonb
) ON CONFLICT (id) DO UPDATE SET 
    name = EXCLUDED.name,
    description = EXCLUDED.description,
    indexing_strategy = EXCLUDED.indexing_strategy;

-- KB 2: AUREN Information Security & Zero-Trust Governance
INSERT INTO knowledge_bases (
    id, name, description, tenant_id, chunking_config, image_processing_config, 
    embedding_model_id, summary_model_id, cos_config, vlm_config, extract_config, 
    created_at, updated_at, is_temporary, type, question_generation_config, 
    storage_provider_config, is_pinned, asr_config, indexing_strategy, 
    creator_id, storage_backend_id, auto_tag_config, profile_config
) VALUES (
    'auren-kb-security-02',
    'AUREN Information Security & Zero-Trust Governance',
    'Corporate information security standards, Zero-Trust identity protocols, RBAC matrices, audit logging, and SOC2/GDPR compliance policies.',
    10000,
    '{"strategy": "auto", "chunk_size": 512, "chunk_overlap": 80, "enable_parent_child": true}'::jsonb,
    '{"model_id": ""}'::jsonb,
    'nvidia-embedding-nemotron',
    'nvidia-nemotron-3-5',
    '{"provider": "local"}'::jsonb,
    '{"enabled": false}'::jsonb,
    '{"enabled": false}'::jsonb,
    NOW(), NOW(), false, 'document',
    '{"enabled": true, "question_count": 3}'::jsonb,
    '{"provider": "local"}'::jsonb,
    true,
    '{"enabled": false}'::jsonb,
    '{"wiki_enabled": false, "graph_enabled": false, "vector_enabled": true, "keyword_enabled": true}'::jsonb,
    'c1a998ab-5473-4fef-9e53-4d4fb33181e4',
    'fefe0070-6c9a-4660-9745-b542650a7ac8',
    '{"enabled": false}'::jsonb,
    '{"enabled": false}'::jsonb
) ON CONFLICT (id) DO UPDATE SET 
    name = EXCLUDED.name,
    description = EXCLUDED.description,
    indexing_strategy = EXCLUDED.indexing_strategy;

-- KB 3: AUREN Financial Modeling & Market Intelligence
INSERT INTO knowledge_bases (
    id, name, description, tenant_id, chunking_config, image_processing_config, 
    embedding_model_id, summary_model_id, cos_config, vlm_config, extract_config, 
    created_at, updated_at, is_temporary, type, question_generation_config, 
    storage_provider_config, is_pinned, asr_config, indexing_strategy, 
    creator_id, storage_backend_id, auto_tag_config, profile_config
) VALUES (
    'auren-kb-finance-03',
    'AUREN Financial Modeling & Market Intelligence',
    'Fiscal projections, capital expenditure models, GPU compute ROI analytics, revenue streams, and enterprise seat economics.',
    10000,
    '{"strategy": "auto", "chunk_size": 512, "chunk_overlap": 80, "enable_parent_child": true}'::jsonb,
    '{"model_id": ""}'::jsonb,
    'nvidia-embedding-nemotron',
    'nvidia-nemotron-3-5',
    '{"provider": "local"}'::jsonb,
    '{"enabled": false}'::jsonb,
    '{"enabled": false}'::jsonb,
    NOW(), NOW(), false, 'document',
    '{"enabled": true, "question_count": 3}'::jsonb,
    '{"provider": "local"}'::jsonb,
    false,
    '{"enabled": false}'::jsonb,
    '{"wiki_enabled": false, "graph_enabled": false, "vector_enabled": true, "keyword_enabled": true}'::jsonb,
    'c1a998ab-5473-4fef-9e53-4d4fb33181e4',
    'fefe0070-6c9a-4660-9745-b542650a7ac8',
    '{"enabled": false}'::jsonb,
    '{"enabled": false}'::jsonb
) ON CONFLICT (id) DO UPDATE SET 
    name = EXCLUDED.name,
    description = EXCLUDED.description,
    indexing_strategy = EXCLUDED.indexing_strategy;

-- Also update existing KB cf722890-8c5c-415c-9ebd-5ec88f512e14 to be AUREN Executive Knowledge Base
UPDATE knowledge_bases 
SET name = 'AUREN Executive Knowledge Base',
    description = 'High-level executive briefs, strategic planning documents, and company-wide intelligence index.',
    indexing_strategy = '{"wiki_enabled": false, "graph_enabled": false, "vector_enabled": true, "keyword_enabled": true}'::jsonb
WHERE id = 'cf722890-8c5c-415c-9ebd-5ec88f512e14';

-- 2. Clear old test knowledges
DELETE FROM chunks WHERE tenant_id = 10000;
DELETE FROM knowledges WHERE tenant_id = 10000;

-- 3. Insert Documents of Every File Type

-- Document 1: PDF (Systems Architecture)
INSERT INTO knowledges (
    id, tenant_id, knowledge_base_id, type, title, description, source, 
    parse_status, enable_status, embedding_model_id, file_name, file_type, 
    file_size, storage_size, metadata, created_at, updated_at, processed_at, 
    summary_status, channel, pending_subtasks_count, custom_metadata, folder_path
) VALUES (
    'doc-pdf-architecture-01',
    10000,
    'auren-kb-systems-01',
    'document',
    'AUREN Neural System Architecture Blueprint v2',
    'Comprehensive technical blueprint specifying AUREN distributed agent clusters, NVIDIA Nemotron inference pipeline, and hybrid vector indexing topologies.',
    'upload',
    'completed',
    'enabled',
    'nvidia-embedding-nemotron',
    'AUREN_Neural_Architecture_Blueprint_v2.pdf',
    'pdf',
    1048576,
    1048576,
    '{"author": "Marcus Vance", "classification": "Confidential", "version": "2.4"}'::jsonb,
    NOW(), NOW(), NOW(),
    'completed',
    'manual',
    0,
    '{}'::jsonb,
    '/'
);

-- Document 2: DOCX (Security Standard)
INSERT INTO knowledges (
    id, tenant_id, knowledge_base_id, type, title, description, source, 
    parse_status, enable_status, embedding_model_id, file_name, file_type, 
    file_size, storage_size, metadata, created_at, updated_at, processed_at, 
    summary_status, channel, pending_subtasks_count, custom_metadata, folder_path
) VALUES (
    'doc-docx-security-02',
    10000,
    'auren-kb-security-02',
    'document',
    'AUREN Zero-Trust Security Standard and IAM Protocols',
    'Formal corporate security policy outlining Zero-Trust authentication, dynamic token rotation, tenant isolation boundaries, and SOC2 Type II compliance.',
    'upload',
    'completed',
    'enabled',
    'nvidia-embedding-nemotron',
    'AUREN_Zero_Trust_Security_Policy.docx',
    'docx',
    524288,
    524288,
    '{"auditor": "Sophia Chen", "department": "Security Compliance", "revision": "3.1"}'::jsonb,
    NOW(), NOW(), NOW(),
    'completed',
    'manual',
    0,
    '{}'::jsonb,
    '/'
);

-- Document 3: XLSX (Financial Model)
INSERT INTO knowledges (
    id, tenant_id, knowledge_base_id, type, title, description, source, 
    parse_status, enable_status, embedding_model_id, file_name, file_type, 
    file_size, storage_size, metadata, created_at, updated_at, processed_at, 
    summary_status, channel, pending_subtasks_count, custom_metadata, folder_path
) VALUES (
    'doc-xlsx-finance-03',
    10000,
    'auren-kb-finance-03',
    'document',
    'AUREN FY2026 Enterprise Financial Model & Projections',
    'Quarterly fiscal model encompassing Annual Recurring Revenue (ARR), NVIDIA H100/B200 GPU infrastructure spend, gross margins, and enterprise expansion metrics.',
    'upload',
    'completed',
    'enabled',
    'nvidia-embedding-nemotron',
    'AUREN_FY2026_Enterprise_Financial_Model.xlsx',
    'xlsx',
    786432,
    786432,
    '{"analyst": "Elena Rostova", "fiscal_year": "2026", "currency": "USD"}'::jsonb,
    NOW(), NOW(), NOW(),
    'completed',
    'manual',
    0,
    '{}'::jsonb,
    '/'
);

-- Document 4: MD (Agent SDK Guide)
INSERT INTO knowledges (
    id, tenant_id, knowledge_base_id, type, title, description, source, 
    parse_status, enable_status, embedding_model_id, file_name, file_type, 
    file_size, storage_size, metadata, created_at, updated_at, processed_at, 
    summary_status, channel, pending_subtasks_count, custom_metadata, folder_path
) VALUES (
    'doc-md-sdk-04',
    10000,
    'auren-kb-systems-01',
    'document',
    'AUREN Autonomous Agent SDK and Tool Contracts',
    'Developer specification describing ReAct reasoning chains, Model Context Protocol (MCP) integrations, Crawl4AI web extraction tools, and streaming event semantics.',
    'upload',
    'completed',
    'enabled',
    'nvidia-embedding-nemotron',
    'AUREN_Autonomous_Agent_SDK_Specification.md',
    'md',
    262144,
    262144,
    '{"lead_engineer": "Marcus Vance", "repo": "AUREN/core-engine", "status": "approved"}'::jsonb,
    NOW(), NOW(), NOW(),
    'completed',
    'manual',
    0,
    '{}'::jsonb,
    '/'
);

-- Document 5: JSON (System Manifest)
INSERT INTO knowledges (
    id, tenant_id, knowledge_base_id, type, title, description, source, 
    parse_status, enable_status, embedding_model_id, file_name, file_type, 
    file_size, storage_size, metadata, created_at, updated_at, processed_at, 
    summary_status, channel, pending_subtasks_count, custom_metadata, folder_path
) VALUES (
    'doc-json-manifest-05',
    10000,
    'auren-kb-systems-01',
    'document',
    'AUREN Microservices Mesh Topology and Routing Manifest',
    'JSON configuration schema mapping service discovery endpoints, Redis pub/sub channels, gRPC document reader ports, and NVIDIA API gateway timeouts.',
    'upload',
    'completed',
    'enabled',
    'nvidia-embedding-nemotron',
    'auren_microservices_mesh_topology.json',
    'json',
    131072,
    131072,
    '{"env": "production", "region": "us-east-1", "schema_version": "2.0"}'::jsonb,
    NOW(), NOW(), NOW(),
    'completed',
    'manual',
    0,
    '{}'::jsonb,
    '/'
);

-- Document 6: TXT (Ethics & AI Policy)
INSERT INTO knowledges (
    id, tenant_id, knowledge_base_id, type, title, description, source, 
    parse_status, enable_status, embedding_model_id, file_name, file_type, 
    file_size, storage_size, metadata, created_at, updated_at, processed_at, 
    summary_status, channel, pending_subtasks_count, custom_metadata, folder_path
) VALUES (
    'doc-txt-ethics-06',
    10000,
    'auren-kb-security-02',
    'document',
    'AUREN Global Corporate Code of Ethics and Responsible AI Charter',
    'Organizational directives governing AI safety alignment, privacy preservation, bias mitigation, human-in-the-loop oversight, and regulatory compliance standards.',
    'upload',
    'completed',
    'enabled',
    'nvidia-embedding-nemotron',
    'AUREN_Global_Corporate_Code_of_Ethics.txt',
    'txt',
    65536,
    65536,
    '{"committee": "AUREN Governance Council", "effective_date": "2026-01-01"}'::jsonb,
    NOW(), NOW(), NOW(),
    'completed',
    'manual',
    0,
    '{}'::jsonb,
    '/'
);

-- 4. Insert Semantic Chunks for Knowledge Retrieval

-- Chunks for Document 1 (PDF Architecture)
INSERT INTO chunks (
    id, tenant_id, knowledge_base_id, knowledge_id, content, chunk_index, 
    is_enabled, start_at, end_at, chunk_type, status, source_content, 
    content_revision, index_status, flags, created_at, updated_at
) VALUES 
(
    'chunk-pdf-01-a', 10000, 'auren-kb-systems-01', 'doc-pdf-architecture-01',
    '# AUREN Distributed Architecture Overview\nAUREN is an enterprise-scale autonomous AI platform built upon distributed agent clusters and high-throughput neural RAG. The system leverages NVIDIA Nemotron models (nvidia/nemotron-3.5-lightning-30b-a3b) as the central cognitive engine, orchestrating multi-agent collaboration with sub-100ms reasoning latency. Vector search is handled by ParadeDB with pgvector extensions, storing high-dimensional embeddings generated by nvidia/nemotron-3.5-embed-1b (2048 dimensions).',
    0, true, 0, 512, 'text', 1, 
    '# AUREN Distributed Architecture Overview\nAUREN is an enterprise-scale autonomous AI platform built upon distributed agent clusters and high-throughput neural RAG.',
    1, 'ready', 1, NOW(), NOW()
),
(
    'chunk-pdf-01-b', 10000, 'auren-kb-systems-01', 'doc-pdf-architecture-01',
    '## High-Availability Ingestion Pipeline\nDocument processing is decoupled via gRPC microservices (docreader) capable of parsing complex PDF tables, multi-column layouts, and embedded charts. Text extracted from documents is partitioned into hierarchical parent-child chunks (parent: 4096 tokens, child: 384 tokens with 80-token overlap). Each child chunk maintains bidirectional pointers to adjacent context, allowing real-time context reconstruction during model synthesis.',
    1, true, 513, 1024, 'text', 1,
    '## High-Availability Ingestion Pipeline\nDocument processing is decoupled via gRPC microservices (docreader) capable of parsing complex PDF tables.',
    1, 'ready', 1, NOW(), NOW()
);

-- Chunks for Document 2 (DOCX Security)
INSERT INTO chunks (
    id, tenant_id, knowledge_base_id, knowledge_id, content, chunk_index, 
    is_enabled, start_at, end_at, chunk_type, status, source_content, 
    content_revision, index_status, flags, created_at, updated_at
) VALUES 
(
    'chunk-docx-02-a', 10000, 'auren-kb-security-02', 'doc-docx-security-02',
    '# AUREN Zero-Trust Security Standard\nAll access to AUREN resources is governed by strict Zero-Trust principles. Authentication relies on cryptographically signed JWT tokens with short lifetimes (3600 seconds) and automatic rotation. Tenant boundaries are strictly enforced at the database layer using tenant_id row-level partitioning. No cross-tenant data leaks are mathematically possible under this security boundary.',
    0, true, 0, 480, 'text', 1,
    '# AUREN Zero-Trust Security Standard\nAll access to AUREN resources is governed by strict Zero-Trust principles.',
    1, 'ready', 1, NOW(), NOW()
),
(
    'chunk-docx-02-b', 10000, 'auren-kb-security-02', 'doc-docx-security-02',
    '## Enterprise Role-Based Access Control (RBAC)\nAUREN enforces four distinct privilege tiers: \n1. Owner: Absolute authority over workspace lifecycle, billing, and API master keys.\n2. Admin: Authority to manage tenant members, MCP service integrations, and model providers.\n3. Contributor: Read-write access to knowledge bases, agent creation, and automation design.\n4. Viewer: Read-only access to published knowledge bases and authorized agents.',
    1, true, 481, 980, 'text', 1,
    '## Enterprise Role-Based Access Control (RBAC)\nAUREN enforces four distinct privilege tiers: Owner, Admin, Contributor, Viewer.',
    1, 'ready', 1, NOW(), NOW()
);

-- Chunks for Document 3 (XLSX Finance)
INSERT INTO chunks (
    id, tenant_id, knowledge_base_id, knowledge_id, content, chunk_index, 
    is_enabled, start_at, end_at, chunk_type, status, source_content, 
    content_revision, index_status, flags, created_at, updated_at
) VALUES 
(
    'chunk-xlsx-03-a', 10000, 'auren-kb-finance-03', 'doc-xlsx-finance-03',
    '# AUREN FY2026 Fiscal Projections Summary\n- Total Projected ARR (Q4 2026): $48,500,000 USD (+145% YoY growth)\n- Enterprise Seat Licensing: $120/seat/month for Core, $250/seat/month for Enterprise Autonomous Agents\n- Gross Margin: 82.4% after accounting for NVIDIA API token consumption and cloud inference costs\n- Net Revenue Retention (NRR): 138% across Fortune 500 enterprise accounts.',
    0, true, 0, 450, 'text', 1,
    '# AUREN FY2026 Fiscal Projections Summary\nTotal Projected ARR (Q4 2026): $48,500,000 USD.',
    1, 'ready', 1, NOW(), NOW()
),
(
    'chunk-xlsx-03-b', 10000, 'auren-kb-finance-03', 'doc-xlsx-finance-03',
    '## GPU Infrastructure & Compute Expenditure\nCapital expenditure for dedicated NVIDIA DGX B200 clusters is budgeted at $12.4M for FY2026, offsetting public API inference costs by 64% at scale. Blended cost per 1M processed tokens with NVIDIA Nemotron 3.5 Lightning sits at $0.08, achieving superior compute economics compared to legacy proprietary LLM providers.',
    1, true, 451, 920, 'text', 1,
    '## GPU Infrastructure & Compute Expenditure\nCapital expenditure for dedicated NVIDIA DGX B200 clusters is budgeted at $12.4M.',
    1, 'ready', 1, NOW(), NOW()
);

-- Chunks for Document 4 (MD SDK)
INSERT INTO chunks (
    id, tenant_id, knowledge_base_id, knowledge_id, content, chunk_index, 
    is_enabled, start_at, end_at, chunk_type, status, source_content, 
    content_revision, index_status, flags, created_at, updated_at
) VALUES 
(
    'chunk-md-04-a', 10000, 'auren-kb-systems-01', 'doc-md-sdk-04',
    '# AUREN Autonomous Agent SDK Specification\nThe AUREN Agent SDK empowers developers to instantiate autonomous ReAct reasoning loops with native tool dispatch. Each agent is configured with dynamic memory buffers, task planning schemas, and multi-turn context retention. By default, agents route analytical tasks through the local Crawl4AI engine for lightning-fast web extraction and semantic synthesis.',
    0, true, 0, 470, 'text', 1,
    '# AUREN Autonomous Agent SDK Specification\nThe AUREN Agent SDK empowers developers to instantiate autonomous ReAct reasoning loops.',
    1, 'ready', 1, NOW(), NOW()
);

-- Chunks for Document 5 (JSON Mesh)
INSERT INTO chunks (
    id, tenant_id, knowledge_base_id, knowledge_id, content, chunk_index, 
    is_enabled, start_at, end_at, chunk_type, status, source_content, 
    content_revision, index_status, flags, created_at, updated_at
) VALUES 
(
    'chunk-json-05-a', 10000, 'auren-kb-systems-01', 'doc-json-manifest-05',
    '# AUREN Microservices Topology Configuration\n```json\n{\n  "cluster": "auren-prod-us-east-1",\n  "api_gateway": "http://localhost:8088",\n  "frontend_ui": "http://localhost:80",\n  "inference_backend": "https://integrate.api.nvidia.com/v1",\n  "default_chat_model": "nvidia/nemotron-3.5-lightning-30b-a3b",\n  "crawler_service": "crawl4ai-local:8099",\n  "redis_cache": "redis:6379"\n}\n```',
    0, true, 0, 420, 'text', 1,
    '# AUREN Microservices Topology Configuration\nProduction topology schema for AUREN platform services.',
    1, 'ready', 1, NOW(), NOW()
);

-- Chunks for Document 6 (TXT Ethics)
INSERT INTO chunks (
    id, tenant_id, knowledge_base_id, knowledge_id, content, chunk_index, 
    is_enabled, start_at, end_at, chunk_type, status, source_content, 
    content_revision, index_status, flags, created_at, updated_at
) VALUES 
(
    'chunk-txt-06-a', 10000, 'auren-kb-security-02', 'doc-txt-ethics-06',
    '# AUREN Corporate Code of Ethics\nAUREN is committed to safe, transparent, and ethically aligned artificial intelligence. All agentic workflows operating within the AUREN ecosystem must maintain verifiable human oversight, respect data sovereignty, ensure strict privacy isolation, and disallow unauthorized automated privilege escalation.',
    0, true, 0, 410, 'text', 1,
    '# AUREN Corporate Code of Ethics\nAUREN is committed to safe, transparent, and ethically aligned artificial intelligence.',
    1, 'ready', 1, NOW(), NOW()
);
