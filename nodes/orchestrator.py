from langchain_core.messages import SystemMessage, HumanMessage
from utils.planner import planner
from state.state import State


def orchestrator(state: State):
    """
    Generates a plan for the report
    """

    report_sections = planner.invoke(
        [
            SystemMessage(
                content="Generate a plan for the report."
            ),
            HumanMessage(
                content=f"Here is the report topic: {state['topic']}"
            ),
        ]
    )

    return {
        "sections": report_sections.sections
    }