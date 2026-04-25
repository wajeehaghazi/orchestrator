from langchain_core.messages import SystemMessage, HumanMessage
from utils.llm import llm
from state.state import WorkerState


def llm_call(state: WorkerState):
    """
    Worker writes one section
    """

    section = llm.invoke(
        [
            SystemMessage(
                content="Write a report section using markdown."
            ),
            HumanMessage(
                content=(
                    f"Section name: {state['section'].name}\n"
                    f"Description: {state['section'].description}"
                )
            ),
        ]
    )

    return {
        "completed_sections": [section.content]
    }