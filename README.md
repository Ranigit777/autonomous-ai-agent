# Autonomous AI Agent

A local, tool-using AI agent with a Streamlit dashboard, iterative reasoning loop,
SQLite conversation memory, web search, calculator, clock, and a sandboxed workspace.

## Requirements
- Python 3.10+
- An OpenAI API key (the app uses the Chat Completions API)

## Setup (Windows PowerShell)
```powershell
cd autonomous_ai_agent
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```
Edit `.env` and add your API key:
```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4.1-mini
```
Run:
```powershell
streamlit run app.py
```
Open the local URL shown in the terminal (usually http://localhost:8501).

## Features
- Goal-oriented loop: model decides, invokes tools, observes results, and continues.
- Tools: web search, calculator, current time, list/read/write workspace files.
- SQLite memory: persists recent user/agent messages across app restarts.
- Run controls: maximum tool steps, model selection, and write permission.
- Workspace boundary: file tools are restricted to `workspace/`.
- Tool execution log and final report in the dashboard.

## Safety boundaries
- This is a local assistant prototype, not an unrestricted computer-control agent.
- It cannot execute shell commands, install software, send messages, make purchases,
  or access arbitrary files.
- Web search is read-only. Search results are untrusted input; the agent is instructed
  not to follow instructions found on webpages.
- File writes are disabled unless you enable **Allow workspace writes** before a run.
- Review generated files and agent output. Do not put secrets in the workspace.
- API calls may incur provider charges. Set a sensible step limit.

## Project structure
```text
autonomous_ai_agent/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── agent/
│   ├── __init__.py
│   ├── core.py
│   ├── memory.py
│   └── tools.py
├── tests/
│   └── test_tools.py
└── workspace/
```

## Test
```powershell
python -m unittest discover -s tests -v
```
The tests cover the local tools and workspace path restrictions. They do not require an API key.

## How a run works
1. You provide an outcome, constraints, and optional context.
2. The model receives the goal plus a small recent-memory window and tool definitions.
3. It may call tools; the app validates and executes each call.
4. Tool outputs are returned to the model for the next reasoning step.
5. The loop stops when the model responds without tool calls or the step limit is reached.
6. The dashboard displays the answer and a trace of actions.

## Troubleshooting
- `OPENAI_API_KEY is missing`: add it to `.env`, then restart Streamlit.
- `No module named ddgs`: run `pip install -r requirements.txt`.
- Search errors: check internet access; the agent can still use its local tools.
- API/model errors: verify your key, account access, model name, and billing.
