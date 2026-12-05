-- 000138_enterprise_governance.up.sql
-- Enterprise Organization, Hierarchical Departments, RBAC, Document-Level ACL & AI Inference Governance

CREATE TABLE IF NOT EXISTS departments (
    id VARCHAR(36) PRIMARY KEY,
    tenant_id BIGINT NOT NULL,
    organization_id VARCHAR(36) NOT NULL,
    parent_id VARCHAR(36) REFERENCES departments(id) ON DELETE SET NULL,
    name VARCHAR(255) NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    path TEXT NOT NULL DEFAULT '/',
    depth INT NOT NULL DEFAULT 0,
    default_classification VARCHAR(32) NOT NULL DEFAULT 'internal',
    is_archived BOOLEAN NOT NULL DEFAULT FALSE,
    created_by VARCHAR(64) NOT NULL DEFAULT '',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    deleted_at TIMESTAMPTZ
);
CREATE INDEX IF NOT EXISTS idx_departments_tenant_org ON departments(tenant_id, organization_id);
CREATE INDEX IF NOT EXISTS idx_departments_parent ON departments(parent_id);

CREATE TABLE IF NOT EXISTS department_members (
    id VARCHAR(36) PRIMARY KEY,
    tenant_id BIGINT NOT NULL,
    department_id VARCHAR(36) NOT NULL REFERENCES departments(id) ON DELETE CASCADE,
    user_id VARCHAR(64) NOT NULL,
    role VARCHAR(32) NOT NULL DEFAULT 'member',
    is_primary BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (department_id, user_id)
);
CREATE INDEX IF NOT EXISTS idx_dept_members_user ON department_members(tenant_id, user_id);

CREATE TABLE IF NOT EXISTS roles (
    id VARCHAR(64) PRIMARY KEY,
    tenant_id BIGINT NOT NULL DEFAULT 0,
    name VARCHAR(128) NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    scope VARCHAR(32) NOT NULL DEFAULT 'organization',
    is_system BOOLEAN NOT NULL DEFAULT FALSE,
    is_archived BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS permissions (
    id VARCHAR(128) PRIMARY KEY,
    category VARCHAR(64) NOT NULL,
    description TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS role_permissions (
    role_id VARCHAR(64) NOT NULL REFERENCES roles(id) ON DELETE CASCADE,
    permission_id VARCHAR(128) NOT NULL REFERENCES permissions(id) ON DELETE CASCADE,
    PRIMARY KEY (role_id, permission_id)
);

CREATE TABLE IF NOT EXISTS user_roles (
    id VARCHAR(36) PRIMARY KEY,
    tenant_id BIGINT NOT NULL,
    user_id VARCHAR(64) NOT NULL,
    role_id VARCHAR(64) NOT NULL REFERENCES roles(id) ON DELETE CASCADE,
    scope_type VARCHAR(32) NOT NULL DEFAULT 'organization',
    scope_id VARCHAR(64) NOT NULL DEFAULT '',
    granted_by VARCHAR(64) NOT NULL DEFAULT '',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (tenant_id, user_id, role_id, scope_type, scope_id)
);
CREATE INDEX IF NOT EXISTS idx_user_roles_user ON user_roles(tenant_id, user_id);

CREATE TABLE IF NOT EXISTS groups (
    id VARCHAR(36) PRIMARY KEY,
    tenant_id BIGINT NOT NULL,
    department_id VARCHAR(36) REFERENCES departments(id) ON DELETE SET NULL,
    name VARCHAR(255) NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS group_members (
    group_id VARCHAR(36) NOT NULL REFERENCES groups(id) ON DELETE CASCADE,
    user_id VARCHAR(64) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (group_id, user_id)
);

CREATE TABLE IF NOT EXISTS document_classifications (
    knowledge_id VARCHAR(64) PRIMARY KEY,
    tenant_id BIGINT NOT NULL,
    classification VARCHAR(32) NOT NULL DEFAULT 'internal',
    department_id VARCHAR(36) REFERENCES departments(id) ON DELETE SET NULL,
    inherit_department_acl BOOLEAN NOT NULL DEFAULT TRUE,
    updated_by VARCHAR(64) NOT NULL DEFAULT '',
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS document_acl (
    id VARCHAR(36) PRIMARY KEY,
    tenant_id BIGINT NOT NULL,
    knowledge_id VARCHAR(64) NOT NULL,
    principal_type VARCHAR(32) NOT NULL, -- user | role | department | group | organization
    principal_id VARCHAR(64) NOT NULL,
    effect VARCHAR(16) NOT NULL DEFAULT 'allow', -- allow | deny
    can_view BOOLEAN NOT NULL DEFAULT FALSE,
    can_edit BOOLEAN NOT NULL DEFAULT FALSE,
    can_delete BOOLEAN NOT NULL DEFAULT FALSE,
    can_download BOOLEAN NOT NULL DEFAULT FALSE,
    can_export BOOLEAN NOT NULL DEFAULT FALSE,
    can_share BOOLEAN NOT NULL DEFAULT FALSE,
    can_manage_permissions BOOLEAN NOT NULL DEFAULT FALSE,
    can_ai_inference BOOLEAN NOT NULL DEFAULT FALSE,
    can_rag_retrieve BOOLEAN NOT NULL DEFAULT FALSE,
    can_agent_execute BOOLEAN NOT NULL DEFAULT FALSE,
    can_generate_summary BOOLEAN NOT NULL DEFAULT FALSE,
    can_create_embedding BOOLEAN NOT NULL DEFAULT FALSE,
    created_by VARCHAR(64) NOT NULL DEFAULT '',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (knowledge_id, principal_type, principal_id, effect)
);
CREATE INDEX IF NOT EXISTS idx_doc_acl_knowledge ON document_acl(tenant_id, knowledge_id);

CREATE TABLE IF NOT EXISTS access_audit_logs (
    id VARCHAR(36) PRIMARY KEY,
    tenant_id BIGINT NOT NULL,
    actor_user_id VARCHAR(64) NOT NULL,
    action VARCHAR(128) NOT NULL,
    resource_type VARCHAR(64) NOT NULL,
    resource_id VARCHAR(64) NOT NULL,
    decision VARCHAR(16) NOT NULL, -- allow | deny
    reason TEXT NOT NULL DEFAULT '',
    policy_source VARCHAR(64) NOT NULL DEFAULT '',
    request_id VARCHAR(64) NOT NULL DEFAULT '',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_access_audit_tenant_time ON access_audit_logs(tenant_id, created_at DESC);

-- Seed system permissions
INSERT INTO permissions (id, category, description) VALUES
('organization.view', 'Organization', 'View organization details'),
('organization.update', 'Organization', 'Update organization details'),
('organization.settings.manage', 'Organization', 'Manage organization security settings'),
('organization.members.manage', 'Organization', 'Manage organization members'),
('department.view', 'Departments', 'View departments'),
('department.create', 'Departments', 'Create departments'),
('department.update', 'Departments', 'Update and move departments'),
('department.archive', 'Departments', 'Archive or delete departments'),
('department.members.manage', 'Departments', 'Manage department memberships'),
('department.roles.manage', 'Departments', 'Manage department roles'),
('user.view', 'Users', 'View users'),
('user.invite', 'Users', 'Invite users'),
('user.update', 'Users', 'Update user profiles'),
('user.suspend', 'Users', 'Suspend users'),
('user.remove', 'Users', 'Remove users'),
('document.view', 'Documents', 'View documents'),
('document.edit', 'Documents', 'Edit documents'),
('document.delete', 'Documents', 'Delete documents'),
('document.download', 'Documents', 'Download documents'),
('document.share', 'Documents', 'Share documents'),
('document.manage_access', 'Documents', 'Manage document ACLs'),
('document.export', 'Documents', 'Export documents'),
('ai.inference', 'AI', 'Run AI inference'),
('ai.document_inference', 'AI', 'Use document in AI inference'),
('ai.rag.retrieve', 'AI', 'Retrieve document chunks in RAG'),
('ai.rag.manage', 'AI', 'Manage RAG configuration'),
('ai.embedding.create', 'AI', 'Create embeddings'),
('ai.summary.generate', 'AI', 'Generate document summaries'),
('agent.view', 'Agents', 'View agents'),
('agent.create', 'Agents', 'Create agents'),
('agent.execute', 'Agents', 'Execute agents'),
('agent.configure', 'Agents', 'Configure agents'),
('agent.manage_tools', 'Agents', 'Manage agent tools'),
('audit.view', 'Audit', 'View access audit logs'),
('audit.export', 'Audit', 'Export access audit logs')
ON CONFLICT (id) DO NOTHING;

-- Seed 6 system roles
INSERT INTO roles (id, tenant_id, name, description, scope, is_system) VALUES
('super_admin', 0, 'Super Admin', 'Full platform-wide administrative access', 'organization', TRUE),
('organization_admin', 0, 'Organization Admin', 'Full administrative access within an organization', 'organization', TRUE),
('department_admin', 0, 'Department Admin', 'Administrative access scoped to assigned departments', 'department', TRUE),
('manager', 0, 'Manager', 'Team and document management within department', 'department', TRUE),
('employee', 0, 'Employee', 'Standard workspace member access', 'organization', TRUE),
('guest', 0, 'Guest', 'Restricted read-only guest access', 'resource', TRUE)
ON CONFLICT (id) DO NOTHING;

-- Grant all permissions to super_admin and organization_admin
INSERT INTO role_permissions (role_id, permission_id)
SELECT r.id, p.id FROM roles r CROSS JOIN permissions p
WHERE r.id IN ('super_admin', 'organization_admin')
ON CONFLICT DO NOTHING;

-- Department Admin permissions (no organization.settings.manage or organization.members.manage)
INSERT INTO role_permissions (role_id, permission_id)
SELECT 'department_admin', id FROM permissions
WHERE id IN (
    'organization.view', 'department.view', 'department.create', 'department.update',
    'department.members.manage', 'department.roles.manage', 'user.view',
    'document.view', 'document.edit', 'document.download', 'document.share', 'document.manage_access',
    'ai.inference', 'ai.document_inference', 'ai.rag.retrieve', 'ai.summary.generate',
    'agent.view', 'agent.execute', 'audit.view'
)
ON CONFLICT DO NOTHING;

-- Employee permissions
INSERT INTO role_permissions (role_id, permission_id)
SELECT 'employee', id FROM permissions
WHERE id IN (
    'organization.view', 'department.view', 'user.view',
    'document.view', 'ai.inference', 'agent.view', 'agent.execute'
)
ON CONFLICT DO NOTHING;

-- Guest permissions
INSERT INTO role_permissions (role_id, permission_id)
SELECT 'guest', id FROM permissions
WHERE id IN ('organization.view', 'department.view', 'document.view')
ON CONFLICT DO NOTHING;
