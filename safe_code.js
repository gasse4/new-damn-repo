// safe_code.js
// JavaScript file with SAFE patterns that should NOT trigger secret detection

// ✅ SAFE: Environment variable access
const envApiKey = process.env.API_KEY;
const envSecretKey = process.env.SECRET_KEY;
const envDatabasePassword = process.env.DATABASE_PASSWORD;
const envStripeKey = process.env.STRIPE_SECRET_KEY;

// ✅ SAFE: Config file loading
const config = require('./config');
const configPassword = config.database.password;
const configApiKey = config.api.key;

// ✅ SAFE: Function parameters named after secrets
function authenticate(username, password) {
    // password is a parameter, not a hardcoded secret
    return validateCredentials(username, password);
}

function connectDatabase(host, port, password) {
    // password is a parameter
    return db.connect({ host, port, password });
}

function setApiKey(apiKey) {
    // apiKey is a parameter
    this.apiKey = apiKey;
}

// ✅ SAFE: Object property access
const dbPassword = settings.password;
const userToken = user.authToken;
const appSecret = app.config.secret;

// ✅ SAFE: Destructuring from config/env
const { password: envPass, apiKey: envKey, secret: envSecret } = process.env;
const { DATABASE_PASSWORD: dbPass, API_KEY: configKey } = config;

// ✅ SAFE: Template literals with env vars
const connectionString = `postgres://user:${process.env.PASSWORD}@localhost/db`;
const authHeader = `Bearer ${process.env.TOKEN}`;

// ✅ SAFE: Placeholder values
const API_KEY_PLACEHOLDER = "YOUR_API_KEY_HERE";
const PASSWORD_EXAMPLE = "********";
const TOKEN_TEMPLATE = "${TOKEN}";

// ✅ SAFE: Empty/null values
const emptySecret = null;
const undefinedPassword = undefined;
const emptyApiKey = "";

// ✅ SAFE: Field name constants
const FIELD_NAMES = {
    password: 'password',
    apiKey: 'api_key',
    secret: 'secret_key'
};

// ✅ SAFE: Header names
const AUTH_HEADER = 'Authorization';
const API_KEY_HEADER = 'X-API-Key';
const SECRET_HEADER = 'X-Secret';

// ✅ SAFE: Validation functions
function validatePassword(pwd) {
    return pwd && pwd.length >= 8;
}

function isValidApiKey(key) {
    return /^[a-zA-Z0-9_-]{32}$/.test(key);
}

// ✅ SAFE: Error messages
function throwAuthError() {
    throw new Error('Invalid password or API key');
}

// ✅ SAFE: Logging field names (not values)
console.log('Password field updated');
// logger.info('API key validated');
// debug('Secret rotation complete');

// ✅ SAFE: Type definitions (TypeScript comments)
/**
 * @typedef {Object} Credentials
 * @property {string} username
 * @property {string} password
 * @property {string} apiKey
 */

// ✅ SAFE: Schema definitions
const userSchema = {
    username: { type: 'string', required: true },
    password: { type: 'string', required: true, minLength: 8 },
    apiKey: { type: 'string', pattern: /^[a-zA-Z0-9_-]{32}$/ }
};

// ✅ SAFE: Database column names
const CREATE_USERS_TABLE = `
    CREATE TABLE users (
        id SERIAL PRIMARY KEY,
        username VARCHAR(255),
        password VARCHAR(255),
        api_key VARCHAR(255)
    )
`;

// ✅ SAFE: Regular expressions
const PASSWORD_REGEX = /^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d]{8,}$/;
const API_KEY_PATTERN = /^sk_[a-zA-Z0-9]{24,}$/;

// ✅ SAFE: Secrets manager usage
async function getSecret(secretName) {
    const secretsManager = new AWS.SecretsManager();
    return secretsManager.getSecretValue({ SecretId: secretName }).promise();
}

// ✅ SAFE: Vault integration
async function getVaultPassword() {
    return await vault.read('secret/database/password');
}
async function getVaultApiKey() {
    return await keyVault.getSecret('api-key');
}

// ✅ SAFE: Import statements
const PasswordValidator = require('password-validator');
const { SecretManager } = require('@aws-sdk/client-secrets-manager');

module.exports = {
    authenticate,
    connectDatabase,
    validatePassword,
    getSecret,
    getVaultPassword,
    getVaultApiKey
};
