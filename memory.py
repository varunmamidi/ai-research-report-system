from langchain_core.chat_history import InMemoryChatMessageHistory


class ResearchSession:
    def __init__(self, topic, docs, findings, tracker):
        self.topic, self.docs, self.findings, self.tracker = topic, docs, findings, tracker
        self.history = InMemoryChatMessageHistory()

    def recent(self, turns=5):
        return "\n".join(f"{m.type}: {m.content}" for m in self.history.messages[-2 * turns:]) or "None"

    def remember(self, question, answer):
        self.history.add_user_message(question)
        self.history.add_ai_message(answer)
