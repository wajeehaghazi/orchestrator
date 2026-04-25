from typing import TypedDict, Annotated, List
import operator
from pydantic import BaseModel, Field


# Schema for structured output
class Section(BaseModel):
    name: str = Field(
        description="Name for this section of the report."
    )
    description: str = Field(
        description="Brief overview of this section."
    )


class Sections(BaseModel):
    sections: List[Section]


# Graph State
class State(TypedDict):
    topic: str
    sections: List[Section]
    completed_sections: Annotated[
        list,
        operator.add
    ]
    final_report: str


# Worker State
class WorkerState(TypedDict):
    section: Section
    completed_sections: Annotated[
        list,
        operator.add
    ]