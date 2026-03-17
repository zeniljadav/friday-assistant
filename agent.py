from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated, Sequence
import operator

class AgentState(TypedDict):
    messages: Annotated[Sequence[str], operator.add]

def call_model(state: AgentState):
    # Logic: 1. Fetch memory from DB, 2. Call LLM, 3. Return response
    return {"messages": ["F.R.I.D.A.Y.: Systems online. How can I help?"]}

workflow = StateGraph(AgentState)
workflow.add_node("assistant", call_model)
workflow.set_entry_point("assistant")
workflow.add_edge("assistant", END)
app_instance = workflow.compile()
