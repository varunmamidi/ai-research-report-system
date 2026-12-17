from pathlib import Path
from langchain_community.document_loaders import WebBaseLoader, PyPDFLoader, TextLoader
from langchain_core.documents import Document

NOISE = ["script", "style", "nav", "header", "footer", "aside", "form", "noscript"]


def load_web(url):
    loader = WebBaseLoader(url, raise_for_status=True, requests_kwargs={"timeout": 20})
    soup = loader.scrape()
    title = soup.title.get_text(strip=True) if soup.title else url
    for tag in soup(NOISE):
        tag.decompose()
    body = soup.find("article") or soup.find("main") or soup.body or soup
    meta = {"source": url, "title": title, "type": "web"}
    return [Document(page_content=body.get_text("\n"), metadata=meta)]


def load_file(path):
    path = Path(path)
    pdf = path.suffix.lower() == ".pdf"
    docs = (PyPDFLoader(str(path)) if pdf else TextLoader(str(path), encoding="utf-8")).load()
    for d in docs:
        d.metadata = {"source": path.name, "title": path.stem, "type": "pdf" if pdf else "article",
                      **({"page": d.metadata.get("page", 0) + 1} if pdf else {})}
    return docs


def collect(urls_file="web_sources.txt", data_dir="data"):
    docs, failures = [], []
    urls = []
    if Path(urls_file).exists():
        urls = [u.strip() for u in Path(urls_file).read_text().splitlines() if u.strip()]
    files = sorted(p for p in Path(data_dir).rglob("*") if p.suffix.lower() in {".pdf", ".txt", ".md"})
    for item, loader in [(u, load_web) for u in urls] + [(f, load_file) for f in files]:
        try:
            docs += loader(item)
        except Exception as e:
            failures.append(f"{item}: {type(e).__name__}: {e}")
    return docs, failures
