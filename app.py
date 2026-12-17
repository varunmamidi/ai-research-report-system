from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
from research_pipeline import research, ask


def main():
    while True:
        topic = input("\nResearch topic (or /exit): ").strip()
        if topic == "/exit":
            return
        try:
            report, session, llm = research(topic)
        except Exception as e:
            print(f"Error: {e}")
            continue
        Path("outputs").mkdir(exist_ok=True)
        Path("outputs/research_report.md").write_text(report, encoding="utf-8")
        print(report, "\n\n" + session.tracker.summary(len(session.docs)))
        while True:
            question = input("\nFollow-up (/new or /exit): ").strip()
            if question == "/exit":
                return
            if question == "/new":
                break
            print(ask(session, llm, question))


if __name__ == "__main__":
    main()
