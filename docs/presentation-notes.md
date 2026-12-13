# KnowBase capstone presentation brief

Build the editable deck on the company laptop. Replace metrics with the latest run from the company repository and insert a screenshot from the live app. Target about seven minutes. Use one diagram with two rows for indexing and answering, and a compact table for results.

| Slide | On slide | Speaker and time |
| --- | --- | --- |
| 1 · KnowBase | Enterprise Knowledge Assistant, Ayush Gupta and Param Srivastava | Ayush · 25 seconds |
| 2 · Problem | Scattered documentation, repeated support questions, answers with evidence | Ayush · 45 seconds |
| 3 · Architecture | Documents → sections and chunks → MiniLM → Chroma. Question → top five → quote selection → verified citation | Ayush · 65 seconds |
| 4 · Guardrails | Weak evidence → abstain, quote and ID checked, no model tools | Ayush · 40 seconds |
| 5 · Live demo | Answer and citation, follow-up, abstention, refresh | Param · 100 seconds |
| 6 · Evaluation | Hit@5, answer checks, quote faithfulness, abstention, run mode | Param · 55 seconds |
| 7 · Claude Code SDLC | Spec, peer review, harness, tests and review evidence | Param · 45 seconds |
| 8 · Retrospective | One observed limitation and one actionable improvement | Param · 30 seconds |

## Speaker notes

### 1 · Ayush
We built KnowBase, a retrieval-augmented knowledge assistant for a support team. I will explain how the evidence reaches the user. Param will run the demo and show how we measured its behavior.

### 2 · Ayush
A team can lose time searching several files to answer the same question. We use the FastAPI tutorial as a public substitute for internal docs. A developer can ask a question, follow up in the same session and check which document supports the answer.

### 3 · Ayush
At startup our loader reads Markdown, text, HTML and PDF. It keeps headings and PDF pages and splits larger sections into overlapping chunks. MiniLM embeds the chunks locally. Chroma ranks them by cosine similarity. We retrieve five candidates and carry the last independent topic for short follow-ups. A refresh builds a fresh collection and swaps it in after loading succeeds.

### 4 · Ayush
With Claude configured, the model chooses an evidence number and an exact quote. The code checks both before attaching source metadata. Local mode selects evidence without a key. If there is insufficient evidence, we abstain. Quote verification confirms the text exists. It cannot confirm that the selected passage fully answers the question. Param will demonstrate both the normal behavior and an unanswered question.

### 5 · Param
Open the app and select HTML. Ask which HTTP method marks a CORS preflight request. Read the filename and heading. In the same session ask “And which headers does it use?” Start a new session and ask who won the 2011 Cricket World Cup. Show abstention. If time permits, refresh after adding a small document and show the index counts. Rehearse these exact prompts with the presentation mode beforehand.

### 6 · Param
Use the actual metrics from the latest results.json. A retrieval hit means the expected source appeared in the top five. The answer check also checks an expected fact. Groundedness here measures exact quotation from the citation, so it has a different denominator. Walk through one failure and say whether the evaluation used local evidence selection or Claude.

### 7 · Param
Show our user stories, architecture and evidence of actual peer review. Explain what CLAUDE.md told Claude, what the review agent inspected, what the skill asks it to check and when the hook runs. Show the pytest command, PR and CI evidence. Only describe steps that we actually ran.

### 8 · Param
Point to one weak or irrelevant answer found in our run. Explain how a small reranking or sufficiency check could improve that case and how we would compare it against the saved baseline. Invite questions about the code path from request to citation.
