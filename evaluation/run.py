"""Run the golden set against the same entry point used by the API."""
from pathlib import Path
import argparse
import json
import re

from knowbase.ingest import load_corpus
from knowbase.rag import build_knowledge_base

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "evaluation" / "results.json")
    args = parser.parse_args()
    folder = ROOT / "corpus"
    kb = build_knowledge_base(folder)
    count, chunks = load_corpus(folder)
    cases = json.loads((ROOT / "evaluation" / "cases.json").read_text(encoding="utf-8"))
    rows = []
    for question, source, expected, *filters in cases:
        result = kb.ask(question, fmt=filters[0] if filters else None)
        citation = result["citation"]
        hit = any(doc["source"] == source for doc in result["trace"]) if source else None
        correct = (
            bool(citation and citation["source"] == source and re.search(expected, result["answer"], re.I))
            if source else result["abstained"]
        )
        grounded = any(
            citation == doc.metadata and result["answer"] in doc.page_content for doc in chunks
        ) if citation else None
        rows.append(dict(question=question, expected_source=source, expected_pattern=expected,
                         correct=correct, retrieval_hit=hit, grounded=grounded, **result))

    def ratio(values):
        return {"passed": sum(values), "total": len(values)}

    metrics = dict(
        retrieval_hit_at_5=ratio([row["retrieval_hit"] for row in rows if row["expected_source"]]),
        answer_checks=ratio([row["correct"] for row in rows if row["expected_source"]]),
        verbatim_faithfulness=ratio([row["grounded"] for row in rows if row["citation"]]),
        abstention=ratio([row["correct"] for row in rows if not row["expected_source"]]),
    )
    report = dict(documents=count, chunks=len(chunks), metrics=metrics, cases=rows)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
