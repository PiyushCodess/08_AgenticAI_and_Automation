from langgraph.graph import StateGraph, END
class State(dict):
    pass

def step1(state):
    state["research"] = "AI trends: GenAI, Agentic AI, Edge AI"
    return state

def step2(state):
    state["summary"] = f"Summary based on {state['research']}"
    return state

workflow = StateGraph(State)
workflow.add_node("researcher", step1)
workflow.add_node("writer", step2)

workflow.add_edge("researcher", "writer")
workflow.set_entry_point("researcher")
workflow.set_finish_point("writer")

app = workflow.compile()
result = app.invoke(State())
print(result)
