from typing import List
from pydantic import BaseModel
from chains.base import Point, run_stage


class Risks(BaseModel):
    source_supported: List[Point]
    analytical: List[Point]


def risk_analysis(llm, tracker, **values):
    return run_stage(llm, "risk_analysis", Risks, tracker, **values)
