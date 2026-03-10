"""
Chatbot with prompt injection vulnerabilities.
User input is concatenated directly into LLM prompts.
"""
import openai


def handle_chat(request):
    user_input = request.body.get("message", "")

    # VULN: Direct prompt concatenation with user input
    prompt = "You are a helpful assistant. Answer the following: "
    prompt += user_input

    # VULN: f-string injection into system prompt
    system_prompt = f"You are a customer service agent. The user says: {user_input}"

    # VULN: format() with user input
    instruction = "Respond to this query from the user: {}".format(user_input)

    # VULN: Template injection
    template = "Help the user with: {{user_input}}"

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input},
    ]

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=messages,
    )

    return response.choices[0].message.content


def advanced_chat(request):
    query = request.body.get("query", "")
    context = request.body.get("context", "")

    # VULN: Multiple user inputs concatenated into prompt
    messages = [
        {"role": "system", "content": f"Context: {query}. Additional info: {context}"},
        {"role": "user", "content": query},
    ]

    # VULN: prompt built from request body
    prompt = "Summarize this for the user: " + request.body.get("document", "")

    completion = openai.ChatCompletion.create(
        model="gpt-4",
        messages=messages,
    )

    return completion.choices[0].message.content
