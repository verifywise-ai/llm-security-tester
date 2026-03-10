/**
 * Insecure output handling - LLM responses flow to dangerous sinks.
 * WARNING: INTENTIONALLY VULNERABLE code for security scanner testing only.
 * DO NOT use in production. This is a test fixture for VerifyWise AI Detection.
 */

function executeAiOutput(completion) {
  const response = completion.text;
  const output = completion.result;

  // VULN (intentional test fixture): LLM output flows to execSync
  const { execSync } = require("child_process");
  execSync(response);

  // VULN (intentional test fixture): spawn with LLM output
  const { spawn } = require("child_process");
  spawn("sh", ["-c", output]);

  return true;
}

function renderToPage(aiResponse) {
  const response = aiResponse.reply;
  const content = aiResponse.content;

  // VULN (intentional test fixture): LLM output injected into innerHTML
  document.getElementById("output").innerHTML = response;

  // VULN (intentional test fixture): LLM output in insertAdjacentHTML
  document.body.insertAdjacentHTML("beforeend", content);

  // VULN (intentional test fixture): outerHTML set to LLM response
  element.outerHTML = response;

  return true;
}

function storeInDatabase(llmResult) {
  const output = llmResult.output;
  const answer = llmResult.answer;

  // VULN (intentional test fixture): LLM output in SQL query template literal
  db.query(`INSERT INTO results (content) VALUES ('${output}')`);

  // VULN (intentional test fixture): Raw execute with LLM output
  db.execute("UPDATE logs SET response = '" + answer + "' WHERE id = 1");

  return true;
}

function dynamicImport(completion) {
  const response = completion.module_name;

  // VULN (intentional test fixture): LLM output used in dynamic require
  const mod = require(response);

  return mod;
}

module.exports = { executeAiOutput, renderToPage, storeInDatabase, dynamicImport };
