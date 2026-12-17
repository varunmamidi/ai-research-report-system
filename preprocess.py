import hashlib
import os
import re
from collections import Counter


def clean_text(text):
    text = text.replace("\r", "\n")
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    text = re.sub(r"[ \t\xa0]+", " ", text)
    text = re.sub(r" ?\n ?", "\n", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def repeated_lines(docs):
    counts, pages = Counter(), Counter()
    for d in docs:
        if d.metadata["type"] == "pdf":
            name = d.metadata["source"]
            pages[name] += 1
            counts.update((name, line) for line in set(clean_text(d.page_content).split("\n")) if line)
    return {key for key, n in counts.items() if pages[key[0]] > 2 and n == pages[key[0]]}


def select(docs, topic, limit):
    words = {w for w in re.findall(r"\w+", topic.lower()) if len(w) > 3}
    pages = [d for d in docs if d.metadata["type"] == "pdf"]
    others = [d for d in docs if d.metadata["type"] != "pdf"][:limit]
    pages.sort(key=lambda d: -sum(d.page_content.lower().count(w) for w in words))
    chosen = {id(d) for d in others + pages[:max(limit - len(others), 0)]}
    return [d for d in docs if id(d) in chosen]


def best_pieces(docs, words, share, size=800):
    pieces = []
    for n, d in enumerate(docs):
        for start in range(0, len(d.page_content), size):
            text = d.page_content[start:start + size]
            score = sum(min(text.lower().count(w), 3) for w in words)
            pieces.append((-score, n, start, text))
    chosen = sorted(sorted(pieces)[:max(1, share // size)], key=lambda p: (p[1], p[2]))
    result = []
    for n in dict.fromkeys(p[1] for p in chosen):
        docs[n].page_content = "\n...\n".join(p[3] for p in chosen if p[1] == n)
        result.append(docs[n])
    return result


def preprocess(docs, topic=""):
    total = int(os.getenv("MAX_TOTAL_CHARS", "10000"))
    words = {w for w in re.findall(r"[a-z]{4,}", topic.lower())} | {"risk", "cost", "adoption", "security"}
    repeated, seen, files = repeated_lines(docs), set(), {}
    for d in docs:
        lines = clean_text(d.page_content).split("\n")
        text = "\n".join(x for x in lines if (d.metadata["source"], x) not in repeated).strip()
        digest = hashlib.sha256(text.lower().encode()).hexdigest()
        if len(text) < 80 or digest in seen:
            continue
        seen.add(digest)
        d.page_content = text
        files.setdefault(d.metadata["source"], []).append(d)
    result = []
    for group in files.values():
        result += best_pieces(group, words, total // len(files))
    for i, d in enumerate(result, 1):
        d.metadata["id"] = f"S{i}"
    return result


def as_corpus(docs):
    return "\n\n".join(f"[{d.metadata['id']}] {d.metadata['title']}\n{d.page_content}" for d in docs)