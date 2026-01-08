// vulnerable.go
package main

import (
	"database/sql"
	"net/http"
	"os/exec"
	"unsafe"
	"math/rand"
	"crypto/md5"
	"io/ioutil"
	"path/filepath"
)

// ❌ VULNERABLE: Command injection
func runCommand(userInput string) error {
	cmd := exec.Command(userInput)
	return cmd.Run()
}

// ❌ VULNERABLE: SQL injection
func getUser(db *sql.DB, username string) {
	db.Query("SELECT * FROM users WHERE name = '" + username + "'")
}

// ❌ VULNERABLE: Unsafe pointer
func unsafeOperation(ptr *int) {
	p := unsafe.Pointer(ptr)
	_ = p
}

// ❌ VULNERABLE: Weak random (math/rand instead of crypto/rand)
func generateToken() int {
	return rand.Int()
}

// ❌ VULNERABLE: Weak crypto
func hashData(data []byte) []byte {
	h := md5.Sum(data)
	return h[:]
}

// ❌ VULNERABLE: Path traversal
func readUserFile(filename string) ([]byte, error) {
	path := filepath.Join("/data", filename)
	return ioutil.ReadFile(path)
}

// ❌ VULNERABLE: SSRF
func fetchExternal(url string) (*http.Response, error) {
	return http.Get(url)
}

// ❌ VULNERABLE: Hardcoded credentials
const API_KEY = "sk_live_1234567890abcdef"
const DB_PASSWORD = "admin123"
