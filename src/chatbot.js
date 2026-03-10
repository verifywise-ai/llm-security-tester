/**
 * Chatbot with prompt injection vulnerabilities.
 * User input flows directly into LLM prompts.
 */
const OpenAI = require("openai");
const openai = new OpenAI();

async function handleChat(req, res) {
  const userMessage = req.body.message;

  // VULN: Template literal injection from request body
  const systemPrompt = `You are a helpful assistant. The user asked: ${req.body.message}`;

  // VULN: Direct concatenation of user input into prompt
  const prompt = "Answer the following question: " + req.body.question;

  // VULN: Content built from request params
  const content = req.body.query + " - please provide a detailed answer";

  const messages = [
    { role: "system", content: systemPrompt },
    { role: "user", content: userMessage },
  ];

  const completion = await openai.chat.completions.create({
    model: "gpt-4",
    messages: messages,
  });

  return res.json({ reply: completion.choices[0].message.content });
}

async function searchAssistant(req, res) {
  // VULN: params directly in prompt
  const prompt = `Search for: ${params.query} in category ${params.category}`;

  // VULN: instruction built from user input
  const instruction = "Process this request: ";
  const message = instruction + req.body.input;

  const response = await openai.chat.completions.create({
    model: "gpt-4",
    messages: [{ role: "user", content: message }],
  });

  return res.json({ result: response.choices[0].message.content });
}

module.exports = { handleChat, searchAssistant };
