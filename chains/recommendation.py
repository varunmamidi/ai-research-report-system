from typing import List
from pydantic import BaseModel
from chains.base import Point, run_stage


class Recommendations(BaseModel):
    recommendations: List[Point]


def recommendation(llm, tracker, **values):
    return run_stage(llm, "recommendation", Recommendations, tracker, **values)
