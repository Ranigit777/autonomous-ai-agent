# Autonomous AI Agent – Architecture

## Overview

The Autonomous AI Agent is designed to accept high-level user goals, create execution plans, execute tools, handle errors, and generate structured reports.

The application supports two execution modes:

1. **OpenAI Mode:** Uses an OpenAI model for planning and tool orchestration.
2. **Offline Demo Mode:** Uses predefined local planning logic to execute tools without requiring API credits.

## Architecture

```mermaid
flowchart TD
    U[User] --> UI[Streamlit Dashboard]
    UI --> MODE{Execution Mode}

    MODE -->|OpenAI| CORE[Autonomous Agent]
    MODE -->|Offline| OFFLINE[Offline Agent]

    CORE --> PLAN[AI Planning and Orchestration]
    PLAN --> TOOLS[Tool Execution Layer]
    OFFLINE --> LOCAL[Local Rule-Based Planning]
    LOCAL --> TOOLS

    CORE <--> API[OpenAI API]
    CORE <--> MEM[Memory Store]
    OFFLINE <--> MEM

    TOOLS --> CALC[Calculator]
    TOOLS --> TIME[Current Time]
    TOOLS --> SEARCH[Web Search]
    TOOLS --> FILES[Workspace File Tools]

    SEARCH <--> WEB[Public Web]
    FILES <--> WS[Workspace Directory]

    TOOLS --> RESULTS[Tool Results and Errors]
    RESULTS --> CORE
    RESULTS --> OFFLINE

    CORE --> REPORT[Final Report]
    OFFLINE --> REPORT
    REPORT --> UI
```

## Main Modules

- `app.py` – Streamlit user interface.
- `agent/core.py` – OpenAI-powered agent orchestration.
- `agent/offline.py` – Local offline execution.
- `agent/tools.py` – Tool definitions and execution.
- `agent/memory.py` – Session memory management.
- `workspace/` – Agent workspace for files.
- `tests/` – Automated test cases.

## Execution Flow

1. The user enters a goal through the dashboard.
2. The user selects OpenAI Mode or Offline Demo Mode.
3. The selected agent creates an execution plan.
4. The agent executes appropriate tools.
5. Tool results and errors are observed.
6. The agent generates a structured final report.
7. The dashboard displays the execution trace and report.

## Error Handling

Tool execution errors are captured and returned to the agent. In Offline Demo Mode, the application deliberately tests a missing-file error and continues execution to demonstrate graceful failure handling.

## Limitations

Offline Demo Mode uses predefined planning logic and does not provide the same dynamic reasoning as an LLM-powered agent. Web search requires an internet connection. OpenAI Mode requires API access and credits.