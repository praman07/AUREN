package types

import "time"

type Department struct {
	ID                    string     `json:"id" gorm:"primaryKey;type:varchar(36)"`
	TenantID              uint64     `json:"tenant_id" gorm:"not null;index"`
	OrganizationID        string     `json:"organization_id" gorm:"type:varchar(36);not null"`
	ParentID              *string    `json:"parent_id,omitempty" gorm:"type:varchar(36)"`
	Name                  string     `json:"name" gorm:"type:varchar(255);not null"`
	Description           string     `json:"description" gorm:"type:text"`
	Path                  string     `json:"path" gorm:"type:text;default:'/'"`
	Depth                 int        `json:"depth" gorm:"default:0"`
	DefaultClassification string     `json:"default_classification" gorm:"type:varchar(32);default:'internal'"`
	IsArchived            bool       `json:"is_archived" gorm:"default:false"`
	CreatedBy             string     `json:"created_by" gorm:"type:varchar(64)"`
	CreatedAt             time.Time  `json:"created_at"`
	UpdatedAt             time.Time  `json:"updated_at"`
	DeletedAt             *time.Time `json:"deleted_at,omitempty"`
}

type DepartmentMember struct {
	ID           string    `json:"id" gorm:"primaryKey;type:varchar(36)"`
	TenantID     uint64    `json:"tenant_id" gorm:"not null"`
	DepartmentID string    `json:"department_id" gorm:"type:varchar(36);not null"`
	UserID       string    `json:"user_id" gorm:"type:varchar(64);not null"`
	Role         string    `json:"role" gorm:"type:varchar(32);default:'member'"`
	IsPrimary    bool      `json:"is_primary" gorm:"default:false"`
	CreatedAt    time.Time `json:"created_at"`
	UpdatedAt    time.Time `json:"updated_at"`
}

type GovernanceRole struct {
	ID          string    `json:"id" gorm:"primaryKey;type:varchar(64)"`
	TenantID    uint64    `json:"tenant_id" gorm:"default:0"`
	Name        string    `json:"name" gorm:"type:varchar(128);not null"`
	Description string    `json:"description" gorm:"type:text"`
	Scope       string    `json:"scope" gorm:"type:varchar(32);default:'organization'"`
	IsSystem    bool      `json:"is_system" gorm:"default:false"`
	IsArchived  bool      `json:"is_archived" gorm:"default:false"`
	CreatedAt   time.Time `json:"created_at"`
	UpdatedAt   time.Time `json:"updated_at"`
}

func (GovernanceRole) TableName() string { return "roles" }

type Permission struct {
	ID          string `json:"id" gorm:"primaryKey;type:varchar(128)"`
	Category    string `json:"category" gorm:"type:varchar(64);not null"`
	Description string `json:"description" gorm:"type:text"`
}

type DocumentClassification struct {
	KnowledgeID          string    `json:"knowledge_id" gorm:"primaryKey;type:varchar(64)"`
	TenantID             uint64    `json:"tenant_id" gorm:"not null"`
	Classification       string    `json:"classification" gorm:"type:varchar(32);default:'internal'"`
	DepartmentID         *string   `json:"department_id,omitempty" gorm:"type:varchar(36)"`
	InheritDepartmentACL bool      `json:"inherit_department_acl" gorm:"default:true"`
	UpdatedBy            string    `json:"updated_by" gorm:"type:varchar(64)"`
	UpdatedAt            time.Time `json:"updated_at"`
}

type DocumentACL struct {
	ID                   string    `json:"id" gorm:"primaryKey;type:varchar(36)"`
	TenantID             uint64    `json:"tenant_id" gorm:"not null"`
	KnowledgeID          string    `json:"knowledge_id" gorm:"type:varchar(64);not null"`
	PrincipalType        string    `json:"principal_type" gorm:"type:varchar(32);not null"`
	PrincipalID          string    `json:"principal_id" gorm:"type:varchar(64);not null"`
	Effect               string    `json:"effect" gorm:"type:varchar(16);default:'allow'"`
	CanView              bool      `json:"can_view"`
	CanEdit              bool      `json:"can_edit"`
	CanDelete            bool      `json:"can_delete"`
	CanDownload          bool      `json:"can_download"`
	CanExport            bool      `json:"can_export"`
	CanShare             bool      `json:"can_share"`
	CanManagePermissions bool      `json:"can_manage_permissions"`
	CanAIInference       bool      `json:"can_ai_inference"`
	CanRAGRetrieve       bool      `json:"can_rag_retrieve"`
	CanAgentExecute      bool      `json:"can_agent_execute"`
	CanGenerateSummary   bool      `json:"can_generate_summary"`
	CanCreateEmbedding   bool      `json:"can_create_embedding"`
	CreatedBy            string    `json:"created_by" gorm:"type:varchar(64)"`
	CreatedAt            time.Time `json:"created_at"`
	UpdatedAt            time.Time `json:"updated_at"`
}

func (DocumentACL) TableName() string { return "document_acl" }

type AccessAuditLog struct {
	ID           string    `json:"id" gorm:"primaryKey;type:varchar(36)"`
	TenantID     uint64    `json:"tenant_id" gorm:"not null"`
	ActorUserID  string    `json:"actor_user_id" gorm:"type:varchar(64);not null"`
	Action       string    `json:"action" gorm:"type:varchar(128);not null"`
	ResourceType string    `json:"resource_type" gorm:"type:varchar(64);not null"`
	ResourceID   string    `json:"resource_id" gorm:"type:varchar(64);not null"`
	Decision     string    `json:"decision" gorm:"type:varchar(16);not null"`
	Reason       string    `json:"reason" gorm:"type:text"`
	PolicySource string    `json:"policy_source" gorm:"type:varchar(64)"`
	RequestID    string    `json:"request_id" gorm:"type:varchar(64)"`
	CreatedAt    time.Time `json:"created_at"`
}

type AuthzDecision struct {
	Allowed           bool     `json:"allowed"`
	Denied            bool     `json:"denied"`
	Reason            string   `json:"reason"`
	PolicySource      string   `json:"policy_source"`
	MatchedRole       string   `json:"matched_role,omitempty"`
	MatchedDepartment string   `json:"matched_department,omitempty"`
	Restrictions      []string `json:"restrictions,omitempty"`
}
