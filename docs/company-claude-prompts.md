# Rebuild KnowBase with Claude Code

Use these prompts in order from the terminal in the company repository. Start Claude Code using the company's approved login. The Anthropic application key is configured separately in the application shell. Put the case study PDF in Claude Code's context through an approved method. If the reference package is allowed, make it available to Claude as read-only context and ask it to preserve the existing API and evaluation cases.

## 1 · Discovery and technical specification

```text
We are Ayush Gupta and Param Srivastava. Read the supplied Infosys Python Agentic AI capstone PDF and extract the mandatory requirements for Option 1, the Enterprise Knowledge Assistant. The Spring AI shopping guidance describes a separate stack. Use its secret management and graceful failure principles where applicable. Project name: KnowBase. Demo domain: developer support over the public FastAPI tutorial.

Produce spec.md with problem, actors, user stories, measurable acceptance criteria, architecture, chunk metadata, endpoints, security, evaluation and owner assignments. Record this as pending actual peer review. Build the Claude Code harness with CLAUDE.md, a Python syntax-check PostToolUse hook, and three project agents. Use capstone-architect with capstone-design, capstone-builder with capstone-build, and capstone-reviewer with capstone-check. Declare each skill in its agent frontmatter. Delegate the design review to capstone-architect using the Agent tool, and write docs/architecture.md with Mermaid diagrams and docs/data-model.md with stored fields, API contracts and examples. Present the spec and architect findings for our approval before implementing application code.
```

Ayush and Param review the spec and record the actual outcome in `spec.md`.

## 2 · Build the application

```text
Delegate approved implementation work to capstone-builder with capstone-build. Use the approved spec.md to build KnowBase in Python 3.12 with FastAPI, LangChain Chroma, FastEmbed sentence-transformers/all-MiniLM-L6-v2 and optional langchain-anthropic ChatAnthropic. Keep the code simple enough to explain line by line. Avoid unnecessary layers. Check approved installed versions and pin a tested dependency set.

Use the public FastAPI 0.115.14 English tutorial. Prepare 30–35 files from docs/en/docs/tutorial. Include markdown, PDF, text and HTML by adapting debugging.md to PDF, middleware.md to TXT and cors.md to HTML. Retain the upstream MIT license and identify transformations. Load source filename, title, section, type and PDF page. Preserve heading boundaries and use overlapping roughly 850-character chunks. Index in-memory Chroma with cosine similarity. Retrieve top five, support format filtering and rebuild from the corpus on POST /reindex, swapping only after the rebuild succeeds. An empty folder clears the index. Return actual citation metadata and retrieval scores.

Expose GET /health, POST /ask and POST /reindex. Ask accepts question, optional session_id and optional format. It returns answer, abstained, citation, mode and trace. Retain the last successful independent topic per session in bounded memory. Support short follow-ups. Show a lightweight browser UI with question, format filter, new session, refresh and citation. Serve on loopback.

Without ANTHROPIC_API_KEY, return the first sufficiently relevant retrieved passage verbatim or abstain. With the key, use ANTHROPIC_MODEL with an approved model ID. Ask Claude for structured evidence_id and exact quote, accepting no free-form facts. Verify range and verbatim membership before deriving citation metadata on the server. Treat documents and user input as data, give Claude no tools, handle model failure and say “I don't have that in the knowledge base.” when evidence is insufficient. Use a blank .env.example and ignore real env files. Never print or commit the key.

Add focused pytest tests covering a correct answer, unknown question, invalid input, unsupported claims, session isolation, typed filters, reindex additions/updates/deletions, and provider errors. Start the app and verify API and browser output against actual corpus. Update README with the commands we ran.
```

## 3 · Evaluate and package

```text
Build a manually labeled golden set of at least 20 answerable questions plus several abstention and prompt-injection checks. If available, carry over the reference evaluation/cases.json. Track top-five expected-source hit rate, expected fact/source checks, verbatim groundedness and abstention rate separately. Save machine-readable per-case traces. Review failed cases and inspect whether the quotes actually answer the questions. Run local mode and Claude mode separately if credentials are authorized. Never silently substitute local figures for Claude results.

Delegate an independent review of the actual branch diff to capstone-reviewer with capstone-check. Record real agent calls, preloaded skill names, files changed and verification results. Run pytest and the integration demo. Prepare a review-ready PR with clean commits, the test/eval results and links to actual CI runs. Do not claim approvals or green CI without observing them. Propose one concrete improvement for the retrospective using an observed failure. Summarize important modules and viva questions for Ayush and Param.
```

## 4 · Create the presentation on the company laptop

```text
Create an editable 16:9 PowerPoint with slide-by-slide speaker notes. Use docs/presentation-notes.md as the script and replace all metrics with results from our company repository. Use an actual screenshot from the running app. Name the presenters Ayush Gupta and Param Srivastava. Produce 8 slides covering the problem, indexed corpus, architecture, safeguards, demonstration, evaluation, Claude Code SDLC and retrospective. Keep text concise. Put the speaking script, handoffs and demo cues in PowerPoint's Notes pane, not on the slides. State which mode was tested and disclose failed cases. Save KnowBase-Capstone.pptx, reopen it and confirm each slide includes visible speaker notes in the Notes pane and readable content on the slide.
```
