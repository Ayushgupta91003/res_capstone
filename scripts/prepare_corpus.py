"""Download a pinned public tutorial and convert three files for the mixed-format demo."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen
import re
from xml.sax.saxutils import escape

from markdown import markdown
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

ROOT = Path(__file__).resolve().parents[1]
TAG = "0.115.14"
BASE = f"https://raw.githubusercontent.com/fastapi/fastapi/{TAG}"
PAGES = """
first-steps path-params query-params body query-params-str-validations
path-params-numeric-validations query-param-models body-multiple-params
body-fields body-nested-models schema-extra-example extra-data-types
cookie-params header-params cookie-param-models header-param-models
response-model extra-models response-status-code request-forms request-files
request-forms-and-files handling-errors path-operation-configuration
encoder body-updates middleware cors bigger-applications background-tasks
metadata testing debugging
""".split()


def download(name: str) -> tuple[str, str]:
    with urlopen(f"{BASE}/docs/en/docs/tutorial/{name}.md", timeout=30) as response:
        return name, response.read().decode("utf-8")


def main() -> None:
    with ThreadPoolExecutor(max_workers=8) as pool:
        pages = dict(pool.map(download, PAGES))
    with urlopen(f"{BASE}/LICENSE", timeout=30) as response:
        (ROOT / "corpus-LICENSE.txt").write_bytes(response.read())
    target = ROOT / "corpus"
    target.mkdir(exist_ok=True)
    for name, raw in pages.items():
        clean = re.sub(r"(?m)^.*\{!.*!\}.*$|^.*\{\*.*\*\}.*$", "", raw)
        if name == "debugging":
            styles = getSampleStyleSheet()
            paragraphs = []
            for line in clean.splitlines():
                if line.strip():
                    style = styles["Heading2"] if line.startswith("#") else styles["BodyText"]
                    paragraphs.append(Paragraph(escape(line.lstrip("# ").replace("`", "")), style))
            SimpleDocTemplate(str(target / f"{name}.pdf")).build(paragraphs)
        elif name == "cors":
            (target / f"{name}.html").write_text(markdown(clean), encoding="utf-8")
        elif name == "middleware":
            (target / f"{name}.txt").write_text(clean, encoding="utf-8")
        else:
            (target / f"{name}.md").write_text(clean, encoding="utf-8")
    print(f"Prepared {len(pages)} files in {target}")


if __name__ == "__main__":
    main()
