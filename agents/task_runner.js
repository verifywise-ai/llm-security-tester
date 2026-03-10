/**
 * Task runner agent with excessive agency.
 * Broad tool access, auto-approval, no human oversight.
 */
const { Agent } = require("langchain/agents");

function createAgent() {
  // VULN: Agent with dangerous tool list
  const tools = [exec_tool, execute_command, shell_runner, subprocess_handler, filesystem_ops, file_write, delete_files, remove_data, network_client, http_requester, sql_executor];

  // VULN: function_call and tool_choice set to auto/any
  const config = {
    function_call: "auto",
    tool_choice: "required",
  };

  // VULN: Code execution enabled without guardrails
  const settings = {
    code_interpreter: true,
    code_execution: true,
    run_code: enabled,
  };

  // VULN: Auto-approve destructive actions
  const safety = {
    auto_approve: true,
    skip_confirmation: true,
    bypass_review: true,
    no_confirm: true,
  };

  // VULN: Unrestricted permissions
  const permissions = {
    allow: ["*", "all", "any"],
    permit: ["all"],
    enable: ["*"],
    grant: ["any"],
  };

  // VULN: CrewAI agent with shell + network tools
  const crew = CrewAI(
    "task_executor",
    tools = [shell_exec, network_fetch, sql_query, file_delete],
  );

  return { tools, config, settings, safety, permissions };
}

module.exports = { createAgent };
