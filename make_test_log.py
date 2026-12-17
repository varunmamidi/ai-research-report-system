from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
from research_pipeline import research, ask


TOPIC = "Enterprise adoption of Agentic AI: benefits, limitations and risks"
QUESTIONS = ["Which of these risks is most relevant to financial institutions?",
             "Which sources discussed implementation cost?",
             "What about that one?",
             "Do the sources disagree about adoption?",
             "What will adoption be in Antarctica in 2040?"]


def main():
    log = ["# Test Log"]
    try:
        research("   ")
    except ValueError as e:
        log += ["## Empty topic", str(e)]
    report, session, llm = research(TOPIC)
    for name, output in session.stages.items():
        log += [f"## {name}", output]
    log += ["## Full report", report]
    for q in QUESTIONS:
        log += [f"## Follow-up: {q}", ask(session, llm, q)]
    log += ["## Token usage", session.tracker.summary(len(session.docs))]
    Path("outputs/research_report.md").write_text(report, encoding="utf-8")
    Path("test_log.md").write_text("\n\n".join(log), encoding="utf-8")


if __name__ == "__main__":
    main()