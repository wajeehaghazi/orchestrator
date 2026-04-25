from state.state import State


def synthesizer(state: State):
    """
    Combine all sections into final report
    """

    completed_sections = state["completed_sections"]

    final_report = "\n\n---\n\n".join(completed_sections)

    return {
        "final_report": final_report
    }