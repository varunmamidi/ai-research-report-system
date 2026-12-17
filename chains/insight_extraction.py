from typing import List
from pydantic import BaseModel
from chains.base import Point, run_stage


class Insights(BaseModel):
    findings: List[Point]
    insights: List[Point]


def insight_extraction(llm, tracker, **values):
    return run_stage(llm, "insight_extraction", Insights, tracker, **values)
