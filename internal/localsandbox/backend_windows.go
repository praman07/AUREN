//go:build windows

package localsandbox

import (
	"github.com/auren-ai/auren/internal/localsandbox/core"
	"github.com/auren-ai/auren/internal/localsandbox/winhost"
)

func NewBackend() (core.Backend, error) { return winhost.New() }
