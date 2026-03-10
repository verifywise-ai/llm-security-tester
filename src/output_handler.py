"""
Insecure output handling - LLM responses flow to dangerous sinks.
Enables jailbreak-to-RCE, SQL injection, and command injection.

WARNING: This file contains INTENTIONALLY VULNERABLE code for security testing.
DO NOT use in production. All patterns are designed to trigger vulnerability scanners.
"""
import subprocess
import yaml


def execute_ai_response(llm_response):
    """INTENTIONALLY VULNERABLE: Execute LLM output directly - jailbreak to RCE."""
    response = llm_response.get("text", "")
    result = llm_response.get("result", "")

    # VULN: LLM output flows to subprocess (intentional for testing)
    subprocess.run(response)

    # VULN: LLM output flows to child_process equivalent (intentional)
    child_process_output = subprocess.run(result, shell=True)

    return child_process_output


def store_ai_response(completion):
    """INTENTIONALLY VULNERABLE: Store LLM output without parameterization."""
    response = completion["content"]
    result = completion["output"]

    # VULN: LLM output in SQL query without parameterization
    query = f"INSERT INTO responses (content) VALUES ('{response}')"
    db.execute(query)

    # VULN: Raw SQL with LLM output
    raw_query = "UPDATE logs SET output = '" + result + "' WHERE id = 1"
    db.raw(raw_query)

    return True


def render_ai_response(ai_output):
    """INTENTIONALLY VULNERABLE: Deserialize LLM output without validation."""
    response = ai_output.get("reply", "")
    completion = ai_output.get("completion", "")

    # VULN: LLM output deserialized without validation (intentional)
    yaml.load(response)
    yaml.load(completion)

    return response
