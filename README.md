# Autonomous AI Agent

An autonomous agent application that accepts user goals, creates execution plans, executes tools, handles failures, and generates structured reports.

The application provides two execution modes:

- **OpenAI Mode:** Uses an OpenAI model for planning and tool orchestration.
- **Offline Demo Mode:** Uses predefined local planning logic to demonstrate tool execution and error handling without requiring API credits.

## Features

- Natural-language goal input through a Streamlit dashboard.
- Visible execution plan and tool execution trace.
- Multiple tools for calculations, time retrieval, web search, and workspace file operations.
- Tool error handling and failure recovery demonstration.
- Session-based conversation memory.
- Structured final reports.
- Restricted workspace file access.
- Offline execution without OpenAI API calls.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | User interface |
| OpenAI API | AI-powered planning and orchestration |
| DuckDuckGo Search (`ddgs`) | Public web search |
| Python AST | Safe arithmetic expression evaluation |
| pytest | Automated testing |
| JSON | Tool schemas and structured data |

## Project Structure

```text
autonomous_ai_agent/
│
├── agent/
│   ├── __init__.py
│   ├── core.py
│   ├── offline.py
│   ├── memory.py
│   └── tools.py
│
├── tests/
│   ├── test_tools.py
│   └── test_offline_agent.py
│
├── workspace/
│   └── .gitkeep
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── ARCHITECTURE.md
└── README.md
```

## Prerequisites

Install the following before running the application:

- Python 3.10 or later.
- pip (Python package installer).
- Git.
- An internet connection for installing packages and using web search.
- An OpenAI API key and available API credits for OpenAI Mode only.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd autonomous_ai_agent
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual GitHub repository URL.

Alternatively, if you already have the project on your computer, open its directory:

```powershell
cd C:\autonomous_ai_agent
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Example:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4.1-mini
```

Replace the placeholder with your own API key if you intend to use OpenAI Mode.

**Security:** Never commit your `.env` file or expose your API key in GitHub.

## Running the Application

Start the Streamlit dashboard:

```powershell
python -m streamlit run app.py
```

Streamlit will provide a local URL, normally:

```text
http://localhost:8501
```

Open that URL in your browser.

## Choosing an Execution Mode

### 1. Offline Demo Mode

Select **Offline Demo Mode** in the dashboard.

This mode:

- Does not call the OpenAI API.
- Uses predefined local execution steps.
- Executes the calculator and current-time tools.
- Deliberately attempts to read a nonexistent file.
- Captures the expected error and continues execution.
- Generates a structured final report.

No OpenAI API credits are required.

Note: Offline Demo Mode demonstrates predefined orchestration and recovery. It does not provide dynamic LLM-based reasoning.

### 2. OpenAI Mode

Select **OpenAI Mode** in the dashboard.

Provide your OpenAI API key and model configuration.

The agent:

1. Receives the user's goal.
2. Creates an execution plan.
3. Selects appropriate tools.
4. Executes tool calls.
5. Observes tool results and errors.
6. Generates a final report.

OpenAI Mode requires an active API account with available credits. API usage may incur charges.

## Available Tools

| Tool | Description |
|---|---|
| `calculate` | Evaluates basic arithmetic expressions safely. |
| `current_time` | Retrieves the current time for a specified timezone. |
| `web_search` | Searches public web information. |
| `list_files` | Lists files in the agent workspace. |
| `read_file` | Reads files from the workspace. |
| `write_file` | Writes files into the workspace when permission is enabled. |

## Example Test Goal

Try this goal in Offline Demo Mode:

```text
Calculate the total cost of 8 products if each product costs 125.
Check the current time and demonstrate how the agent handles a missing file.
```

Expected behavior:

- An execution plan is displayed.
- The current-time tool executes successfully.
- The calculator returns 1000.
- The missing-file operation produces an expected error.
- The agent continues and generates a final report.

## Running Automated Tests

Run the test suite:

```powershell
python -m pytest tests/ -v
```

To run only the offline agent tests:

```powershell
python -m pytest tests/test_offline_agent.py -v
```

## Safety and Limitations

- File operations are restricted to the project workspace.
- File writes require explicit permission through the dashboard.
- Shell execution and unrestricted computer access are not provided.
- Web search requires an internet connection.
- OpenAI Mode depends on API availability and credits.
- Offline Demo Mode uses predefined logic rather than dynamic AI reasoning.
- The demonstration recovery scenario uses an intentionally missing file.

## Architecture

See [ARCHITECTURE.md](ARCHITECTURE.md) for the architecture diagram, module descriptions, and execution flow.

## Future Improvements

- More flexible goal decomposition in Offline Mode.
- Improved retry strategies and recovery mechanisms.
- Additional tools and integrations.
- Better planning and task evaluation.
- More comprehensive automated tests.
- Improved persistent memory and execution logging.

## Author

Developed as an Agentic AI Engineer Intern take-home assignment.

---

**Project:** Autonomous AI Agent  
**Language:** Python  
**Interface:** Streamlit