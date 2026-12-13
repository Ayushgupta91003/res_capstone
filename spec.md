# KnowBase · technical specification

Personal-PC reference implementation. Formal peer review for the company build is pending. Owners are Ayush Gupta and Param Srivastava. Record the actual reviewer, date, findings and approval here before the formal build.

## Problem
Support teams spend time finding answers in scattered documents. A developer support assistant should answer from the indexed material, show the exact evidence and abstain when the evidence is insufficient. The demo uses the publicly available FastAPI tutorial.

## User stories and acceptance
- As a developer I can ask a natural-language question and see an exact quote with file, section and PDF page when applicable.
- As a developer I can ask a short follow-up using the same session ID, with context isolated between sessions.
- As a developer I can filter results by file format. An unsupported question returns “I don't have that in the knowledge base.”
- As a maintainer I can add, edit and remove corpus files and refresh the index without stale results.
- As an evaluator I can reproduce at least 20 labeled Q/A cases, retrieval hit-rate@5, evidence faithfulness and per-case traces.

## Design
Python 3.11+, FastAPI, LangChain, Chroma and local MiniLM embeddings. File ingestion splits text by sections and then by overlapping character windows. The disk corpus is authoritative. A refresh builds an isolated index before replacing the live reference. Sessions retain the last successful search query for bounded reference resolution.

Each chunk carries source (file name), title, section, format, page (0 if unavailable). Ask receives question, optional session_id and optional format. Ask returns answer, citation, abstained, mode and retrieval trace. Reindex reads the configured local corpus and returns document and chunk counts. The browser simply calls these endpoints.

Claude, when configured, selects a short verbatim quote and evidence ID from a bounded list. The server verifies both before rendering a citation. With no key, the local selector returns a cited passage in retrieval order after a lexical overlap check. This bounds fabrication but cannot prove that a quote answers a question. Evaluation separates answer correctness from quote validity. Treat documents and questions as untrusted input. The model has no tools and receives no prior answer, keys or local paths. Demo is loopback-only and uses public documents.

## Verification
Test happy path, unknown question, bad request, filtering, follow-up isolation, reindex changes, and fabricated evidence rejection. Report local and Claude runs separately. Confirm CI and review status in the actual submission repository.
