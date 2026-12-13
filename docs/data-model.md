# KnowBase data model

KnowBase indexes source files as chunks with citation metadata. It keeps the current search index and recent conversation topics in memory. The source files remain the authoritative copy.

## From source file to indexed chunk

| Record or field | Type | Meaning |
| --- | --- | --- |
| Source file | File in `corpus/` or `KNOWBASE_CORPUS` | A PDF, Markdown, HTML, or TXT file at the top level of the configured directory. Files that produce text chunks count as indexed documents. |
| `page_content` | String | LangChain `Document` text. The splitter uses an 850-character size and 130-character target overlap within each section or PDF page. Extra whitespace is collapsed before storage. |
| `source` | String | The file's basename, including extension. |
| `title` | String | A display title derived from the filename stem. |
| `section` | String | The current Markdown-style heading or the derived title if no heading is available. HTML headings are converted during ingestion. PDF pages use the title when the extracted text has no Markdown-style heading. |
| `page` | Integer | One-based page number for PDFs. A value of `0` means the source format has no page number. |
| `format` | String enum | `md`, `html`, `txt`, or `pdf`. It supports a metadata filter on searches. |
| Chunk ID | String | Internal UUID assigned by the LangChain Chroma integration. The application does not expose it, and a rebuild generates fresh IDs. |
| Embedding | 384 floats | Local MiniLM representation of the chunk text. Queries use the same model, and Chroma ranks results using cosine distance. |

Several chunks can have the same source, section, and page. Citation metadata therefore identifies a human-readable location within the corpus. The verified quote identifies the exact text returned to the user.

## Request and response

| Field | Type | Rule |
| --- | --- | --- |
| `question` | String | Required for `POST /ask`. The API accepts 3 to 1,000 input characters and requires at least three characters after trimming. |
| `session_id` | String or null | Optional. At most 80 characters, using word characters or hyphens. The browser generates a new UUID when starting a session. |
| `format` | String enum or null | Optional. One of the four indexed file formats. A null or omitted value searches all formats. |
| `answer` | String | A verified quote or the standard abstention message. |
| `abstained` | Boolean | True when the server returns no verified quote. |
| `citation` | Chunk metadata object or null | Copied from the selected chunk. Null on abstention. |
| `mode` | String enum | `local`, `claude`, or `claude-unavailable`. The unavailable mode indicates that an attempted Claude request failed. |
| `trace` | Array | Up to five ranked matches with citation metadata and cosine similarity, which the service computes as one minus cosine distance and rounds to four decimal places. The trace is built before candidate filtering. |

Claude receives a temporary evidence list after similarity and instruction filtering. Its structured response contains an integer `evidence_id` and a string `quote`. The ID is a one-based position in that request's evidence list. A zero ID represents abstention. Before returning an answer, the server checks that the ID is in bounds and that the whitespace-normalized quote is a verbatim substring of the selected chunk. The quote must contain 15 to 850 characters and pass the instruction filter. These checks establish where a quote came from. They do not measure whether it answers the question.

**Example request**

```json
{
  "question": "What HTTP methods are used for CORS preflight requests?",
  "session_id": "capstone-demo",
  "format": "html"
}
```

**Example citation from the saved local evaluation**

```json
{
  "source": "cors.html",
  "title": "Cors",
  "section": "CORS preflight requests",
  "page": 0,
  "format": "html"
}
```

## Storage and lifecycle

| Store | Contents | Lifetime |
| --- | --- | --- |
| Corpus directory | Readable source files | Kept on disk. Startup and manual refresh read the directory. |
| Chroma collection | Internal IDs, chunk text, vectors, and metadata | In memory. A successful refresh swaps in a fresh collection and deletes the old one. A load or build failure leaves the current index in place. An empty corpus clears the active index. |
| Session map | `session_id → last successfully answered independent question` | In memory, up to 128 entries. An accepted answer updates recency. A successful follow-up retains the prior independent question as context. Unanswered requests do not update the map. Refresh preserves the map. Restart discards it. |
| Evaluation files | Golden cases in `evaluation/cases.json` and generated results in `evaluation/results.json` | On disk. Results include per-case responses and traces plus aggregate counts. Live requests do not write these files. |

`POST /reindex` returns integer `documents` and `chunks` counts. It does not expose the collection name or its internal IDs.

Implementation references are [ingestion](../knowbase/ingest.py), [API](../knowbase/api.py), [retrieval and session state](../knowbase/rag.py), and [evaluation](../evaluation/run.py).
