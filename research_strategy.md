# Research Strategy

## Data collection
Public URLs from web_sources.txt are chosen for relevance and loaded with WebBaseLoader. PDFs use PyPDFLoader, text articles use TextLoader. No paywalls or protections are bypassed. A failed source is reported and skipped.

## Preprocessing
Navigation tags are removed, whitespace and hyphenated breaks fixed, lines repeated on every page of a PDF (3+ pages) dropped, duplicate and near-empty documents removed. Metadata: URL, title, file name, page.

## Pipeline
Six stages, each with its own prompt and Pydantic schema. The plan guides summarization; the summary feeds insights, risks and recommendations; those feed the report. Separate stages make outputs traceable and failures isolated.

## Prompts and grounding
ChatPromptTemplate loads prompt files defining role, task, input, rules, missing-information behaviour and output.

## Citations and conflicts
Metadata stays on documents; code maps IDs to references. Conflicts are a separate field and report section.

## Memory
One ResearchSession per topic with LangChain chat history; the last five turns help interpret questions.

## Monitoring
LangSmith is enabled through environment variables. TokenTracker records tokens, calls, time and cost.
