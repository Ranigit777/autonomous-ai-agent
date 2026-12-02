
from datetime import datetime

from agent.tools import execute_tool


class OfflineAgent:
    """A rule-based agent for testing without API calls."""

    def __init__(self, memory=None, max_steps=8, allow_write=False):
        self.memory = memory
        self.max_steps = max(1, min(max_steps, 15))
        self.allow_write = allow_write

    def run(self, session_id, goal, context="", on_event=None):

        def emit(event):
            if on_event:
                on_event(event)

        if not goal.strip():
            raise ValueError("Please provide a goal.")

        emit({
            "type": "status",
            "content": "Offline Demo Mode: creating a local execution plan."
        })

        plan = [
            "1. Understand the user's goal.",
            "2. Get the current local date and time.",
            "3. Calculate a sample result.",
            "4. Deliberately test recovery using a missing file.",
            "5. Generate a structured final report."
        ]

        emit({
            "type": "plan",
            "content": "\n".join(plan)
        })

        actions = []
        findings = []
        errors = []

        tasks = [
            ("current_time", {"timezone": "Asia/Kolkata"}),
            ("calculate", {"expression": "125 * 8"}),
            ("read_file", {"path": "offline_test_missing.txt"})
        ]

        for step, (name, arguments) in enumerate(
            tasks[:self.max_steps], start=1
        ):

            emit({
                "type": "tool_start",
                "name": name,
                "arguments": arguments
            })

            try:
                result = execute_tool(
                    name,
                    arguments,
                    allow_write=self.allow_write
                )

                status = "success"
                findings.append(f"{name}: {result}")

            except Exception as exc:
                result = f"{type(exc).__name__}: {exc}"
                status = "error"
                errors.append(result)

                findings.append(
                    f"{name} failed. The agent captured the error "
                    "and continued execution."
                )

            actions.append(
                f"{step}. {name}: {status}"
            )

            emit({
                "type": "tool",
                "step": step,
                "name": name,
                "arguments": arguments,
                "result": result,
                "status": status
            })

        report = f"""# Agent Final Report

## Outcome
Offline execution completed.

## Goal
{goal}

## Additional Context
{context if context.strip() else "None provided."}

## Key Findings
{chr(10).join("- " + item for item in findings)}

## Actions Taken
{chr(10).join("- " + item for item in actions)}

## Files Created
No files were created during this run.

## Limitations
- Planning and tool selection use predefined local logic.
- No OpenAI API calls were made.
- Web research and advanced AI reasoning are not performed.
- {"Missing-file recovery was tested." if errors else "Missing-file recovery was not executed in this run."}

## Error Recovery
{len(errors)} error(s) captured. The agent continued after the expected missing-file failure.

## Suggested Next Steps
- Test additional goals and tool combinations.
- Add more local planning rules.
- Enable OpenAI Mode when API access is available.
"""

        emit({
            "type": "complete",
            "content": "Offline execution completed."
        })

        if self.memory:
            self.memory.add(
                session_id,
                "assistant",
                report
            )

        return report

