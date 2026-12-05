package service

import (
	"context"
	"strings"
	"time"

	"github.com/auren-ai/auren/internal/types"
	"github.com/google/uuid"
	"gorm.io/gorm"
)

// AuthzSubject represents the actor requesting access.
type AuthzSubject struct {
	UserID        string
	TenantID      uint64
	Roles         []string
	DepartmentIDs []string
	GroupIDs      []string
	IsSuperAdmin  bool
	IsInactive    bool
}

// AuthzResource represents the target resource being accessed.
type AuthzResource struct {
	Type           string // "document", "agent", "department", "organization"
	ID             string
	TenantID       uint64
	DepartmentID   string
	Classification string // "public", "internal", "confidential", "restricted", "highly_restricted"
}

// AuthzEvalContext provides additional evaluation context (e.g. ACLs, ancestor departments).
type AuthzEvalContext struct {
	ACLs              []types.DocumentACL
	AncestorDeptIDs   []string
	RolePermissions   map[string]bool
	RequestID         string
}

// AuthzEngine implements centralized policy evaluation:
// 1. Cross-tenant isolation (deny if tenant mismatch)
// 2. Explicit Deny overrides all grants
// 3. Classification restrictions (highly_restricted requires explicit allow)
// 4. Document ACLs (user -> group -> department -> ancestor department -> role -> organization)
// 5. Separation of document.view from ai.document_inference / ai.rag.retrieve / agent.execute
// 6. Deny by default
type AuthzEngine struct{}

func NewAuthzEngine() *AuthzEngine {
	return &AuthzEngine{}
}

func (e *AuthzEngine) Authorize(_ context.Context, subject AuthzSubject, action string, resource AuthzResource, evalCtx AuthzEvalContext) types.AuthzDecision {
	// 0. Inactive user check
	if subject.IsInactive {
		return types.AuthzDecision{
			Allowed:      false,
			Denied:       true,
			Reason:       "user account is inactive",
			PolicySource: "inactive_user",
		}
	}
	// 1. Cross-organization / cross-tenant isolation
	if resource.TenantID != 0 && subject.TenantID != resource.TenantID {
		return types.AuthzDecision{
			Allowed:      false,
			Denied:       true,
			Reason:       "cross-tenant access denied",
			PolicySource: "tenant_isolation",
		}
	}

	// 2. Check explicit DENY rules first (Explicit Deny overrides everything, including Super Admin for document ACLs)
	for _, acl := range evalCtx.ACLs {
		if strings.EqualFold(acl.Effect, "deny") && e.principalMatches(subject, acl, evalCtx.AncestorDeptIDs) && e.actionMatchesACL(action, acl) {
			return types.AuthzDecision{
				Allowed:           false,
				Denied:            true,
				Reason:            "explicit deny policy matched",
				PolicySource:      "document_acl_deny:" + acl.PrincipalType,
				MatchedDepartment: acl.PrincipalID,
			}
		}
	}

	// 3. Check explicit ALLOW rules in Document ACLs
	for _, acl := range evalCtx.ACLs {
		if strings.EqualFold(acl.Effect, "allow") && e.principalMatches(subject, acl, evalCtx.AncestorDeptIDs) && e.actionMatchesACL(action, acl) {
			return types.AuthzDecision{
				Allowed:           true,
				Denied:            false,
				Reason:            "explicit allow policy matched",
				PolicySource:      "document_acl_allow:" + acl.PrincipalType,
				MatchedDepartment: acl.PrincipalID,
			}
		}
	}

	// 4. Classification enforcement: highly_restricted & restricted require explicit ACL allow (unless SuperAdmin)
	if !subject.IsSuperAdmin && (resource.Classification == "highly_restricted" || resource.Classification == "restricted") {
		return types.AuthzDecision{
			Allowed:      false,
			Denied:       true,
			Reason:       "classification " + resource.Classification + " requires explicit ACL grant",
			PolicySource: "classification_policy",
			Restrictions: []string{"classification:" + resource.Classification},
		}
	}

	// 5. RBAC role-permission fallback (only if not a restricted document without ACL)
	if evalCtx.RolePermissions != nil && evalCtx.RolePermissions[action] {
		return types.AuthzDecision{
			Allowed:      true,
			Denied:       false,
			Reason:       "role permission granted",
			PolicySource: "rbac_role",
		}
	}

	// 6. Deny by default
	return types.AuthzDecision{
		Allowed:      false,
		Denied:       true,
		Reason:       "deny by default: no matching allow policy",
		PolicySource: "default_deny",
	}
}

func (e *AuthzEngine) principalMatches(subject AuthzSubject, acl types.DocumentACL, ancestorDepts []string) bool {
	switch acl.PrincipalType {
	case "user":
		return acl.PrincipalID == subject.UserID
	case "organization":
		return true
	case "role":
		for _, r := range subject.Roles {
			if r == acl.PrincipalID {
				return true
			}
		}
	case "group":
		for _, g := range subject.GroupIDs {
			if g == acl.PrincipalID {
				return true
			}
		}
	case "department":
		for _, d := range subject.DepartmentIDs {
			if d == acl.PrincipalID {
				return true
			}
		}
		for _, anc := range ancestorDepts {
			if anc == acl.PrincipalID {
				return true
			}
		}
	}
	return false
}

func (e *AuthzEngine) actionMatchesACL(action string, acl types.DocumentACL) bool {
	switch action {
	case "document.view":
		return acl.CanView
	case "document.edit":
		return acl.CanEdit
	case "document.delete":
		return acl.CanDelete
	case "document.download":
		return acl.CanDownload
	case "document.export":
		return acl.CanExport
	case "document.share":
		return acl.CanShare
	case "document.manage_access":
		return acl.CanManagePermissions
	case "ai.document_inference", "ai.inference":
		return acl.CanAIInference
	case "ai.rag.retrieve":
		return acl.CanRAGRetrieve
	case "agent.execute":
		return acl.CanAgentExecute
	case "ai.summary.generate":
		return acl.CanGenerateSummary
	case "ai.embedding.create":
		return acl.CanCreateEmbedding
	default:
		return false
	}
}

// ResolveSubjectAndContext hydrates a user's departments, ancestor departments, groups, roles, and role permissions.
func (e *AuthzEngine) ResolveSubjectAndContext(ctx context.Context, db *gorm.DB, tenantID uint64, userID string) (AuthzSubject, []string, map[string]bool) {
	subj := AuthzSubject{UserID: userID, TenantID: tenantID}
	rolePerms := make(map[string]bool)
	var ancestors []string
	if db == nil || userID == "" {
		return subj, ancestors, rolePerms
	}

	var isActive bool = true
	if err := db.WithContext(ctx).Table("users").Select("is_active").Where("id = ?", userID).Scan(&isActive).Error; err == nil && !isActive {
		subj.IsInactive = true
	}

	db.WithContext(ctx).Table("department_members dm").
		Joins("JOIN departments d ON d.id = dm.department_id AND d.is_archived = false AND d.deleted_at IS NULL").
		Where("dm.tenant_id = ? AND dm.user_id = ?", tenantID, userID).
		Pluck("dm.department_id", &subj.DepartmentIDs)

	// Walk ancestor departments (cycle-safe)
	seenDept := make(map[string]bool)
	queue := append([]string{}, subj.DepartmentIDs...)
	for len(queue) > 0 {
		curr := queue[0]
		queue = queue[1:]
		if seenDept[curr] {
			continue
		}
		seenDept[curr] = true
		var dept types.Department
		if err := db.WithContext(ctx).Select("parent_id").Where("id = ? AND tenant_id = ? AND deleted_at IS NULL", curr, tenantID).First(&dept).Error; err == nil {
			if dept.ParentID != nil && *dept.ParentID != "" && !seenDept[*dept.ParentID] {
				ancestors = append(ancestors, *dept.ParentID)
				queue = append(queue, *dept.ParentID)
			}
		}
	}

	db.WithContext(ctx).Table("group_members").Where("user_id = ?", userID).Pluck("group_id", &subj.GroupIDs)
	db.WithContext(ctx).Table("user_roles").Where("tenant_id = ? AND user_id = ?", tenantID, userID).Pluck("role_id", &subj.Roles)

	if len(subj.Roles) == 0 {
		var tmRole string
		db.WithContext(ctx).Table("tenant_members").Select("role").Where("tenant_id = ? AND user_id = ?", tenantID, userID).Scan(&tmRole)
		switch tmRole {
		case "owner", "admin":
			subj.Roles = append(subj.Roles, "organization_admin")
		case "member", "contributor":
			subj.Roles = append(subj.Roles, "employee")
		default:
			if tmRole != "" {
				subj.Roles = append(subj.Roles, "guest")
			}
		}
	}

	for _, r := range subj.Roles {
		if r == "super_admin" {
			subj.IsSuperAdmin = true
		}
	}
	if len(subj.Roles) > 0 {
		var perms []string
		db.WithContext(ctx).Table("role_permissions").Where("role_id IN ?", subj.Roles).Pluck("permission_id", &perms)
		for _, p := range perms {
			rolePerms[p] = true
		}
	}
	return subj, ancestors, rolePerms
}

// FilterAuthorizedSearchResults filters retrieved RAG chunks using DocumentACL and DocumentClassification
// before they can enter LLM context or citations, and records audit decisions.
func (e *AuthzEngine) FilterAuthorizedSearchResults(
	ctx context.Context,
	db *gorm.DB,
	subject AuthzSubject,
	action string,
	results []*types.SearchResult,
) []*types.SearchResult {
	if db == nil || len(results) == 0 {
		return results
	}
	resolvedSubj, ancestors, rolePerms := e.ResolveSubjectAndContext(ctx, db, subject.TenantID, subject.UserID)
	if len(subject.DepartmentIDs) > 0 && len(resolvedSubj.DepartmentIDs) == 0 {
		resolvedSubj.DepartmentIDs = subject.DepartmentIDs
	}

	filtered := make([]*types.SearchResult, 0, len(results))
	cache := make(map[string]types.AuthzDecision)

	for _, r := range results {
		if r == nil || r.KnowledgeID == "" {
			continue
		}
		dec, ok := cache[r.KnowledgeID]
		if !ok {
			var acls []types.DocumentACL
			db.WithContext(ctx).Where("tenant_id = ? AND knowledge_id = ?", resolvedSubj.TenantID, r.KnowledgeID).Find(&acls)
			var cls types.DocumentClassification
			db.WithContext(ctx).Where("tenant_id = ? AND knowledge_id = ?", resolvedSubj.TenantID, r.KnowledgeID).First(&cls)

			dec = e.Authorize(ctx, resolvedSubj, action, AuthzResource{
				Type:           "document",
				ID:             r.KnowledgeID,
				TenantID:       resolvedSubj.TenantID,
				Classification: cls.Classification,
			}, AuthzEvalContext{
				ACLs:            acls,
				AncestorDeptIDs: ancestors,
				RolePermissions: rolePerms,
			})
			cache[r.KnowledgeID] = dec

			decisionStr := "deny"
			if dec.Allowed {
				decisionStr = "allow"
			}
			_ = db.WithContext(ctx).Create(&types.AccessAuditLog{
				ID:           uuid.NewString(),
				TenantID:     resolvedSubj.TenantID,
				ActorUserID:  resolvedSubj.UserID,
				Action:       action,
				ResourceType: "document",
				ResourceID:   r.KnowledgeID,
				Decision:     decisionStr,
				Reason:       dec.Reason,
				PolicySource: dec.PolicySource,
				CreatedAt:    time.Now(),
			}).Error
		}
		if dec.Allowed {
			filtered = append(filtered, r)
		}
	}
	return filtered
}
