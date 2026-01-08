// xss_vulnerable.js
const express = require('express');
const pug = require('pug');

// ❌ VULNERABLE: XSS via innerHTML
function renderUserContent(userInput) {
    document.getElementById('output').innerHTML = userInput;
}

// ❌ VULNERABLE: XSS via document.write
function writeContent(content) {
    document.write(content);
}

// ❌ VULNERABLE: Indirect eval via setTimeout
function delayedExec(code) {
    setTimeout(code, 1000);
}

// ❌ VULNERABLE: Indirect eval via setInterval
function repeatedExec(code) {
    setInterval(code, 5000);
}

// ❌ VULNERABLE: Prototype pollution
function merge(target, source) {
    for (let key in source) {
        target[key] = source[key];  // Can pollute __proto__
    }
}

// ❌ VULNERABLE: Open redirect
function redirect(url) {
    window.location = url;
    window.location.href = url;
}

// ❌ VULNERABLE: Insecure randomness
function generateSessionId() {
    return Math.random().toString(36);
}

// ❌ VULNERABLE: SSTI via pug.compile
function renderTemplate(userTemplate) {
    const compiled = pug.compile(userTemplate);
    return compiled({ name: 'World' });
}

// ❌ VULNERABLE: Child process with user input
const { exec, spawn } = require('child_process');
function runUserCommand(cmd) {
    exec(cmd);
    spawn(cmd, []);
}

module.exports = {
    renderUserContent,
    writeContent,
    delayedExec,
    repeatedExec,
    merge,
    redirect,
    generateSessionId,
    renderTemplate,
    runUserCommand
};
