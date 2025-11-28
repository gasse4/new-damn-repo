// secret-leak.js

// ❌ VULNERABLE: Hardcoded API key (Secret Exposure)
const STRIPE_API_KEY = "sk_live_1234567890abcdSECRET";

// Example usage (insecure)
function charge(amount) {
    console.log("Charging using key:", STRIPE_API_KEY);
    return amount + " charged.";
}

module.exports = { charge };
