# KnowBase architecture

KnowBase is a single-process retrieval-augmented generation (RAG) demo. It answers from a local corpus and returns a quoted passage with its citation. The project’s [technical specification](../spec.md) defines the intended user stories and acceptance criteria.

```mermaid
flowchart LR
    Browser["Browser UI"]
    API["FastAPI"]
    Corpus["Local corpus<br/>Markdown, text, HTML, PDF"]
    Loader["Parse pages and sections<br/>Split into overlapping chunks"]
    Embed["FastEmbed MiniLM<br/>Local embeddings"]
    Index[("Chroma<br/>In-memory cosine index")]
    Memory[("Session context<br/>Last successful standalone topic")]
    Search["Retrieve up to five chunks<br/>Optional format filter"]
    Gate["Similarity threshold and<br/>instruction-pattern check"]
    Local["Local selection<br/>Keyword overlap"]
    Claude["Claude selection when configured<br/>Evidence ID and verbatim quote"]
    Verify["Verify quote against chunk<br/>Read citation from metadata"]
    Result["Answer, citation, retrieval trace<br/>or abstention"]

    Browser <-->|"HTTP and JSON"| API
    API -->|"Startup or POST /reindex"| Loader
    Corpus --> Loader --> Embed
    Embed -->|"Document vectors"| Index
    API -->|"POST /ask"| Search
    Memory <-->|"Read context and update on verified answer"| Search
    Search <-->|"Query text and vector"| Embed
    Index <-->|"Vector search and ranked chunks"| Search
    Search --> Gate
    Gate -->|"No usable evidence"| Result
    Gate -->|"Local mode"| Local
    Gate -->|"Claude mode"| Claude
    Local --> Verify
    Claude --> Verify
    Claude -->|"Provider error"| Result
    Verify --> Result --> API
```

## Components and responsibilities

| Component | Code | Responsibility |
| --- | --- | --- |
| Browser | [index.html](../knowbase/index.html) | Submits questions with a session ID and optional format. Shows the answer and citation. The refresh button calls the API. |
| API | [api.py](../knowbase/api.py) | Serves the UI, validates ask inputs, initializes the knowledge base on startup and exposes health and reindex routes. |
| Ingestion | [ingest.py](../knowbase/ingest.py) | Scans the configured directory for supported files. Extracts text by PDF page where applicable, splits sections on headings and creates chunks with citation metadata. |
| Retrieval and answer selection | [rag.py](../knowbase/rag.py) | Embeds and indexes chunks, retrieves evidence, manages session context and validates the selected quote. |
| Evaluation | [run.py](../evaluation/run.py) | Exercises the knowledge base against labeled cases and records retrieval, answer and faithfulness checks separately. |

## Asking a question

1. The browser sends `POST /ask` with `question`, an optional `session_id` and an optional `format`. The API trims the question and rejects invalid input.
2. The knowledge base checks the input for known instruction patterns. For a recognized follow-up, it prepends the last successful standalone question from the same session to help retrieval. Session IDs are separate browser contexts.
3. MiniLM embeds the search query locally. Chroma returns up to five chunks, filtered by format when supplied. The response trace contains those retrieval hits with cosine similarity, computed as one minus cosine distance.
4. Chunks below the default similarity threshold of 0.34 and chunks matching known instruction patterns are excluded from answer selection. The local selector looks for keyword overlap. With Claude configured, the provider receives the query and the eligible chunks and returns a structured evidence ID and quote.
5. The server checks the evidence ID and confirms that the normalized quote occurs in the identified chunk. Citation fields come from the chunk metadata. If usable evidence is absent, validation fails or the provider errors, the response abstains. Successful answers update the session topic. A Claude provider error uses `claude-unavailable` mode.

## Index refresh

```mermaid
sequenceDiagram
    actor Maintainer
    participant API as FastAPI
    participant KB as KnowledgeBase
    participant Disk as Local corpus
    participant Chroma

    Maintainer->>API: POST /reindex
    API->>KB: reindex()
    KB->>Disk: Load and split current files
    alt Load or build fails before swap
        KB-->>API: Error, prior index stays active
        API-->>Maintainer: HTTP 422
    else Build succeeds
        opt Corpus has chunks
            KB->>Chroma: Create fresh collection and embed chunks
        end
        KB->>KB: Swap active reference under lock
        opt Previous collection exists
            KB->>Chroma: Delete previous collection
        end
        KB-->>API: Document and chunk counts
        API-->>Maintainer: HTTP 200
    end
```

Refreshes run one at a time. Each refresh reads the current files and builds a replacement before the swap, so edited and removed chunks do not remain in the search snapshot after a successful refresh. An empty readable corpus clears the active index. Retrieval holds the same lock used for the swap, and the Claude call runs after releasing it.

## Deployment and scope

- The app is intended for local loopback use. It trusts the local operator and has no user authentication or role checks for refresh. Session IDs provide conversational grouping rather than access control.
- Chroma and session topics live in process memory. Restarting rebuilds the index and clears the session topics. Run one worker for the demo so every request reaches the same index and session state.
- Local mode embeds and selects evidence on the same machine. Claude mode sends the query and candidate text to the provider, so use approved corpus material and inputs. The app reads the API key through environment configuration.
- The quote check limits invented citations and text. It cannot establish that a real passage answers the question. The pattern check catches a few known instruction forms. The evaluation reports source retrieval, answer correctness, evidence faithfulness and abstention separately.
- The loader extracts PDF text through pypdf. Scanned image-only PDFs require OCR before indexing.

**Viva summary.** The corpus is the source of truth, Chroma ranks the chunks and the answer selector chooses evidence. FastAPI returns a citation only after checking that the quote came from the retrieved chunk.
