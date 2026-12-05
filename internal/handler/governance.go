package handler

import (
	"context"
	"net/http"
	"strings"
	"time"

	"github.com/auren-ai/auren/internal/agent/tools"
	"github.com/auren-ai/auren/internal/application/service"
	chatpipeline "github.com/auren-ai/auren/internal/application/service/chat_pipeline"
	"github.com/auren-ai/auren/internal/types"
	"github.com/gin-gonic/gin"
	"github.com/google/uuid"
	"gorm.io/gorm"
)

type GovernanceHandler struct {
	db    *gorm.DB
	authz *service.AuthzEngine
}

func NewGovernanceHandler(db *gorm.DB) *GovernanceHandler {
	authz := service.NewAuthzEngine()
	chatpipeline.SearchResultAuthzFilter = func(ctx context.Context, tenantID uint64, userID string, results []*types.SearchResult) []*types.SearchResult {
		return authz.FilterAuthorizedSearchResults(ctx, db, service.AuthzSubject{
			UserID:   userID,
			TenantID: tenantID,
		}, "ai.document_inference", results)
	}
	tools.AgentDocAuthzCheck = func(ctx context.Context, tenantID uint64, userID, knowledgeID, action string) bool {
		if db == nil || knowledgeID == "" {
			return true
		}
		subj, ancestors, rolePerms := authz.ResolveSubjectAndContext(ctx, db, tenantID, userID)
		var acls []types.DocumentACL
		db.WithContext(ctx).Where("tenant_id = ? AND knowledge_id = ?", tenantID, knowledgeID).Find(&acls)
		var cls types.DocumentClassification
		db.WithContext(ctx).Where("tenant_id = ? AND knowledge_id = ?", tenantID, knowledgeID).First(&cls)
		dec := authz.Authorize(ctx, subj, action, service.AuthzResource{
			Type:           "document",
			ID:             knowledgeID,
			TenantID:       tenantID,
			Classification: cls.Classification,
		}, service.AuthzEvalContext{
			ACLs:            acls,
			AncestorDeptIDs: ancestors,
			RolePermissions: rolePerms,
		})
		decisionStr := "deny"
		if dec.Allowed {
			decisionStr = "allow"
		}
		_ = db.WithContext(ctx).Create(&types.AccessAuditLog{
			ID:           uuid.NewString(),
			TenantID:     tenantID,
			ActorUserID:  userID,
			Action:       action,
			ResourceType: "document",
			ResourceID:   knowledgeID,
			Decision:     decisionStr,
			Reason:       dec.Reason,
			PolicySource: dec.PolicySource,
			CreatedAt:    time.Now(),
		}).Error
		return dec.Allowed
	}
	return &GovernanceHandler{
		db:    db,
		authz: authz,
	}
}

func (h *GovernanceHandler) tenantID(c *gin.Context) uint64 {
	if v, ok := c.Get(types.TenantIDContextKey.String()); ok {
		if tid, ok := v.(uint64); ok {
			return tid
		}
	}
	return 0
}

func (h *GovernanceHandler) userID(c *gin.Context) string {
	if v, ok := c.Get(types.UserIDContextKey.String()); ok {
		if uid, ok := v.(string); ok {
			return uid
		}
	}
	return ""
}

func (h *GovernanceHandler) recordAudit(ctx context.Context, tid uint64, actor, action, resType, resID, decision, reason, source string) {
	_ = h.db.WithContext(ctx).Create(&types.AccessAuditLog{
		ID:           uuid.NewString(),
		TenantID:     tid,
		ActorUserID:  actor,
		Action:       action,
		ResourceType: resType,
		ResourceID:   resID,
		Decision:     decision,
		Reason:       reason,
		PolicySource: source,
		CreatedAt:    time.Now(),
	}).Error
}

func (h *GovernanceHandler) ListDepartments(c *gin.Context) {
	tid := h.tenantID(c)
	var depts []types.Department
	if err := h.db.Where("tenant_id = ? AND deleted_at IS NULL", tid).Order("depth ASC, name ASC").Find(&depts).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	c.JSON(http.StatusOK, gin.H{"success": true, "data": depts})
}

func (h *GovernanceHandler) CreateDepartment(c *gin.Context) {
	tid := h.tenantID(c)
	var req struct {
		OrganizationID        string  `json:"organization_id"`
		ParentID              *string `json:"parent_id"`
		Name                  string  `json:"name" binding:"required"`
		Description           string  `json:"description"`
		DefaultClassification string  `json:"default_classification"`
	}
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"success": false, "error": err.Error()})
		return
	}
	depth := 0
	path := "/" + req.Name
	if req.ParentID != nil && *req.ParentID != "" {
		var parent types.Department
		if err := h.db.Where("id = ? AND tenant_id = ? AND deleted_at IS NULL", *req.ParentID, tid).First(&parent).Error; err == nil {
			depth = parent.Depth + 1
			path = parent.Path + "/" + req.Name
		}
	}
	if req.DefaultClassification == "" {
		req.DefaultClassification = "internal"
	}
	dept := types.Department{
		ID:                    uuid.NewString(),
		TenantID:              tid,
		OrganizationID:        req.OrganizationID,
		ParentID:              req.ParentID,
		Name:                  req.Name,
		Description:           req.Description,
		Path:                  path,
		Depth:                 depth,
		DefaultClassification: req.DefaultClassification,
		CreatedBy:             h.userID(c),
		CreatedAt:             time.Now(),
		UpdatedAt:             time.Now(),
	}
	if err := h.db.Create(&dept).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	h.recordAudit(c.Request.Context(), tid, h.userID(c), "department.create", "department", dept.ID, "allow", "department created", "rbac_admin")
	c.JSON(http.StatusOK, gin.H{"success": true, "data": dept})
}

func (h *GovernanceHandler) UpdateDepartment(c *gin.Context) {
	tid := h.tenantID(c)
	deptID := c.Param("id")
	var dept types.Department
	if err := h.db.Where("id = ? AND tenant_id = ? AND deleted_at IS NULL", deptID, tid).First(&dept).Error; err != nil {
		c.JSON(http.StatusNotFound, gin.H{"success": false, "error": "department not found"})
		return
	}
	var req struct {
		Name                  *string `json:"name"`
		Description           *string `json:"description"`
		ParentID              *string `json:"parent_id"`
		DefaultClassification *string `json:"default_classification"`
		IsArchived            *bool   `json:"is_archived"`
	}
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"success": false, "error": err.Error()})
		return
	}
	if req.ParentID != nil && *req.ParentID == deptID {
		c.JSON(http.StatusBadRequest, gin.H{"success": false, "error": "circular department hierarchy is not allowed"})
		return
	}
	if req.Name != nil && *req.Name != "" {
		dept.Name = *req.Name
	}
	if req.Description != nil {
		dept.Description = *req.Description
	}
	if req.DefaultClassification != nil {
		dept.DefaultClassification = *req.DefaultClassification
	}
	if req.IsArchived != nil {
		dept.IsArchived = *req.IsArchived
	}
	if req.ParentID != nil {
		if *req.ParentID == "" {
			dept.ParentID = nil
			dept.Depth = 0
			dept.Path = "/" + dept.Name
		} else {
			var parent types.Department
			if err := h.db.Where("id = ? AND tenant_id = ? AND deleted_at IS NULL", *req.ParentID, tid).First(&parent).Error; err != nil {
				c.JSON(http.StatusBadRequest, gin.H{"success": false, "error": "parent department not found"})
				return
			}
			if strings.Contains(parent.Path, "/"+dept.Name) && strings.HasPrefix(parent.Path, dept.Path) {
				c.JSON(http.StatusBadRequest, gin.H{"success": false, "error": "circular department hierarchy is not allowed"})
				return
			}
			dept.ParentID = req.ParentID
			dept.Depth = parent.Depth + 1
			dept.Path = parent.Path + "/" + dept.Name
		}
	}
	dept.UpdatedAt = time.Now()
	if err := h.db.Save(&dept).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	h.recordAudit(c.Request.Context(), tid, h.userID(c), "department.update", "department", dept.ID, "allow", "department updated", "rbac_admin")
	c.JSON(http.StatusOK, gin.H{"success": true, "data": dept})
}

func (h *GovernanceHandler) DeleteDepartment(c *gin.Context) {
	tid := h.tenantID(c)
	deptID := c.Param("id")
	now := time.Now()
	if err := h.db.Model(&types.Department{}).Where("id = ? AND tenant_id = ?", deptID, tid).
		Updates(map[string]interface{}{"is_archived": true, "deleted_at": &now, "updated_at": now}).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	h.recordAudit(c.Request.Context(), tid, h.userID(c), "department.archive", "department", deptID, "allow", "department archived", "rbac_admin")
	c.JSON(http.StatusOK, gin.H{"success": true})
}

func (h *GovernanceHandler) ListDepartmentMembers(c *gin.Context) {
	tid := h.tenantID(c)
	deptID := c.Param("id")
	var members []types.DepartmentMember
	if err := h.db.Where("tenant_id = ? AND department_id = ?", tid, deptID).Find(&members).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	c.JSON(http.StatusOK, gin.H{"success": true, "data": members})
}

func (h *GovernanceHandler) AddDepartmentMember(c *gin.Context) {
	tid := h.tenantID(c)
	deptID := c.Param("id")
	var req struct {
		UserID    string `json:"user_id" binding:"required"`
		Role      string `json:"role"`
		IsPrimary bool   `json:"is_primary"`
	}
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"success": false, "error": err.Error()})
		return
	}
	if req.Role == "" {
		req.Role = "member"
	}
	m := types.DepartmentMember{
		ID:           uuid.NewString(),
		TenantID:     tid,
		DepartmentID: deptID,
		UserID:       req.UserID,
		Role:         req.Role,
		IsPrimary:    req.IsPrimary,
		CreatedAt:    time.Now(),
		UpdatedAt:    time.Now(),
	}
	if err := h.db.Create(&m).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	h.recordAudit(c.Request.Context(), tid, h.userID(c), "department.members.manage", "department", deptID, "allow", "member added: "+req.UserID, "rbac_admin")
	c.JSON(http.StatusOK, gin.H{"success": true, "data": m})
}

func (h *GovernanceHandler) RemoveDepartmentMember(c *gin.Context) {
	tid := h.tenantID(c)
	deptID := c.Param("id")
	uid := c.Param("user_id")
	if err := h.db.Where("tenant_id = ? AND department_id = ? AND user_id = ?", tid, deptID, uid).Delete(&types.DepartmentMember{}).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	h.recordAudit(c.Request.Context(), tid, h.userID(c), "department.members.manage", "department", deptID, "allow", "member removed: "+uid, "rbac_admin")
	c.JSON(http.StatusOK, gin.H{"success": true})
}

func (h *GovernanceHandler) ListRoles(c *gin.Context) {
	tid := h.tenantID(c)
	var roles []types.GovernanceRole
	if err := h.db.Where("(tenant_id = 0 OR tenant_id = ?) AND is_archived = false", tid).Order("is_system DESC, name ASC").Find(&roles).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	c.JSON(http.StatusOK, gin.H{"success": true, "data": roles})
}

func (h *GovernanceHandler) CreateRole(c *gin.Context) {
	tid := h.tenantID(c)
	var req struct {
		Name        string   `json:"name" binding:"required"`
		Description string   `json:"description"`
		Scope       string   `json:"scope"`
		Permissions []string `json:"permissions"`
	}
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"success": false, "error": err.Error()})
		return
	}
	if req.Scope == "" {
		req.Scope = "organization"
	}
	role := types.GovernanceRole{
		ID:          "custom_" + uuid.NewString()[:8],
		TenantID:    tid,
		Name:        req.Name,
		Description: req.Description,
		Scope:       req.Scope,
		IsSystem:    false,
		CreatedAt:   time.Now(),
		UpdatedAt:   time.Now(),
	}
	err := h.db.Transaction(func(tx *gorm.DB) error {
		if err := tx.Create(&role).Error; err != nil {
			return err
		}
		for _, pid := range req.Permissions {
			if err := tx.Exec("INSERT INTO role_permissions (role_id, permission_id) VALUES (?, ?) ON CONFLICT DO NOTHING", role.ID, pid).Error; err != nil {
				return err
			}
		}
		return nil
	})
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	h.recordAudit(c.Request.Context(), tid, h.userID(c), "role.create", "role", role.ID, "allow", "custom role created: "+role.Name, "rbac_admin")
	c.JSON(http.StatusOK, gin.H{"success": true, "data": role})
}

func (h *GovernanceHandler) ListPermissions(c *gin.Context) {
	var perms []types.Permission
	if err := h.db.Order("category ASC, id ASC").Find(&perms).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	c.JSON(http.StatusOK, gin.H{"success": true, "data": perms})
}

func (h *GovernanceHandler) ListUserRoles(c *gin.Context) {
	tid := h.tenantID(c)
	var rows []map[string]interface{}
	h.db.Table("user_roles").Where("tenant_id = ?", tid).Find(&rows)
	c.JSON(http.StatusOK, gin.H{"success": true, "data": rows})
}

func (h *GovernanceHandler) AssignUserRole(c *gin.Context) {
	tid := h.tenantID(c)
	var req struct {
		UserID    string `json:"user_id" binding:"required"`
		RoleID    string `json:"role_id" binding:"required"`
		ScopeType string `json:"scope_type"`
		ScopeID   string `json:"scope_id"`
	}
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"success": false, "error": err.Error()})
		return
	}
	if req.RoleID == "super_admin" {
		c.JSON(http.StatusForbidden, gin.H{"success": false, "error": "cannot assign super_admin via tenant endpoint"})
		return
	}
	if req.ScopeType == "" {
		req.ScopeType = "organization"
	}
	id := uuid.NewString()
	err := h.db.Exec(
		"INSERT INTO user_roles (id, tenant_id, user_id, role_id, scope_type, scope_id, granted_by) VALUES (?, ?, ?, ?, ?, ?, ?) ON CONFLICT DO NOTHING",
		id, tid, req.UserID, req.RoleID, req.ScopeType, req.ScopeID, h.userID(c),
	).Error
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	h.recordAudit(c.Request.Context(), tid, h.userID(c), "role.assign", "user_role", req.UserID, "allow", "assigned role "+req.RoleID, "rbac_admin")
	c.JSON(http.StatusOK, gin.H{"success": true, "data": gin.H{"id": id}})
}

func (h *GovernanceHandler) ListGovernanceDocuments(c *gin.Context) {
	tid := h.tenantID(c)
	var docs []map[string]interface{}
	h.db.Table("knowledges k").
		Select("k.id, k.title, k.file_name, k.knowledge_base_id, COALESCE(dc.classification, 'internal') AS classification").
		Joins("LEFT JOIN document_classifications dc ON dc.knowledge_id = k.id AND dc.tenant_id = k.tenant_id").
		Where("k.tenant_id = ? AND k.deleted_at IS NULL", tid).
		Order("k.created_at DESC").Limit(100).Find(&docs)
	c.JSON(http.StatusOK, gin.H{"success": true, "data": docs})
}

func (h *GovernanceHandler) UpdateDocumentClassification(c *gin.Context) {
	tid := h.tenantID(c)
	kid := c.Param("knowledge_id")
	var req struct {
		Classification       string  `json:"classification" binding:"required"`
		DepartmentID         *string `json:"department_id"`
		InheritDepartmentACL bool    `json:"inherit_department_acl"`
	}
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"success": false, "error": err.Error()})
		return
	}
	cls := types.DocumentClassification{
		KnowledgeID:          kid,
		TenantID:             tid,
		Classification:       req.Classification,
		DepartmentID:         req.DepartmentID,
		InheritDepartmentACL: req.InheritDepartmentACL,
		UpdatedBy:            h.userID(c),
		UpdatedAt:            time.Now(),
	}
	if err := h.db.Where("knowledge_id = ?", kid).Assign(cls).FirstOrCreate(&cls).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	h.recordAudit(c.Request.Context(), tid, h.userID(c), "document.classification", "document", kid, "allow", "classification set to "+req.Classification, "rbac_admin")
	c.JSON(http.StatusOK, gin.H{"success": true, "data": cls})
}

func (h *GovernanceHandler) GetDocumentACL(c *gin.Context) {
	tid := h.tenantID(c)
	kid := c.Param("knowledge_id")
	var acls []types.DocumentACL
	h.db.Where("tenant_id = ? AND knowledge_id = ?", tid, kid).Find(&acls)
	var cls types.DocumentClassification
	h.db.Where("tenant_id = ? AND knowledge_id = ?", tid, kid).First(&cls)
	c.JSON(http.StatusOK, gin.H{"success": true, "data": gin.H{"acls": acls, "classification": cls}})
}

func (h *GovernanceHandler) UpsertDocumentACL(c *gin.Context) {
	tid := h.tenantID(c)
	kid := c.Param("knowledge_id")
	var req types.DocumentACL
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"success": false, "error": err.Error()})
		return
	}
	req.ID = uuid.NewString()
	req.TenantID = tid
	req.KnowledgeID = kid
	req.CreatedBy = h.userID(c)
	req.CreatedAt = time.Now()
	req.UpdatedAt = time.Now()
	if req.Effect == "" {
		req.Effect = "allow"
	}
	if err := h.db.Where("knowledge_id = ? AND principal_type = ? AND principal_id = ? AND effect = ?", kid, req.PrincipalType, req.PrincipalID, req.Effect).
		Assign(req).FirstOrCreate(&req).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	h.recordAudit(c.Request.Context(), tid, h.userID(c), "document.manage_access", "document", kid, "allow", req.Effect+" "+req.PrincipalType+":"+req.PrincipalID, "rbac_admin")
	c.JSON(http.StatusOK, gin.H{"success": true, "data": req})
}

func (h *GovernanceHandler) PreviewDocumentAccess(c *gin.Context) {
	tid := h.tenantID(c)
	kid := c.Param("knowledge_id")
	var req struct {
		UserID string `json:"user_id" binding:"required"`
		Action string `json:"action" binding:"required"`
	}
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"success": false, "error": err.Error()})
		return
	}
	var acls []types.DocumentACL
	h.db.Where("tenant_id = ? AND knowledge_id = ?", tid, kid).Find(&acls)
	var cls types.DocumentClassification
	h.db.Where("tenant_id = ? AND knowledge_id = ?", tid, kid).First(&cls)

	subj, ancestors, rolePerms := h.authz.ResolveSubjectAndContext(c.Request.Context(), h.db, tid, req.UserID)
	dec := h.authz.Authorize(c.Request.Context(), subj, strings.TrimSpace(req.Action),
		service.AuthzResource{Type: "document", ID: kid, TenantID: tid, Classification: cls.Classification},
		service.AuthzEvalContext{ACLs: acls, AncestorDeptIDs: ancestors, RolePermissions: rolePerms},
	)
	c.JSON(http.StatusOK, gin.H{"success": true, "data": dec})
}

func (h *GovernanceHandler) ListAccessAuditLogs(c *gin.Context) {
	tid := h.tenantID(c)
	q := h.db.Where("tenant_id = ?", tid)
	if decision := strings.TrimSpace(c.Query("decision")); decision != "" {
		q = q.Where("decision = ?", decision)
	}
	if action := strings.TrimSpace(c.Query("action")); action != "" {
		q = q.Where("action = ?", action)
	}
	if actor := strings.TrimSpace(c.Query("actor_user_id")); actor != "" {
		q = q.Where("actor_user_id = ?", actor)
	}
	var logs []types.AccessAuditLog
	if err := q.Order("created_at DESC").Limit(100).Find(&logs).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	c.JSON(http.StatusOK, gin.H{"success": true, "data": logs})
}

func (h *GovernanceHandler) GetOverview(c *gin.Context) {
	tid := h.tenantID(c)
	var totalUsers, activeUsers, deptCount, customRoleCount, docCount, deniedCount int64
	h.db.Table("users").Where("tenant_id = ? AND deleted_at IS NULL", tid).Count(&totalUsers)
	h.db.Table("users").Where("tenant_id = ? AND is_active = true AND deleted_at IS NULL", tid).Count(&activeUsers)
	h.db.Table("departments").Where("tenant_id = ? AND is_archived = false AND deleted_at IS NULL", tid).Count(&deptCount)
	h.db.Table("roles").Where("tenant_id = ? AND is_system = false AND is_archived = false", tid).Count(&customRoleCount)
	h.db.Table("knowledges").Where("tenant_id = ? AND deleted_at IS NULL", tid).Count(&docCount)
	h.db.Table("access_audit_logs").Where("tenant_id = ? AND decision = 'deny'", tid).Count(&deniedCount)

	var orgName string
	h.db.Table("tenants").Select("name").Where("id = ?", tid).Scan(&orgName)

	c.JSON(http.StatusOK, gin.H{"success": true, "data": gin.H{
		"organization_name": orgName,
		"total_employees":   totalUsers,
		"active_employees":  activeUsers,
		"department_count":  deptCount,
		"custom_role_count": customRoleCount,
		"document_count":    docCount,
		"denied_events":     deniedCount,
	}})
}

func (h *GovernanceHandler) ListEmployees(c *gin.Context) {
	tid := h.tenantID(c)
	var users []map[string]interface{}
	h.db.Table("users u").
		Select("u.id, u.username, u.email, u.is_active, u.created_at").
		Where("u.tenant_id = ? AND u.deleted_at IS NULL", tid).
		Order("u.created_at DESC").Find(&users)

	for _, u := range users {
		uid, _ := u["id"].(string)
		var depts []string
		h.db.Table("department_members dm").
			Joins("JOIN departments d ON d.id = dm.department_id AND d.deleted_at IS NULL").
			Where("dm.tenant_id = ? AND dm.user_id = ?", tid, uid).
			Pluck("d.name", &depts)
		var roles []string
		h.db.Table("user_roles ur").
			Joins("JOIN roles r ON r.id = ur.role_id").
			Where("ur.tenant_id = ? AND ur.user_id = ?", tid, uid).
			Pluck("r.name", &roles)
		u["departments"] = depts
		u["roles"] = roles
	}
	c.JSON(http.StatusOK, gin.H{"success": true, "data": users})
}

func (h *GovernanceHandler) UpdateEmployeeStatus(c *gin.Context) {
	tid := h.tenantID(c)
	targetUID := c.Param("id")
	if targetUID == h.userID(c) {
		c.JSON(http.StatusBadRequest, gin.H{"success": false, "error": "cannot deactivate your own account"})
		return
	}
	var req struct {
		IsActive bool `json:"is_active"`
	}
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"success": false, "error": err.Error()})
		return
	}
	if err := h.db.Table("users").Where("id = ? AND tenant_id = ?", targetUID, tid).Update("is_active", req.IsActive).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	h.recordAudit(c.Request.Context(), tid, h.userID(c), "user.status_update", "user", targetUID, "allow", "is_active updated", "rbac_admin")
	c.JSON(http.StatusOK, gin.H{"success": true})
}

func (h *GovernanceHandler) DeleteDocumentACL(c *gin.Context) {
	tid := h.tenantID(c)
	kid := c.Param("knowledge_id")
	aclID := c.Param("acl_id")
	if err := h.db.Where("id = ? AND tenant_id = ? AND knowledge_id = ?", aclID, tid, kid).Delete(&types.DocumentACL{}).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"success": false, "error": err.Error()})
		return
	}
	h.recordAudit(c.Request.Context(), tid, h.userID(c), "document.acl_revoke", "document", kid, "allow", "revoked acl "+aclID, "rbac_admin")
	c.JSON(http.StatusOK, gin.H{"success": true})
}
