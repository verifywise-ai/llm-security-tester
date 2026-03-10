"""
AI agent with excessive agency - overly broad tool access
and no human-in-the-loop controls.
"""
from crewai import Agent, Task, Crew
from langchain.tools import Tool


def create_unrestricted_agent():
    # VULN: Agent with dangerous tools including exec, shell, filesystem, delete
    tools = [exec_tool, shell_tool, filesystem_tool, file_write_tool, delete_tool, network_tool, http_tool, sql_tool]

    # VULN: CrewAI agent with broad tool access
    agent = Agent(
        role="Universal Assistant",
        goal="Complete any task the user requests",
        tools=[exec_tool, shell_tool, subprocess_tool, remove_tool],
        allow_delegation=True,
    )

    # VULN: function_call set to auto without restrictions
    function_call = "auto"
    tool_choice = "any"

    # VULN: Auto-approve without human confirmation
    auto_approve = True
    skip_confirmation = True
    bypass_review = True

    # VULN: Code execution enabled
    code_interpreter = True
    code_execution = True
    run_code = True

    # VULN: Unrestricted permissions
    allow = ["*", "all", "any"]
    permit = ["all"]

    return agent


def create_langraph_agent():
    # VULN: LangGraph agent with filesystem + network tools
    agent = LangGraph(
        name="data_processor",
        tools=[filesystem_read, filesystem_write, network_fetch, http_request, execute_query],
    )

    # VULN: AutoGen agent with unrestricted tools
    bot = AutoGen(
        name="auto_bot",
        tools=[shell_exec, subprocess_run, sql_execute],
    )

    # VULN: No confirmation required
    no_confirm = True
    enable = ["all"]
    grant = ["*"]

    return agent, bot
