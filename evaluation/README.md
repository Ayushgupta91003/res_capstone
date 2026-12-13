# Reference run

The Windows reference run used local MiniLM embeddings, Chroma and the credential-free passage selector. It indexed 33 files and 399 chunks. All 24 cases and their traces are in results.json.

| Check | Result |
| --- | ---: |
| Expected source in top five | 21 / 21 |
| Expected fact and source in the returned answer | 11 / 21 |
| Returned passages present verbatim in cited chunks | 21 / 21 |
| Expected abstentions | 3 / 3 |

These measures describe different things. The origin question retrieved a CORS passage, but it missed the requested definition. A useful next experiment is reranking chunks with title and section context and checking whether the answer explicitly covers the requested fact. The local result is a baseline. Run and review the Claude mode with authorized credentials before reporting it in the presentation. Human spec approval, PR review and CI for the company repository are pending.
