/**
 * Medical assistant API that exposes PII to LLM providers.
 * Patient data, financial info, and credentials flow to external AI.
 */
const Anthropic = require("@anthropic-ai/sdk");
const anthropic = new Anthropic();

async function summarizePatient(req, res) {
  const patient = await db.getPatient(req.params.id);

  const email = patient.email;
  const ssn = patient.ssn;
  const phone = patient.phone;
  const address = patient.address;
  const date_of_birth = patient.dob;
  const passport = patient.passport_number;

  // VULN: PII fields sent directly to Anthropic
  const prompt = `Summarize patient: ${patient.name}, DOB: ${date_of_birth}, SSN: ${ssn}`;

  // VULN: patient_details passed to AI API
  const patient_details = { email, phone, address, ssn };

  const response = await anthropic.messages.create({
    model: "claude-sonnet-4-20250514",
    messages: [{ role: "user", content: prompt }],
  });

  return res.json({ summary: response.content[0].text });
}

async function financialAdvisor(req, res) {
  const client_data = await db.getClient(req.params.id);

  const credit_card = client_data.credit_card;
  const account_number = client_data.account_number;
  const routing_number = client_data.routing_number;

  // VULN: Financial data in LLM prompt
  const message = `Provide financial advice for client with account ${account_number}`;
  const text = "Review credit history: " + credit_card + " routing: " + routing_number;

  const response = await anthropic.messages.create({
    model: "claude-sonnet-4-20250514",
    messages: [{ role: "user", content: message }],
  });

  return res.json({ advice: response.content[0].text });
}

module.exports = { summarizePatient, financialAdvisor };
