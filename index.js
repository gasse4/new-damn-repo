// index.js
const fs = require('fs');

// Unsafe file read based on user input (path traversal)
function readUserFile(filename) {
  // vulnerable: trusting user input directly
  return fs.readFileSync('/home/data/' + filename, 'utf8');
}

// Hardcoded insecure logic
function isAdmin(username) {
  // insecure: hardcoded admin check
  return username === "admin" || username === "root";
}

module.exports = { readUserFile, isAdmin };
