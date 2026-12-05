<template>
  <div class="governance-center">
    <div class="gov-header">
      <div>
        <h2>{{ overview.organization_name || 'Enterprise' }} — Organization & Access Control</h2>
        <p class="gov-subtitle">
          Manage your company's departments, employees, roles, and who can view or use documents with AI.
        </p>
      </div>
      <div class="gov-stats">
        <div class="stat-pill"><span class="stat-num">{{ overview.active_employees ?? 0 }}/{{ overview.total_employees ?? 0 }}</span><span class="stat-lbl">Active Employees</span></div>
        <div class="stat-pill"><span class="stat-num">{{ overview.department_count ?? departments.length }}</span><span class="stat-lbl">Departments</span></div>
        <div class="stat-pill"><span class="stat-num">{{ overview.document_count ?? documents.length }}</span><span class="stat-lbl">Documents</span></div>
        <div class="stat-pill stat-pill--warn"><span class="stat-num">{{ overview.denied_events ?? 0 }}</span><span class="stat-lbl">Blocked Attempts</span></div>
      </div>
    </div>

    <t-tabs v-model="activeTab" size="large">
      <!-- 1. DEPARTMENTS -->
      <t-tab-panel value="departments" label="1. Departments">
        <div class="section-intro">
          <span>Organize your company into teams and sub-teams. Child departments automatically inherit access from their parent department unless overridden.</span>
          <t-button theme="primary" size="small" @click="deptModal = true">+ New Department</t-button>
        </div>
        <t-table :data="departments" :columns="deptCols" row-key="id" size="medium" :loading="loading" empty="No departments yet. Click '+ New Department' to start.">
          <template #name="{ row }">
            <span :style="{ paddingLeft: `${(row.depth || 0) * 18}px`, fontWeight: row.depth === 0 ? 600 : 400 }">
              {{ row.depth > 0 ? '└ ' : '' }}{{ row.name }}
            </span>
          </template>
          <template #default_classification="{ row }">
            <t-tag size="small" variant="light">{{ formatClassLabel(row.default_classification) }}</t-tag>
          </template>
          <template #op="{ row }">
            <t-space>
              <t-button size="small" variant="outline" @click="openDeptMembers(row)">Manage Members</t-button>
              <t-button size="small" variant="text" theme="danger" @click="handleArchiveDept(row.id)">Archive</t-button>
            </t-space>
          </template>
        </t-table>
      </t-tab-panel>

      <!-- 2. EMPLOYEES -->
      <t-tab-panel value="employees" label="2. Employees">
        <div class="section-intro">
          <span>View all employees, toggle account access, and assign authorization roles.</span>
          <t-space>
            <t-input v-model="empSearch" placeholder="Search by name or email..." clearable style="width: 260px" />
            <t-button theme="primary" size="small" @click="assignRoleModal = true">+ Assign Role</t-button>
          </t-space>
        </div>
        <t-table :data="filteredEmployees" :columns="empCols" row-key="id" size="medium" :loading="loading">
          <template #departments="{ row }">
            <t-space v-if="row.departments?.length" size="small">
              <t-tag v-for="d in row.departments" :key="d" size="small" variant="light">{{ d }}</t-tag>
            </t-space>
            <span v-else class="muted">Not in any department</span>
          </template>
          <template #roles="{ row }">
            <t-space v-if="row.roles?.length" size="small">
              <t-tag v-for="r in row.roles" :key="r" size="small" theme="primary" variant="light">{{ r }}</t-tag>
            </t-space>
            <span v-else class="muted">Standard Access</span>
          </template>
          <template #is_active="{ row }">
            <t-switch :value="row.is_active" size="small" @change="(val: boolean) => toggleEmpStatus(row.id, val)" />
          </template>
        </t-table>
      </t-tab-panel>

      <!-- 3. ROLES -->
      <t-tab-panel value="roles" label="3. Roles & Permissions">
        <div class="section-intro">
          <span>Roles control what actions an employee can perform across the workspace. Create custom roles for specific teams.</span>
          <t-button theme="primary" size="small" @click="roleModal = true">+ Create Custom Role</t-button>
        </div>
        <t-table :data="roles" :columns="roleCols" row-key="id" size="medium" :loading="loading">
          <template #is_system="{ row }">
            <t-tag size="small" :theme="row.is_system ? 'default' : 'success'" variant="light">
              {{ row.is_system ? 'Built-in' : 'Custom' }}
            </t-tag>
          </template>
        </t-table>
      </t-tab-panel>

      <!-- 4. DOCUMENT ACCESS & PREVIEW -->
      <t-tab-panel value="documents" label="4. Document Access & AI Rules">
        <div class="section-intro">
          <span>Control who can view, download, or ask AUREN AI about specific documents—and test any employee's effective access below.</span>
        </div>

        <div class="card-block">
          <div class="step-label">Step 1: Choose a Document & Sensitivity Level</div>
          <div class="doc-select-row">
            <t-select v-model="selectedDocId" filterable placeholder="Select a document to configure..." style="width: 380px" @change="loadDocACL">
              <t-option v-for="doc in documents" :key="doc.id" :value="doc.id" :label="`${doc.title || doc.file_name} (${formatClassLabel(doc.classification)})`" />
            </t-select>
            <t-select v-model="selectedClassification" style="width: 210px" :disabled="!selectedDocId">
              <t-option value="public" label="Public (Anyone)" />
              <t-option value="internal" label="Internal (Workspace)" />
              <t-option value="confidential" label="Confidential" />
              <t-option value="restricted" label="Restricted (Explicit ACL)" />
              <t-option value="highly_restricted" label="Highly Restricted" />
            </t-select>
            <t-button theme="primary" size="small" :disabled="!selectedDocId" @click="saveClassification">Save Sensitivity</t-button>
          </div>
        </div>

        <div v-if="selectedDocId" class="card-block">
          <div class="step-label">Step 2: Who Can Access This Document?</div>
          <div class="doc-select-row">
            <t-select v-model="aclForm.principal_type" style="width: 140px" @change="aclForm.principal_id = ''">
              <t-option value="department" label="Department" />
              <t-option value="user" label="Employee" />
              <t-option value="role" label="Role" />
              <t-option value="organization" label="Entire Org" />
            </t-select>
            <t-select v-if="aclForm.principal_type === 'department'" v-model="aclForm.principal_id" placeholder="Choose Department..." style="width: 240px">
              <t-option v-for="d in departments" :key="d.id" :value="d.id" :label="d.path" />
            </t-select>
            <t-select v-else-if="aclForm.principal_type === 'user'" v-model="aclForm.principal_id" filterable placeholder="Choose Employee..." style="width: 240px">
              <t-option v-for="u in employees" :key="u.id" :value="u.id" :label="`${u.username} (${u.email})`" />
            </t-select>
            <t-select v-else-if="aclForm.principal_type === 'role'" v-model="aclForm.principal_id" placeholder="Choose Role..." style="width: 240px">
              <t-option v-for="r in roles" :key="r.id" :value="r.id" :label="r.name" />
            </t-select>
            <t-input v-else v-model="aclForm.principal_id" placeholder="org" style="width: 240px" />

            <t-select v-model="preset" style="width: 210px" @change="applyPreset">
              <t-option value="view_only" label="Preset: View Only (No AI)" />
              <t-option value="view_and_ai" label="Preset: View + AI & Search" />
              <t-option value="full" label="Preset: Full Access + Download" />
              <t-option value="block" label="Preset: Block All Access" />
            </t-select>
            <t-button theme="primary" size="small" @click="saveACL">Apply Rule</t-button>
          </div>

          <div class="perm-checks">
            <t-checkbox v-model="aclForm.can_view">View Document</t-checkbox>
            <t-checkbox v-model="aclForm.can_download">Download File</t-checkbox>
            <t-checkbox v-model="aclForm.can_rag_retrieve">Include in Search (RAG)</t-checkbox>
            <t-checkbox v-model="aclForm.can_ai_inference">Ask AI Questions</t-checkbox>
            <t-checkbox v-model="aclForm.can_agent_execute">Use with Agents</t-checkbox>
          </div>

          <t-table :data="docACLs" :columns="aclCols" row-key="id" size="small" style="margin-top: 12px" empty="No custom rules on this document yet.">
            <template #effect="{ row }">
              <t-tag size="small" :theme="row.effect === 'allow' ? 'success' : 'danger'" variant="light">
                {{ row.effect === 'allow' ? 'Allow' : 'Block' }}
              </t-tag>
            </template>
            <template #op="{ row }">
              <t-button size="small" variant="text" theme="danger" @click="revokeACL(row.id)">Remove</t-button>
            </template>
          </t-table>
        </div>

        <div v-if="selectedDocId" class="card-block">
          <div class="step-label">Step 3: Test Employee Access (Live Check)</div>
          <div class="doc-select-row">
            <t-select v-model="previewForm.user_id" filterable placeholder="Choose an employee to test..." style="width: 280px">
              <t-option v-for="u in employees" :key="u.id" :value="u.id" :label="`${u.username} (${u.email})`" />
            </t-select>
            <t-select v-model="previewForm.action" style="width: 230px">
              <t-option value="document.view" label="View Document" />
              <t-option value="document.download" label="Download Original File" />
              <t-option value="ai.rag.retrieve" label="Retrieve in Search (RAG)" />
              <t-option value="ai.document_inference" label="Ask AI About Document" />
              <t-option value="agent.execute" label="Use with AI Agent" />
            </t-select>
            <t-button theme="default" size="small" @click="runPreview">Check Access</t-button>
          </div>
          <t-alert v-if="previewResult" :theme="previewResult.allowed ? 'success' : 'error'" style="margin-top: 10px">
            <strong>{{ previewResult.allowed ? 'ALLOWED' : 'DENIED' }}</strong> — {{ previewResult.reason }}
            <span class="muted"> (Rule: {{ previewResult.policy_source }})</span>
          </t-alert>
        </div>
      </t-tab-panel>

      <!-- 5. AUDIT LOGS -->
      <t-tab-panel value="audit" label="5. Security Activity">
        <div class="section-intro">
          <span>Every document access, AI retrieval check, and permission change is recorded here.</span>
          <t-select v-model="auditDecisionFilter" clearable placeholder="Filter: All Events" style="width: 180px" @change="loadAuditLogs">
            <t-option value="allow" label="Allowed Only" />
            <t-option value="deny" label="Blocked Only" />
          </t-select>
        </div>
        <t-table :data="auditLogs" :columns="auditCols" row-key="id" size="small" :loading="loading">
          <template #decision="{ row }">
            <t-tag size="small" :theme="row.decision === 'allow' ? 'success' : 'danger'" variant="light">
              {{ row.decision === 'allow' ? 'Allowed' : 'Blocked' }}
            </t-tag>
          </template>
        </t-table>
      </t-tab-panel>
    </t-tabs>

    <!-- Modals -->
    <t-dialog v-model:visible="deptModal" header="Create New Department" @confirm="handleCreateDept">
      <t-space direction="vertical" style="width: 100%">
        <t-input v-model="deptForm.name" placeholder="Department Name (e.g. Engineering)" />
        <t-input v-model="deptForm.description" placeholder="Short description (optional)" />
        <t-select v-model="deptForm.parent_id" clearable placeholder="Parent Department (leave blank for top-level)">
          <t-option v-for="d in departments" :key="d.id" :value="d.id" :label="d.path" />
        </t-select>
      </t-space>
    </t-dialog>

    <t-dialog v-model:visible="membersModal" :header="`Manage Members — ${activeDept?.name || ''}`" :footer="false" width="620px">
      <div class="doc-select-row">
        <t-select v-model="deptMemberForm.user_id" filterable placeholder="Select Employee..." style="width: 280px">
          <t-option v-for="u in employees" :key="u.id" :value="u.id" :label="`${u.username} (${u.email})`" />
        </t-select>
        <t-select v-model="deptMemberForm.role" style="width: 140px">
          <t-option value="member" label="Member" />
          <t-option value="admin" label="Manager" />
        </t-select>
        <t-button theme="primary" size="small" @click="handleAddDeptMember">Add</t-button>
      </div>
      <t-table :data="deptMembers" :columns="deptMemberCols" row-key="id" size="small" empty="No members in this department yet.">
        <template #op="{ row }">
          <t-button size="small" variant="text" theme="danger" @click="handleRemoveDeptMember(row.user_id)">Remove</t-button>
        </template>
      </t-table>
    </t-dialog>

    <t-dialog v-model:visible="roleModal" header="Create Custom Role" @confirm="handleCreateRole" width="660px">
      <t-space direction="vertical" style="width: 100%">
        <t-input v-model="roleForm.name" placeholder="Role Name (e.g. HR Document Manager)" />
        <t-input v-model="roleForm.description" placeholder="What is this role responsible for?" />
        <div class="step-label" style="margin-top: 8px">Select Permissions:</div>
        <div class="perm-grid">
          <t-checkbox-group v-model="roleForm.permissions">
            <t-checkbox v-for="p in permissions" :key="p.id" :value="p.id">{{ p.id }}</t-checkbox>
          </t-checkbox-group>
        </div>
      </t-space>
    </t-dialog>

    <t-dialog v-model:visible="assignRoleModal" header="Assign Role to Employee" @confirm="handleAssignRole">
      <t-space direction="vertical" style="width: 100%">
        <t-select v-model="assignRoleForm.user_id" filterable placeholder="Choose Employee...">
          <t-option v-for="u in employees" :key="u.id" :value="u.id" :label="`${u.username} (${u.email})`" />
        </t-select>
        <t-select v-model="assignRoleForm.role_id" placeholder="Choose Role...">
          <t-option v-for="r in roles" :key="r.id" :value="r.id" :label="r.name" />
        </t-select>
      </t-space>
    </t-dialog>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { MessagePlugin } from 'tdesign-vue-next'
import {
  addDepartmentMember,
  assignUserRole,
  createDepartment,
  createRole,
  deleteDepartment,
  deleteDocumentACL,
  getDocumentACL,
  getGovernanceOverview,
  listAccessAuditLogs,
  listDepartmentMembers,
  listDepartments,
  listEmployees,
  listGovernanceDocuments,
  listPermissions,
  listRoles,
  previewDocumentAccess,
  removeDepartmentMember,
  updateDocumentClassification,
  updateEmployeeStatus,
  upsertDocumentACL,
} from '@/api/governance'

const activeTab = ref('departments')
const loading = ref(false)
const overview = ref<any>({})
const departments = ref<any[]>([])
const employees = ref<any[]>([])
const empSearch = ref('')
const roles = ref<any[]>([])
const permissions = ref<any[]>([])
const documents = ref<any[]>([])
const auditLogs = ref<any[]>([])
const auditDecisionFilter = ref('')

const deptModal = ref(false)
const deptForm = ref({ name: '', description: '', parent_id: '' })

const membersModal = ref(false)
const activeDept = ref<any>(null)
const deptMembers = ref<any[]>([])
const deptMemberForm = ref({ user_id: '', role: 'member' })

const roleModal = ref(false)
const roleForm = ref({ name: '', description: '', permissions: [] as string[] })

const assignRoleModal = ref(false)
const assignRoleForm = ref({ user_id: '', role_id: '' })

const selectedDocId = ref('')
const selectedClassification = ref('internal')
const docACLs = ref<any[]>([])
const preset = ref('view_only')
const aclForm = ref({
  principal_type: 'department',
  principal_id: '',
  effect: 'allow',
  can_view: true,
  can_download: false,
  can_rag_retrieve: false,
  can_ai_inference: false,
  can_agent_execute: false,
})
const previewForm = ref({ user_id: '', action: 'ai.document_inference' })
const previewResult = ref<any>(null)

const formatClassLabel = (c?: string) => {
  const map: Record<string, string> = {
    public: 'Public',
    internal: 'Internal',
    confidential: 'Confidential',
    restricted: 'Restricted',
    highly_restricted: 'Highly Restricted',
  }
  return map[c || 'internal'] || c || 'Internal'
}

const applyPreset = (val: string) => {
  if (val === 'view_only') {
    Object.assign(aclForm.value, { effect: 'allow', can_view: true, can_download: false, can_rag_retrieve: false, can_ai_inference: false, can_agent_execute: false })
  } else if (val === 'view_and_ai') {
    Object.assign(aclForm.value, { effect: 'allow', can_view: true, can_download: false, can_rag_retrieve: true, can_ai_inference: true, can_agent_execute: true })
  } else if (val === 'full') {
    Object.assign(aclForm.value, { effect: 'allow', can_view: true, can_download: true, can_rag_retrieve: true, can_ai_inference: true, can_agent_execute: true })
  } else if (val === 'block') {
    Object.assign(aclForm.value, { effect: 'deny', can_view: true, can_download: true, can_rag_retrieve: true, can_ai_inference: true, can_agent_execute: true })
  }
}

const filteredEmployees = computed(() => {
  const q = empSearch.value.trim().toLowerCase()
  if (!q) return employees.value
  return employees.value.filter(
    (u) => (u.username || '').toLowerCase().includes(q) || (u.email || '').toLowerCase().includes(q),
  )
})

const deptCols = [
  { colKey: 'name', title: 'Department' },
  { colKey: 'description', title: 'Description' },
  { colKey: 'default_classification', title: 'Default Sensitivity', width: 150 },
  { colKey: 'op', title: 'Actions', width: 210 },
]

const empCols = [
  { colKey: 'username', title: 'Name' },
  { colKey: 'email', title: 'Email' },
  { colKey: 'departments', title: 'Departments' },
  { colKey: 'roles', title: 'Roles' },
  { colKey: 'is_active', title: 'Active', width: 90 },
]

const deptMemberCols = [
  { colKey: 'user_id', title: 'Employee ID' },
  { colKey: 'role', title: 'Department Role', width: 140 },
  { colKey: 'op', title: 'Actions', width: 100 },
]

const roleCols = [
  { colKey: 'name', title: 'Role Name' },
  { colKey: 'scope', title: 'Scope', width: 120 },
  { colKey: 'is_system', title: 'Type', width: 110 },
  { colKey: 'description', title: 'Description' },
]

const aclCols = [
  { colKey: 'principal_type', title: 'Applies To', width: 110 },
  { colKey: 'principal_id', title: 'Target' },
  { colKey: 'effect', title: 'Rule', width: 90 },
  { colKey: 'can_view', title: 'View', width: 70 },
  { colKey: 'can_download', title: 'Download', width: 90 },
  { colKey: 'can_rag_retrieve', title: 'Search', width: 80 },
  { colKey: 'can_ai_inference', title: 'AI Chat', width: 80 },
  { colKey: 'can_agent_execute', title: 'Agent', width: 80 },
  { colKey: 'op', title: 'Actions', width: 90 },
]

const auditCols = [
  { colKey: 'actor_user_id', title: 'User' },
  { colKey: 'action', title: 'Action' },
  { colKey: 'resource_id', title: 'Target' },
  { colKey: 'decision', title: 'Result', width: 100 },
  { colKey: 'reason', title: 'Reason' },
]

const loadAll = async () => {
  loading.value = true
  try {
    const [ov, d, emps, r, p, docs, a] = await Promise.all([
      getGovernanceOverview(),
      listDepartments(),
      listEmployees(),
      listRoles(),
      listPermissions(),
      listGovernanceDocuments(),
      listAccessAuditLogs(),
    ])
    overview.value = ov?.data || {}
    departments.value = d?.data || []
    employees.value = emps?.data || []
    roles.value = r?.data || []
    permissions.value = p?.data || []
    documents.value = docs?.data || []
    auditLogs.value = a?.data || []
  } catch (e: any) {
    MessagePlugin.error(e?.message || 'Failed to load governance data')
  } finally {
    loading.value = false
  }
}

const loadAuditLogs = async () => {
  const res = await listAccessAuditLogs({ decision: auditDecisionFilter.value || undefined })
  auditLogs.value = res?.data || []
}

const handleCreateDept = async () => {
  if (!deptForm.value.name) return
  await createDepartment({
    name: deptForm.value.name,
    description: deptForm.value.description,
    parent_id: deptForm.value.parent_id || null,
  })
  deptModal.value = false
  deptForm.value = { name: '', description: '', parent_id: '' }
  await loadAll()
  MessagePlugin.success('Department created')
}

const handleArchiveDept = async (id: string) => {
  await deleteDepartment(id)
  await loadAll()
  MessagePlugin.success('Department archived')
}

const openDeptMembers = async (dept: any) => {
  activeDept.value = dept
  membersModal.value = true
  const res = await listDepartmentMembers(dept.id)
  deptMembers.value = res?.data || []
}

const handleAddDeptMember = async () => {
  if (!activeDept.value || !deptMemberForm.value.user_id) return
  await addDepartmentMember(activeDept.value.id, deptMemberForm.value)
  const res = await listDepartmentMembers(activeDept.value.id)
  deptMembers.value = res?.data || []
  await loadAll()
  MessagePlugin.success('Member added')
}

const handleRemoveDeptMember = async (userId: string) => {
  if (!activeDept.value) return
  await removeDepartmentMember(activeDept.value.id, userId)
  const res = await listDepartmentMembers(activeDept.value.id)
  deptMembers.value = res?.data || []
  await loadAll()
  MessagePlugin.success('Member removed')
}

const toggleEmpStatus = async (userId: string, val: boolean) => {
  await updateEmployeeStatus(userId, val)
  await loadAll()
  MessagePlugin.success('Employee status updated')
}

const handleCreateRole = async () => {
  if (!roleForm.value.name) return
  await createRole(roleForm.value)
  roleModal.value = false
  roleForm.value = { name: '', description: '', permissions: [] }
  await loadAll()
  MessagePlugin.success('Custom role created')
}

const handleAssignRole = async () => {
  if (!assignRoleForm.value.user_id || !assignRoleForm.value.role_id) return
  await assignUserRole(assignRoleForm.value)
  assignRoleModal.value = false
  assignRoleForm.value = { user_id: '', role_id: '' }
  await loadAll()
  MessagePlugin.success('Role assigned')
}

const loadDocACL = async () => {
  if (!selectedDocId.value) return
  const res = await getDocumentACL(selectedDocId.value)
  docACLs.value = res?.data?.acls || []
  selectedClassification.value = res?.data?.classification?.classification || 'internal'
}

const saveClassification = async () => {
  await updateDocumentClassification(selectedDocId.value, { classification: selectedClassification.value })
  MessagePlugin.success('Sensitivity updated')
  await loadAll()
}

const saveACL = async () => {
  await upsertDocumentACL(selectedDocId.value, aclForm.value)
  MessagePlugin.success('Access rule saved')
  await loadDocACL()
}

const revokeACL = async (aclId: string) => {
  await deleteDocumentACL(selectedDocId.value, aclId)
  MessagePlugin.success('Access rule removed')
  await loadDocACL()
}

const runPreview = async () => {
  if (!previewForm.value.user_id) return
  const res = await previewDocumentAccess(selectedDocId.value, previewForm.value.user_id, previewForm.value.action)
  previewResult.value = res?.data
}

onMounted(loadAll)
</script>

<style scoped>
.governance-center {
  padding: 24px 28px;
  max-width: 1280px;
}
.gov-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 20px;
  flex-wrap: wrap;
  gap: 16px;
}
.gov-subtitle {
  margin: 4px 0 0;
  color: var(--td-text-color-secondary);
  font-size: 13px;
}
.gov-stats {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}
.stat-pill {
  background: var(--td-bg-color-container);
  border: 1px solid var(--td-component-border);
  border-radius: 8px;
  padding: 8px 14px;
  display: flex;
  flex-direction: column;
  min-width: 105px;
}
.stat-pill--warn {
  border-color: var(--td-error-color-3);
}
.stat-num {
  font-size: 18px;
  font-weight: 600;
}
.stat-lbl {
  font-size: 11px;
  color: var(--td-text-color-secondary);
}
.section-intro {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin: 14px 0;
  gap: 12px;
  flex-wrap: wrap;
  font-size: 13px;
  color: var(--td-text-color-secondary);
}
.card-block {
  margin-top: 14px;
  padding: 16px 18px;
  background: var(--td-bg-color-container);
  border: 1px solid var(--td-component-border);
  border-radius: 8px;
}
.step-label {
  font-weight: 600;
  font-size: 14px;
  margin-bottom: 10px;
}
.doc-select-row {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  align-items: center;
}
.perm-checks {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
  margin-top: 12px;
}
.perm-grid {
  max-height: 240px;
  overflow-y: auto;
  padding: 8px;
  border: 1px solid var(--td-component-border);
  border-radius: 6px;
}
.muted {
  color: var(--td-text-color-placeholder);
  font-size: 12px;
}
</style>
