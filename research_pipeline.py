from pydantic import BaseModel
from langsmith import traceable
from chains.base import get_llm, run_stage
from chains.topic_analysis import topic_analysis
from chains.summarization import summarization, Summary
from chains.insight_extraction import insight_extraction, Insights
from chains.risk_analysis import risk_analysis, Risks
from chains.recommendation import recommendation, Recommendations
from chains.report_generation import report_generation, Narrative
from data_loader import collect
from memory import ResearchSession
from monitoring import TokenTracker
from preprocess import preprocess, as_corpus


class Answer(BaseModel):
    needs_clarification: bool
    answer: str
    source_ids: list[str]


def dump(obj):
    return obj.model_dump_json() if obj else "Unavailable"


def cite(ids, docs, fallback="no supporting source"):
    known = {d.metadata["id"] for d in docs}
    valid = [i for i in dict.fromkeys(ids) if i in known]
    return f" [{', '.join(valid)}]" if valid else f" [{fallback}]"


def reference(d):
    m = d.metadata
    page = f", Page {m['page']}" if "page" in m else ""
    return f"- [{m['id']}] {m['title']} | {m['source']}{page}"


def render(topic, docs, parts, errors):
    summary, insights, risks, recs, story = parts

    def section(title, points, fallback="no supporting source"):
        body = [f"- {p.text}{cite(p.source_ids, docs, fallback)}" for p in points]
        return [f"\n## {title}"] + (body or ["Insufficient evidence or stage unavailable."])

    out = [f"# Research Report: {topic}", "\n## Executive Summary",
           story.executive_summary if story else "Unavailable.",
           "\n## Research Scope", story.scope if story else "Unavailable."]
    out += section("Key Findings (source-based and synthesized)", insights.findings if insights else [])
    out += section("Key Insights (analysis)", insights.insights if insights else [], "analysis")
    out += section("Source Conflicts", summary.conflicts) if summary and summary.conflicts else []
    out += section("Risks Supported by Sources", risks.source_supported if risks else [])
    out += section("Analytical Risk Implications", risks.analytical if risks else [], "analysis")
    out += section("Recommendations", recs.recommendations if recs else [], "analysis")
    if story and story.evidence_gaps:
        out += ["\n## Evidence Gaps"] + [f"- {g}" for g in story.evidence_gaps]
    out += ["\n## Conclusion", story.conclusion if story else "Unavailable."]
    groups = [summary and summary.conflicts, insights and insights.findings, insights and insights.insights,
              risks and risks.source_supported, risks and risks.analytical, recs and recs.recommendations]
    used = {i for group in groups if group for point in group for i in point.source_ids}
    out += ["\n## Sources"] + [reference(d) for d in docs if d.metadata["id"] in used]
    if errors:
        out += ["\n## Processing Errors"] + [f"- {e}" for e in errors]
    return "\n".join(out)


@traceable(name="research_pipeline")
def research(topic, llm=None, urls_file="web_sources.txt", data_dir="data"):
    topic = (topic or "").strip()
    if not topic:
        raise ValueError("Research topic must not be empty.")
    raw, errors = collect(urls_file, data_dir)
    docs = preprocess(raw, topic)
    if not docs:
        raise ValueError("No usable source content. " + "; ".join(errors))
    llm, tracker = llm or get_llm(), TokenTracker()

    def safe(fn, **values):
        try:
            return fn(llm, tracker, **values)
        except Exception as e:
            errors.append(f"{fn.__name__} failed: {type(e).__name__}: {e}")
            return None

    plan = safe(topic_analysis, topic=topic)
    summary = safe(summarization, topic=topic, plan=dump(plan), corpus=as_corpus(docs))
    insights = risks = recs = story = None
    if summary:
        insights = safe(insight_extraction, topic=topic, summary=dump(summary))
        risks = safe(risk_analysis, topic=topic, summary=dump(summary), insights=dump(insights))
        recs = safe(recommendation, topic=topic, insights=dump(insights), risks=dump(risks))
        story = safe(report_generation, topic=topic, insights=dump(insights), risks=dump(risks),
                     recommendations=dump(recs))
    report = render(topic, docs, (summary, insights, risks, recs, story), errors)
    findings = f"{dump(insights)}\n{dump(risks)}"
    session = ResearchSession(topic, docs, findings, tracker)
    session.stages = {"Sources loaded": "\n".join(reference(d) for d in docs),
                      "Loading errors": "\n".join(errors) or "None",
                      "Topic analysis": dump(plan), "Summarization": dump(summary),
                      "Insight extraction": dump(insights), "Risk identification": dump(risks)}
    return report, session, llm


def ask(session, llm, question):
    if not question.strip():
        return "Please enter a question."
    try:
        result = run_stage(llm, "followup", Answer, session.tracker, topic=session.topic,
                           findings=session.findings, corpus=as_corpus(session.docs),
                           history=session.recent(), question=question)
    except Exception as e:
        return f"Follow-up failed: {type(e).__name__}: {e}"
    text = result.answer.strip()
    if result.needs_clarification:
        text = text or "Could you clarify which risk, finding or source you mean?"
    elif not text or not set(result.source_ids) & {d.metadata["id"] for d in session.docs}:
        text = "The collected sources are insufficient to answer this question."
    else:
        used = [d for d in session.docs if d.metadata["id"] in result.source_ids]
        text += cite(result.source_ids, session.docs) + "".join("\n" + reference(d) for d in used)
    session.remember(question, text)
    return text