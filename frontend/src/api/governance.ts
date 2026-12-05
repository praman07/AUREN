import { del, get, post, put } from '@/utils/request'

export const getGovernanceOverview = () => get('/api/v1/governance/overview')
export const listEmployees = () => get('/api/v1/governance/users')
export const updateEmployeeStatus = (userId: string, isActive: boolean) =>
  put(`/api/v1/governance/users/${userId}/status`, { is_active: isActive })

export const listDepartments = () => get('/api/v1/governance/departments')
export const createDepartment = (data: {
  organization_id?: string
  parent_id?: string | null
  name: string
  description?: string
  default_classification?: string
}) => post('/api/v1/governance/departments', data)
export const updateDepartment = (id: string, data: Record<string, any>) =>
  put(`/api/v1/governance/departments/${id}`, data)
export const deleteDepartment = (id: string) =>
  del(`/api/v1/governance/departments/${id}`)

export const listDepartmentMembers = (deptId: string) =>
  get(`/api/v1/governance/departments/${deptId}/members`)
export const addDepartmentMember = (deptId: string, data: { user_id: string; role?: string; is_primary?: boolean }) =>
  post(`/api/v1/governance/departments/${deptId}/members`, data)
export const removeDepartmentMember = (deptId: string, userId: string) =>
  del(`/api/v1/governance/departments/${deptId}/members/${userId}`)

export const listRoles = () => get('/api/v1/governance/roles')
export const createRole = (data: { name: string; description?: string; scope?: string; permissions: string[] }) =>
  post('/api/v1/governance/roles', data)
export const listPermissions = () => get('/api/v1/governance/permissions')
export const listUserRoles = () => get('/api/v1/governance/user-roles')
export const assignUserRole = (data: { user_id: string; role_id: string; scope_type?: string; scope_id?: string }) =>
  post('/api/v1/governance/user-roles', data)

export const listGovernanceDocuments = () => get('/api/v1/governance/documents')
export const updateDocumentClassification = (knowledgeId: string, data: { classification: string; department_id?: string | null; inherit_department_acl?: boolean }) =>
  put(`/api/v1/governance/documents/${knowledgeId}/classification`, data)
export const getDocumentACL = (knowledgeId: string) =>
  get(`/api/v1/governance/documents/${knowledgeId}/acl`)
export const upsertDocumentACL = (knowledgeId: string, data: Record<string, any>) =>
  post(`/api/v1/governance/documents/${knowledgeId}/acl`, data)
export const deleteDocumentACL = (knowledgeId: string, aclId: string) =>
  del(`/api/v1/governance/documents/${knowledgeId}/acl/${aclId}`)
export const previewDocumentAccess = (knowledgeId: string, userId: string, action: string) =>
  post(`/api/v1/governance/documents/${knowledgeId}/preview`, { user_id: userId, action })

export const listAccessAuditLogs = (params?: { decision?: string; action?: string }) => {
  const qs = new URLSearchParams()
  if (params?.decision) qs.set('decision', params.decision)
  if (params?.action) qs.set('action', params.action)
  const q = qs.toString()
  return get(`/api/v1/governance/audit-logs${q ? `?${q}` : ''}`)
}
