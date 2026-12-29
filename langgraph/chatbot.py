from typing import Annotated, Literal, TypedDict
from langchain_core.messages import AnyMessage, HumanMessage
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages


# 1. STATE: Har node ke beech share hone wala data
class TicketState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    category: Literal["refund", "tech", "unknown"]
    resolved: bool


# 2. NODES: Actual kaam karne wale functions
def classify_node(state: TicketState) -> dict:
    last_text = state["messages"][-1].content.lower()
    if "refund" in last_text or "late" in last_text:
        return {"category": "refund"}
    return {"category": "tech"}


def refund_node(state: TicketState) -> dict:
    return {
        "messages": [{"role": "assistant", "content": "Refund policy check ho gayi; approval queued hai."}],
        "resolved": True,
    }


def tech_node(state: TicketState) -> dict:
    return {
        "messages": [{"role": "assistant", "content": "Logs check kar rahe hain; troubleshooting steps bheje gaye."}],
        "resolved": True,
    }


# 3. ROUTING FUNCTION (Conditional Edge ke liye)
def route_by_category(state: TicketState) -> Literal["refund_node", "tech_node"]:
    if state["category"] == "refund":
        return "refund_node"
    return "tech_node"


# 4. GRAPH + EDGES: Connection wiring
builder = StateGraph(TicketState)
builder.add_node("classify", classify_node)
builder.add_node("refund_node", refund_node)
builder.add_node("tech_node", tech_node)

builder.add_edge(START, "classify")                    # Fixed edge
builder.add_conditional_edges("classify", route_by_category)  # Dynamic edge
builder.add_edge("refund_node", END)                   # Fixed edge
builder.add_edge("tech_node", END)                      # Fixed edge

graph = builder.compile()

# Run
result = graph.invoke({
    "messages": [HumanMessage(content="Order #402 late hai, refund chahiye")],
    "category": "unknown",
    "resolved": False,
})

print(result["category"])              # refund
print(result["messages"][-1].content) # Refund policy check ho gayi...

