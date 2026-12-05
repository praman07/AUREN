package service

import (
	"context"
	"testing"

	"github.com/auren-ai/auren/internal/types"
)

func TestAuthzEngine_Scenarios(t *testing.T) {
	engine := NewAuthzEngine()
	ctx := context.Background()

	t.Run("CrossTenantDenied", func(t *testing.T) {
		dec := engine.Authorize(ctx,
			AuthzSubject{UserID: "u1", TenantID: 10000, IsSuperAdmin: true},
			"document.view",
			AuthzResource{Type: "document", ID: "d1", TenantID: 10001},
			AuthzEvalContext{},
		)
		if dec.Allowed || !dec.Denied || dec.PolicySource != "tenant_isolation" {
			t.Fatalf("expected cross-tenant deny, got %+v", dec)
		}
	})

	t.Run("ViewAllowed_AIInferenceDenied", func(t *testing.T) {
		acls := []types.DocumentACL{
			{PrincipalType: "user", PrincipalID: "u1", Effect: "allow", CanView: true, CanAIInference: false, CanRAGRetrieve: false},
		}
		res := AuthzResource{Type: "document", ID: "d1", TenantID: 10000, Classification: "confidential"}
		subj := AuthzSubject{UserID: "u1", TenantID: 10000}

		if dec := engine.Authorize(ctx, subj, "document.view", res, AuthzEvalContext{ACLs: acls}); !dec.Allowed {
			t.Fatalf("expected document.view allowed, got %+v", dec)
		}
		if dec := engine.Authorize(ctx, subj, "ai.document_inference", res, AuthzEvalContext{ACLs: acls}); dec.Allowed {
			t.Fatalf("expected ai.document_inference denied, got %+v", dec)
		}
	})

	t.Run("RAGAllowed_DownloadDenied", func(t *testing.T) {
		acls := []types.DocumentACL{
			{PrincipalType: "department", PrincipalID: "dept-eng", Effect: "allow", CanView: true, CanRAGRetrieve: true, CanDownload: false},
		}
		res := AuthzResource{Type: "document", ID: "d2", TenantID: 10000, Classification: "internal"}
		subj := AuthzSubject{UserID: "u2", TenantID: 10000, DepartmentIDs: []string{"dept-eng"}}

		if dec := engine.Authorize(ctx, subj, "ai.rag.retrieve", res, AuthzEvalContext{ACLs: acls}); !dec.Allowed {
			t.Fatalf("expected ai.rag.retrieve allowed, got %+v", dec)
		}
		if dec := engine.Authorize(ctx, subj, "document.download", res, AuthzEvalContext{ACLs: acls}); dec.Allowed {
			t.Fatalf("expected document.download denied, got %+v", dec)
		}
	})

	t.Run("ExplicitDenyOverridesInheritedAllow", func(t *testing.T) {
		acls := []types.DocumentACL{
			{PrincipalType: "department", PrincipalID: "dept-eng", Effect: "allow", CanView: true, CanAIInference: true},
			{PrincipalType: "user", PrincipalID: "u3", Effect: "deny", CanView: true, CanAIInference: true},
		}
		res := AuthzResource{Type: "document", ID: "d3", TenantID: 10000}
		subj := AuthzSubject{UserID: "u3", TenantID: 10000, DepartmentIDs: []string{"dept-eng"}}

		dec := engine.Authorize(ctx, subj, "document.view", res, AuthzEvalContext{ACLs: acls})
		if dec.Allowed || !dec.Denied {
			t.Fatalf("expected explicit deny to override department allow, got %+v", dec)
		}
	})

	t.Run("NestedDepartmentInheritance", func(t *testing.T) {
		acls := []types.DocumentACL{
			{PrincipalType: "department", PrincipalID: "dept-root-eng", Effect: "allow", CanView: true},
		}
		res := AuthzResource{Type: "document", ID: "d4", TenantID: 10000}
		subj := AuthzSubject{UserID: "u4", TenantID: 10000, DepartmentIDs: []string{"dept-ai-infra"}}

		dec := engine.Authorize(ctx, subj, "document.view", res, AuthzEvalContext{
			ACLs:            acls,
			AncestorDeptIDs: []string{"dept-root-eng", "dept-backend"},
		})
		if !dec.Allowed {
			t.Fatalf("expected inherited department allow, got %+v", dec)
		}
	})

	t.Run("HighlyRestrictedRequiresExplicitACL", func(t *testing.T) {
		res := AuthzResource{Type: "document", ID: "d5", TenantID: 10000, Classification: "highly_restricted"}
		subj := AuthzSubject{UserID: "u5", TenantID: 10000, Roles: []string{"employee"}}

		dec := engine.Authorize(ctx, subj, "document.view", res, AuthzEvalContext{
			RolePermissions: map[string]bool{"document.view": true},
		})
		if dec.Allowed || dec.PolicySource != "classification_policy" {
			t.Fatalf("expected classification_policy deny, got %+v", dec)
		}
	})

	t.Run("RevocationTakesEffect", func(t *testing.T) {
		res := AuthzResource{Type: "document", ID: "d6", TenantID: 10000, Classification: "confidential"}
		subj := AuthzSubject{UserID: "u6", TenantID: 10000}
		acls := []types.DocumentACL{
			{PrincipalType: "user", PrincipalID: "u6", Effect: "allow", CanView: true, CanAIInference: true},
		}
		if dec := engine.Authorize(ctx, subj, "ai.document_inference", res, AuthzEvalContext{ACLs: acls}); !dec.Allowed {
			t.Fatalf("expected allow before revocation")
		}
		// After revocation (ACL removed)
		if dec := engine.Authorize(ctx, subj, "ai.document_inference", res, AuthzEvalContext{}); dec.Allowed {
			t.Fatalf("expected deny after revocation, got %+v", dec)
		}
	})

	t.Run("InactiveUserDenied", func(t *testing.T) {
		res := AuthzResource{Type: "document", ID: "d7", TenantID: 10000}
		subj := AuthzSubject{UserID: "u7", TenantID: 10000, IsSuperAdmin: true, IsInactive: true}
		if dec := engine.Authorize(ctx, subj, "document.view", res, AuthzEvalContext{}); dec.Allowed || dec.PolicySource != "inactive_user" {
			t.Fatalf("expected inactive_user deny, got %+v", dec)
		}
	})
}
