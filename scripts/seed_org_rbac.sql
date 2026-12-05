-- 1. Update Tenant 10000
UPDATE tenants 
SET name = 'AUREN Enterprise Workspace', 
    description = 'Flagship enterprise AI workspace for AUREN autonomous agents and neural RAG' 
WHERE id = 10000;

-- 2. Clean up test org and insert AUREN Global Technologies
DELETE FROM organization_tenant_members WHERE organization_id = 'auren-enterprise-org-01' OR organization_id = '901120ce-26c7-4ed8-bdd7-bafa92ffa9e8';
DELETE FROM organizations WHERE id = 'auren-enterprise-org-01' OR id = '901120ce-26c7-4ed8-bdd7-bafa92ffa9e8';

INSERT INTO organizations (
    id, name, description, owner_id, invite_code, require_approval, 
    invite_code_expires_at, invite_code_validity_days, searchable, 
    member_limit, created_at, updated_at, owner_tenant_id
) VALUES (
    'auren-enterprise-org-01',
    'AUREN Global Technologies',
    'Global enterprise collaboration organization for AUREN cross-tenant AI intelligence and shared neural spaces',
    'c1a998ab-5473-4fef-9e53-4d4fb33181e4',
    'auren2026global',
    false,
    NOW() + INTERVAL '365 days',
    30,
    true,
    500,
    NOW(),
    NOW(),
    10000
);

INSERT INTO organization_tenant_members (
    id, organization_id, tenant_id, role, representative_user_id, joined_at, created_at, updated_at
) VALUES (
    'auren-org-member-10000',
    'auren-enterprise-org-01',
    10000,
    'admin',
    'c1a998ab-5473-4fef-9e53-4d4fb33181e4',
    NOW(),
    NOW(),
    NOW()
);

-- 3. Upsert RBAC Users
-- Admin
DELETE FROM tenant_members WHERE user_id = 'auren-user-admin-001';
DELETE FROM users WHERE id = 'auren-user-admin-001' OR email = 'admin@auren.ai' OR username = 'auren_admin';
INSERT INTO users (
    id, username, email, password_hash, tenant_id, is_active, 
    can_access_all_tenants, preferences, is_system_admin, created_at, updated_at
) VALUES (
    'auren-user-admin-001',
    'auren_admin',
    'admin@auren.ai',
    '$2b$12$J5fRjjfH0xXpGX4CNStv5u5d8AJqRprJJeCzjVoCdfV2FhVb9KLOi',
    10000,
    true,
    true,
    '{}'::jsonb,
    true,
    NOW(),
    NOW()
);

-- Architect
DELETE FROM tenant_members WHERE user_id = 'auren-user-architect-002';
DELETE FROM users WHERE id = 'auren-user-architect-002' OR email = 'architect@auren.ai' OR username = 'marcus_architect';
INSERT INTO users (
    id, username, email, password_hash, tenant_id, is_active, 
    can_access_all_tenants, preferences, is_system_admin, created_at, updated_at
) VALUES (
    'auren-user-architect-002',
    'marcus_architect',
    'architect@auren.ai',
    '$2b$12$Vi.Hyqhsf7MNPSC/EnLgdu9J1S/CUNysTUuIDLaKXNHg08KzTGQwi',
    10000,
    true,
    false,
    '{}'::jsonb,
    false,
    NOW(),
    NOW()
);

-- Analyst
DELETE FROM tenant_members WHERE user_id = 'auren-user-analyst-003';
DELETE FROM users WHERE id = 'auren-user-analyst-003' OR email = 'analyst@auren.ai' OR username = 'elena_analyst';
INSERT INTO users (
    id, username, email, password_hash, tenant_id, is_active, 
    can_access_all_tenants, preferences, is_system_admin, created_at, updated_at
) VALUES (
    'auren-user-analyst-003',
    'elena_analyst',
    'analyst@auren.ai',
    '$2b$12$Xeht1ZzLfJ8rE/Qjrig2.uk6FVn8qTArk4SWdY3pnGhcUZ5v262OW',
    10000,
    true,
    false,
    '{}'::jsonb,
    false,
    NOW(),
    NOW()
);

-- Auditor
DELETE FROM tenant_members WHERE user_id = 'auren-user-auditor-004';
DELETE FROM users WHERE id = 'auren-user-auditor-004' OR email = 'auditor@auren.ai' OR username = 'sophia_auditor';
INSERT INTO users (
    id, username, email, password_hash, tenant_id, is_active, 
    can_access_all_tenants, preferences, is_system_admin, created_at, updated_at
) VALUES (
    'auren-user-auditor-004',
    'sophia_auditor',
    'auditor@auren.ai',
    '$2b$12$GqsbG..XJri/JL5kZA3Sy.QKjGxTcn3h/n8lavR5PeUvLHd8/HgQy',
    10000,
    true,
    false,
    '{}'::jsonb,
    false,
    NOW(),
    NOW()
);

-- 4. Tenant Members with RBAC Roles
INSERT INTO tenant_members (user_id, tenant_id, role, status, joined_at, created_at, updated_at)
VALUES 
    ('auren-user-admin-001', 10000, 'admin', 'active', NOW(), NOW(), NOW()),
    ('auren-user-architect-002', 10000, 'contributor', 'active', NOW(), NOW(), NOW()),
    ('auren-user-analyst-003', 10000, 'contributor', 'active', NOW(), NOW(), NOW()),
    ('auren-user-auditor-004', 10000, 'viewer', 'active', NOW(), NOW(), NOW());
