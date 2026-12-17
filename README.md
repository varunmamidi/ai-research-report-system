# Assignment 4: AI Research & Report Generation System

## Overview
A command-line LangChain app that turns a topic plus web pages, PDFs and articles into a cited report, then answers follow-up questions.

## LangChain concepts
WebBaseLoader, PyPDFLoader, TextLoader, ChatPromptTemplate, multi-stage chains, document metadata, structured output, InMemoryChatMessageHistory, callback token tracking, LangSmith tracing.

## Architecture
Topic -> load -> preprocess -> topic analysis -> summarization -> insights -> risks -> recommendations -> report -> citations -> follow-up

## Structure
app.py, data_loader.py, preprocess.py, research_pipeline.py, memory.py, monitoring.py, chains/, prompts/, data/, outputs/, make_test_log.py

## Supported sources
Public web pages, PDF, TXT, Markdown.

## Setup
Python 3.10+.

    python -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env

On Windows use `venv\Scripts\activate` and `copy`.

## Configuration
The default is Groq with openai/gpt-oss-120b. Create a key at https://console.groq.com/keys and set GROQ_API_KEY in .env. The free plan limits tokens per minute, so a run may pause while it retries. For LangSmith set LANGSMITH_TRACING, LANGSMITH_API_KEY and LANGSMITH_PROJECT.

## Run
    python app.py
    python make_test_log.py

Enter a topic at the prompt. Add URLs to web_sources.txt and files to data/pdfs or data/articles. Use /new for a new session.

The files in data/ are synthetic test material with a deliberate disagreement. Replace them with real documents, matched to your topic, before using a report for anything.

## Citations
Each source (each PDF page) gets an ID such as S1. The model returns IDs per statement, unknown IDs are dropped, and the source list is built from metadata, not by the model.

## Follow-ups
The session keeps the topic, findings, sources and recent turns. Facts come from the sources; vague questions trigger a clarification.

## Token tracking
A callback records input and output tokens per stage, call count, time and optional cost.

## Example topics
Impact of Generative AI on Software Development; Trends in Agentic AI; Cloud Adoption in Enterprises; Evolution of RAG.

## Known limitations
All sources share a MAX_TOTAL_CHARS budget, so each is truncated. All sources go in one context, with no vector retrieval. ID checks do not prove a source supports a claim, and narrative sections carry no inline citations. JavaScript-only pages may load little text. Memory is lost on exit.
