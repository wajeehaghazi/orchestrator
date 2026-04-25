from state.state import Sections
from utils.llm import llm

# Create planner with structured output
planner = llm.with_structured_output(Sections)