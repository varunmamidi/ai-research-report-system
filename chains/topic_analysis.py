from typing import List
from pydantic import BaseModel
from chains.base import Point, run_stage


class TopicAnalysis(BaseModel):
    subject: str
    objective: str
    subtopics: List[str]
    key_questions: List[str]
    evidence_needed: List[str]
    themes: List[str]


def topic_analysis(llm, tracker, **values):
    return run_stage(llm, "topic_analysis", TopicAnalysis, tracker, **values)
