# KnowBase · Enterprise Knowledge Assistant

Ayush Gupta and Param Srivastava · Agentic AI capstone, Project 1

KnowBase answers developer support questions using the FastAPI tutorial as its demo knowledge base. It quotes indexed text, returns the source section or PDF page, and abstains when suitable evidence is absent.

## Start on Windows

In PowerShell from this directory, with Python 3.12:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn knowbase.api:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000 for the app or http://127.0.0.1:8000/docs for the API. The first startup downloads the MiniLM embedding model via FastEmbed and caches it. Building the 399-chunk demo index can take a few minutes on CPU. Wait for Uvicorn to report that startup is complete. The repository includes the prepared corpus. To regenerate it, run `.\.venv\Scripts\python.exe scripts/prepare_corpus.py`. Sources are the [FastAPI 0.115.14 tutorial](https://github.com/fastapi/fastapi/tree/0.115.14/docs/en/docs/tutorial) under the MIT license in `corpus-LICENSE.txt`. Three pages are format adaptations. Embedded snippets stored in separate upstream files are omitted.

## Enable Claude

The application key and Claude Code's development login are separate. Supply the app key in the current shell and optionally set `ANTHROPIC_MODEL` to the actual model ID approved for your account. Copy the blank `.env.example` to an ignored `.env` if desired, then launch Uvicorn with `--env-file .env`. Never paste a real key into a Claude Code prompt. Absent a key, the app starts in local evidence-selection mode. A Claude timeout or provider error displays an abstention and `claude-unavailable`.

## Demo and maintenance

1. Ask “Which HTTP method marks a CORS preflight request?” with HTML selected. Read the citation.
2. Ask “And which headers does it use?” in the same session.
3. Start a new session and ask “Who won the 2011 Cricket World Cup?” to show abstention.
4. Select PDF and ask “How can I debug with the Python run option in VS Code?”
5. Add a Markdown file to `corpus/` with a distinctive heading and paragraph, then use Refresh index. After editing or removing it, refresh again. Use `KNOWBASE_CORPUS` to point to a different folder.
6. Open the golden set and saved traces. Results in the repo are from the personal PC and should be regenerated for submission.

This is a single-process loopback demo. Reindexing rebuilds the in-memory index and sessions expire on restart or after eviction. A team rollout would require authentication and authorized document handling.

## Test and evaluate

```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m evaluation.run --output evaluation/results.json
```

The tests use deterministic embeddings with real Chroma for fast, network-free checks. The evaluator uses real MiniLM embeddings and the configured answer mode. Hit-rate checks the expected file among the top five results. Answer checks require the expected source and an expected answer pattern. Verbatim faithfulness checks that emitted quotes really exist in the cited chunk. Review borderline and wrong answers manually before reporting accuracy. The Claude run requires authorized credentials.

## Repository map

| Path | Purpose |
| --- | --- |
| `spec.md` | User stories, architecture, contracts, review status |
| `knowbase/ingest.py` | Four file formats and citation metadata |
| `knowbase/rag.py` | Index, retrieval, session context and evidence verification |
| `knowbase/api.py` | Web API and startup |
| `evaluation/` | Labeled cases, metrics and per-question traces |
| `.claude/` | Claude Code skill, review agent and hook |
| `.github/workflows/ci.yml` | Automated pytest for the company repository |

Retrospective candidate from the reference build: test a second-stage relevance check on ambiguous and out-of-corpus questions before increasing answer coverage.

## Claude Code development

Open the [Claude Code workflow](docs/claude-code-workflow.md) for the three project roles, their shared skills and the commands for the company checkout. See [Architecture](docs/architecture.md) for the flow diagrams and [Data model](docs/data-model.md) for chunk metadata, state and API contracts.
