package router

import (
	"github.com/auren-ai/auren/internal/handler"
	"github.com/gin-gonic/gin"
)

func RegisterGovernanceRoutes(v1 *gin.RouterGroup, g *rbacGuards, h *handler.GovernanceHandler) {
	if h == nil {
		return
	}
	gov := v1.Group("/governance")
	{
		gov.GET("/overview", g.Viewer(), h.GetOverview)
		gov.GET("/users", g.Viewer(), h.ListEmployees)
		gov.PUT("/users/:id/status", g.Admin(), h.UpdateEmployeeStatus)

		gov.GET("/departments", g.Viewer(), h.ListDepartments)
		gov.POST("/departments", g.Admin(), h.CreateDepartment)
		gov.PUT("/departments/:id", g.Admin(), h.UpdateDepartment)
		gov.DELETE("/departments/:id", g.Admin(), h.DeleteDepartment)
		gov.GET("/departments/:id/members", g.Viewer(), h.ListDepartmentMembers)
		gov.POST("/departments/:id/members", g.Admin(), h.AddDepartmentMember)
		gov.DELETE("/departments/:id/members/:user_id", g.Admin(), h.RemoveDepartmentMember)

		gov.GET("/roles", g.Viewer(), h.ListRoles)
		gov.POST("/roles", g.Admin(), h.CreateRole)
		gov.GET("/permissions", g.Viewer(), h.ListPermissions)
		gov.GET("/user-roles", g.Viewer(), h.ListUserRoles)
		gov.POST("/user-roles", g.Admin(), h.AssignUserRole)

		gov.GET("/documents", g.Viewer(), h.ListGovernanceDocuments)
		gov.PUT("/documents/:knowledge_id/classification", g.Admin(), h.UpdateDocumentClassification)
		gov.GET("/documents/:knowledge_id/acl", g.Viewer(), h.GetDocumentACL)
		gov.POST("/documents/:knowledge_id/acl", g.Admin(), h.UpsertDocumentACL)
		gov.DELETE("/documents/:knowledge_id/acl/:acl_id", g.Admin(), h.DeleteDocumentACL)
		gov.POST("/documents/:knowledge_id/preview", g.Admin(), h.PreviewDocumentAccess)

		gov.GET("/audit-logs", g.Admin(), h.ListAccessAuditLogs)
	}
}
