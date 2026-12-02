
import os
import uuid
import json

import streamlit as st
from dotenv import load_dotenv

from agent.core import AutonomousAgent
from agent.offline import OfflineAgent
from agent.memory import MemoryStore

# --------------------------------------------------
# 1. Application configuration
# --------------------------------------------------

load_dotenv()

st.set_page_config(
    page_title="Autonomous AI Agent",
    page_icon="🤖",
    layout="wide",
)

st.title("🤖 Autonomous AI Agent")

st.caption(
    "Set an outcome. The agent plans, uses tools, "
    "observes results, and reports back."
)


# --------------------------------------------------
# 2. Session state
# --------------------------------------------------

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "events" not in st.session_state:
    st.session_state.events = []

if "last_result" not in st.session_state:
    st.session_state.last_result = ""

if "running" not in st.session_state:
    st.session_state.running = False


# --------------------------------------------------
# 3. Memory and configuration
# --------------------------------------------------

memory = MemoryStore()

env_key = os.getenv("OPENAI_API_KEY", "")

with st.sidebar:

    st.header("Agent settings")
    mode = st.radio(
        "Execution mode",
        ["Offline Demo Mode", "OpenAI Mode"],
        index=0,
        help="Offline mode runs without API calls or API credits."
    )

    api_key = st.text_input(
        "OpenAI API key",
        value=env_key,
        type="password",
        help="Stored only in this app session if entered here.",
    )

    model = st.text_input(
        "Model",
        value=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
    )

    max_steps = st.slider(
        "Maximum tool steps",
        min_value=1,
        max_value=15,
        value=8,
    )

    allow_write = st.checkbox(
        "Allow workspace writes",
        value=False,
        help="When disabled, file-write tool calls are rejected.",
    )

    st.divider()

    st.write("**Safety**")

    st.caption(
        "No shell execution, email sending, purchases, "
        "or unrestricted computer access."
    )

    if st.button(
        "Clear this session's memory",
        use_container_width=True,
    ):

        memory.clear(st.session_state.session_id)

        st.session_state.events = []
        st.session_state.last_result = ""

        st.success("Session memory cleared.")


# --------------------------------------------------
# 4. User input
# --------------------------------------------------

goal = st.text_area(
    "What outcome should the agent achieve?",
    height=130,
    placeholder=(
        "Example: Research three practical ways a small "
        "business can use AI. Compare costs, benefits, "
        "risks, and provide source links."
    ),
)

context = st.text_area(
    "Additional context or constraints (optional)",
    height=85,
    placeholder=(
        "Example: Keep it beginner-friendly. "
        "Prefer recent sources."
    ),
)

run_col, reset_col = st.columns([1, 5])

with run_col:
    run_clicked = st.button(
        "▶ Run agent",
        type="primary",
        use_container_width=True,
    )

with reset_col:
    st.caption(
        "The agent may make multiple tool calls. "
        "API usage may incur charges."
    )


# --------------------------------------------------
# 5. Event rendering
# --------------------------------------------------

def render_events(container, events):

    with container.container():

        st.subheader("Execution trace")

        if not events:
            st.info("Waiting for the agent to start.")
            return

        for index, event in enumerate(events, start=1):

            event_type = event.get("type")

            if event_type == "plan":

                st.markdown("### 🧠 Execution plan")

                st.markdown(event.get("content", ""))

                st.divider()

            elif event_type == "status":

                st.info(event.get("content", ""))

            elif event_type == "tool_start":

                name = event.get("name", "Unknown tool")

                with st.expander(
                    f"🔄 Running: {name}",
                    expanded=True,
                ):

                    st.json(event.get("arguments", {}))

            elif event_type == "tool":

                name = event.get("name", "Unknown tool")
                status = event.get("status", "unknown")
                step = event.get("step", index)

                if status == "success":

                    title = f"✅ Step {step}: {name} — Success"

                elif status == "error":

                    title = f"❌ Step {step}: {name} — Failed"

                else:

                    title = f"⚠️ Step {step}: {name} — {status}"

                with st.expander(title, expanded=(status == "error")):

                    st.markdown("**Arguments**")

                    st.json(event.get("arguments", {}))

                    st.markdown("**Tool result**")

                    st.code(
                        str(event.get("result", "")),
                        language="text",
                    )

            elif event_type == "limit":

                st.warning(event.get("content", ""))

            elif event_type == "api_error":

                st.error(event.get("content", ""))

            elif event_type == "complete":

                st.success("Agent completed its run.")


# --------------------------------------------------
# 6. Execute agent
# --------------------------------------------------

if run_clicked:

    if not goal.strip():
        st.warning("Enter a goal before starting.")

    elif mode == "OpenAI Mode" and not api_key.strip():
        st.error(
            "Add your OpenAI API key in the sidebar "
            "or your .env file."
        )

    else:
        st.session_state.events = []
        st.session_state.last_result = ""
        st.session_state.running = True

        trace_placeholder = st.empty()
        status_placeholder = st.empty()

        def log_event(event):
            st.session_state.events.append(event)

            render_events(
                trace_placeholder,
                st.session_state.events
            )

            if event.get("type") == "status":
                status_placeholder.info(event.get("content", ""))

            elif event.get("type") == "complete":
                status_placeholder.success(
                    "Agent execution finished."
                )

            elif event.get("type") == "api_error":
                status_placeholder.error(
                    event.get("content", "")
                )

        try:
            if mode == "Offline Demo Mode":
                agent = OfflineAgent(
                    memory=memory,
                    max_steps=max_steps,
                    allow_write=allow_write
                )

            else:
                agent = AutonomousAgent(
                    api_key=api_key.strip(),
                    model=model.strip(),
                    memory=memory,
                    max_steps=max_steps,
                    allow_write=allow_write
                )

            with st.spinner("Agent is working..."):
                result = agent.run(
                    session_id=st.session_state.session_id,
                    goal=goal.strip(),
                    context=context.strip(),
                    on_event=log_event
                )

            st.session_state.last_result = result

        except Exception as exc:
            st.error(
                f"Agent run failed: {type(exc).__name__}: {exc}"
            )

        finally:
            st.session_state.running = False


# --------------------------------------------------
# 7. Display execution trace after completion
# --------------------------------------------------

if st.session_state.events and not run_clicked:

    render_events(
        st.container(),
        st.session_state.events,
    )


# --------------------------------------------------
# 8. Final report
# --------------------------------------------------

if st.session_state.last_result:

    st.divider()

    st.subheader("📄 Agent Final Report")

    st.markdown(st.session_state.last_result)


# --------------------------------------------------
# 9. Workspace files
# --------------------------------------------------

st.divider()

st.subheader("📁 Workspace")

st.caption(
    "Files created by the agent are stored "
    "in the project's workspace/ folder."
)

workspace_path = os.path.join(
    os.path.dirname(__file__),
    "workspace",
)

if os.path.isdir(workspace_path):

    names = []

    for root, _, filenames in os.walk(workspace_path):

        for filename in filenames:

            full = os.path.join(root, filename)

            names.append(
                os.path.relpath(full, workspace_path)
            )

    if names:

        for name in sorted(names):

            st.write(f"📄 `{name}`")

    else:

        st.info("No workspace files yet.")
