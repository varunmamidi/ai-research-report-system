from typing import List
from pydantic import BaseModel
from chains.base import Point, run_stage


class Narrative(BaseModel):
    executive_summary: str
    scope: str
    conclusion: str
    evidence_gaps: List[str]


def report_generation(llm, tracker, **values):
    return run_stage(llm, "report_generation", Narrative, tracker, **values)
