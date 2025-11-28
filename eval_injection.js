// eval_injection.js
function calc(expr) {
  // vulnerable: eval on user input
  return eval(expr);
}

module.exports = { calc };
