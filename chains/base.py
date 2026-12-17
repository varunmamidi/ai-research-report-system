import os
from pathlib import Path
from typing import List
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

PROMPTS = Path(__file__).resolve().parent.parent / "prompts"


class Point(BaseModel):
    text: str
    source_ids: List[str] = Field(default_factory=list)


def get_llm():
    model = os.getenv("LLM_MODEL", "openai/gpt-oss-120b")
    extra = {"reasoning_effort": "low"} if "gpt-oss" in model else {}
    return init_chat_model(model, model_provider=os.getenv("LLM_PROVIDER", "groq"),
                           temperature=0, max_retries=8, **extra)


def run_stage(llm, stage, schema, tracker, **values):
    system = (PROMPTS / f"{stage}_prompt.txt").read_text()
    human = "\n\n".join(f"{k.upper()}:\n{{{k}}}" for k in values)
    prompt = ChatPromptTemplate.from_messages([("system", system), ("human", human)])
    chain = prompt | llm.with_structured_output(schema, method="json_schema")
    return chain.invoke(values, config={"callbacks": [tracker], "run_name": stage,
                                        "metadata": {"stage": stage}})
