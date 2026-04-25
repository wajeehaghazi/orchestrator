from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

from nodes.orchestrator import orchestrator
from nodes.worker import llm_call
from nodes.synthesizer import synthesizer
from state.state import State


def assign_workers(state: State):
    """
    Create one worker per section
    """
    return [
        Send("llm_call", {"section": s})
        for s in state["sections"]
    ]


# Build workflow
builder = StateGraph(State)

builder.add_node("orchestrator", orchestrator)
builder.add_node("llm_call", llm_call)
builder.add_node("synthesizer", synthesizer)

builder.add_edge(START, "orchestrator")

builder.add_conditional_edges(
    "orchestrator",
    assign_workers,
    ["llm_call"]
)

builder.add_edge("llm_call", "synthesizer")
builder.add_edge("synthesizer", END)

workflow = builder.compile()


if __name__ == "__main__":

    print("\nRunning Orchestrator Workflow...\n")

    result = workflow.invoke(
        {
            "topic": "Create a report on LLM scaling laws"
        }
    )

    print("\nFINAL REPORT:\n")
    print(result["final_report"])