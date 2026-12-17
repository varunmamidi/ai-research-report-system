from typing import List
from pydantic import BaseModel
from chains.base import Point, run_stage


class Summary(BaseModel):
    points: List[Point]
    conflicts: List[Point]


def summarization(llm, tracker, **values):
    return run_stage(llm, "summarization", Summary, tracker, **values)
