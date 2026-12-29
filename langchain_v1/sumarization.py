from typing import Annotated, Literal, TypedDict
from langchain_core.messages import AnyMessage, HumanMessage
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.types import Command, interrupt
from pydantic import BaseModel, Field
import os
from dotenv import load_dotenv

load_dotenv()

os.getenv("GROQ_API_KEY")

# 1. STRUCTURED OUTPUT SCHEMA
class TriageDecision(BaseModel):
    action: Literal["approve_refund", "reject", "need_info"]
    amount: float = Field(description="Refund amount in INR")
    reason: str


class SupportState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    summary: str
    decision: dict | None
    final_status: str


# GROQ LLM (requires GROQ_API_KEY in env)
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
)
structured_llm = llm.with_structured_output(TriageDecision)


# Step A: SUMMARIZATION
def summarize_node(state: SupportState) -> dict:
    if len(state["messages"]) <= 4:
        return {}

    prompt = (
        "Is conversation ka short factual summary banao (order id, issue, amount):\n"
        f"Purani summary: {state.get('summary', '')}\n"
        f"Messages: {[m.content for m in state['messages'][-4:]]}"
    )
    res = llm.invoke(prompt)
    return {"summary": res.content}


# Step B: STRUCTURED OUTPUT
def decide_node(state: SupportState) -> dict:
    context = state.get("summary") or state["messages"][-1].content
    decision: TriageDecision = structured_llm.invoke(
        f"Is support case ka decision do:\n{context}"
    )
    return {"decision": decision.model_dump()}


# Step C: HUMAN-IN-THE-LOOP
def human_approval_node(state: SupportState) -> dict:
    decision = state["decision"] or {}
    if decision.get("action") != "approve_refund":
        return {"final_status": f"Skipped: {decision.get('action')}"}

    approval = interrupt({
        "question": "Kya refund approve karna hai?",
        "details": decision,
    })

    if approval == "yes":
        return {"final_status": f"Refund approved: ₹{decision['amount']}"}
    return {"final_status": "Refund rejected by human"}


builder = StateGraph(SupportState)
builder.add_node("summarize", summarize_node)
builder.add_node("decide", decide_node)
builder.add_node("human_approval", human_approval_node)

builder.add_edge(START, "summarize")
builder.add_edge("summarize", "decide")
builder.add_edge("decide", "human_approval")
builder.add_edge("human_approval", END)

checkpointer = InMemorySaver()
graph = builder.compile(checkpointer=checkpointer)

config = {"configurable": {"thread_id": "ticket-402"}}

# Step D: STREAMING (Run 1 -> pauses at interrupt)
for chunk in graph.stream(
    {
        "messages": [HumanMessage(content="Order #402 late aaya, ₹1200 refund chahiye")],
        "summary": "",
        "decision": None,
        "final_status": "",
    },
    config=config,
    stream_mode="updates",
):
    print("STREAM:", chunk)

# Resume after approval (Run 2)
for chunk in graph.stream(Command(resume="yes"), config=config, stream_mode="updates"):
    print("RESUMED STREAM:", chunk)
