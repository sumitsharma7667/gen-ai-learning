# 
import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise RuntimeError("GROQ_API_KEY is not set in environment or .env")

# 1. LLM Model Integration
model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0,
)

# 2. Tools
TICKETS = {
    "INC-101": {"service": "auth-api", "status": "investigating", "severity": "sev-2"},
    "INC-102": {"service": "billing-worker", "status": "resolved", "severity": "sev-3"},
}

@tool
def get_incident_status(incident_id: str) -> str:
    """Look up current status and severity for an incident ID like INC-101."""
    ticket = TICKETS.get(incident_id.upper())
    if not ticket:
        return f"No incident found for {incident_id}"
    return (
        f"{incident_id.upper()}: service={ticket['service']}, "
        f"status={ticket['status']}, severity={ticket['severity']}"
    )

@tool
def add_minutes(base_minutes: int, delta_minutes: int) -> int:
    """Add delta_minutes to base_minutes for SLA or escalation ETA math."""
    return base_minutes + delta_minutes

# 3. Agent with Chat History (checkpointer)
checkpointer = InMemorySaver()

agent = create_agent(
    model=model,
    tools=[get_incident_status, add_minutes],
    system_prompt=(
        "You are an on-call engineering assistant. "
        "Always call tools for incident lookups or math instead of guessing."
    ),
    checkpointer=checkpointer,
)

config = {"configurable": {"thread_id": "oncall-session-1"}}

# Turn 1
r1 = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "Check INC-101 and add 45 minutes to a 30-minute escalation ETA.",
            }
        ]
    },
    config=config,
)
print("Turn 1:", r1["messages"][-1].content)

# Turn 2 (follows up on INC-101 and previous ETA without repeating context)
r2 = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "Add 15 more minutes to that ETA, and compare it with INC-102.",
            }
        ]
    },
    config=config,
)
print("Turn 2:", r2["messages"][-1].content)
