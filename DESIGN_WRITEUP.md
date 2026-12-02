# Autonomous AI Agent – Design Decisions and Limitations

## 1. Project Overview

The Autonomous AI Agent is designed to accept high-level user goals, create execution plans, execute tools, handle unexpected failures, and generate structured reports.

The application provides two execution modes: OpenAI Mode for LLM-powered planning and tool orchestration, and Offline Demo Mode for local execution without API calls.

## 2. Design Decisions

**Modular architecture:** The project separates the user interface, agent orchestration, tool execution, and memory management into different Python modules. This improves maintainability and makes individual components easier to test.

**Tool-based execution:** The agent uses separate tools for arithmetic calculations, current-time retrieval, web search, and workspace file operations. This demonstrates how an agent can interact with external capabilities instead of relying only on text generation.

**Safety:** Arithmetic expressions are evaluated using Python's AST with an allowlist of supported operators. File access is restricted to the project workspace, and file writes require explicit permission.

**Error handling:** Tool exceptions are captured and returned as execution results. Offline Demo Mode deliberately attempts to read a nonexistent file to demonstrate error capture and continued execution.

**Offline development:** A separate rule-based agent allows development and testing without OpenAI API credits while preserving the OpenAI integration for future use.

## 3. Limitations

- Offline Demo Mode uses predefined execution steps rather than dynamic AI reasoning.
- The offline agent currently follows a fixed sequence of tools instead of selecting tools dynamically based on arbitrary goals.
- Web search requires an internet connection.
- OpenAI Mode requires an API key and available API credits.
- The demonstrated recovery behavior is limited to the implemented tool execution flow.

## 4. Future Improvements

- Implement more flexible goal decomposition and dynamic planning.
- Add retry policies and more advanced recovery strategies.
- Improve tool selection based on execution results.
- Add more tools and external integrations.
- Expand automated tests for edge cases and failure scenarios.
- Improve persistent memory and execution logging.

## 5. Conclusion

The project demonstrates the core components of an agentic application: goal input, planning, tool orchestration, observation of results, error handling, and structured reporting. The offline implementation makes the core workflow testable without API expenditure, while the OpenAI integration provides a path toward more dynamic agent behavior.