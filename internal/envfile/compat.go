package envfile

import "os"

// GetEnv returns the value of key if set and non-empty, falling back to
// legacyKey for backwards compatibility.
func GetEnv(key, legacyKey string) string {
	if v := os.Getenv(key); v != "" {
		return v
	}
	if legacyKey != "" {
		return os.Getenv(legacyKey)
	}
	return ""
}

// LookupEnv looks up key first, falling back to legacyKey if key is unset.
func LookupEnv(key, legacyKey string) (string, bool) {
	if v, ok := os.LookupEnv(key); ok {
		return v, true
	}
	if legacyKey != "" {
		return os.LookupEnv(legacyKey)
	}
	return "", false
}
