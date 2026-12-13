"""Load supported files and preserve citation metadata."""
from pathlib import Path
import re

from bs4 import BeautifulSoup
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

FORMATS = {"pdf", "md", "html", "txt"}
SPLITTER = RecursiveCharacterTextSplitter(chunk_size=850, chunk_overlap=130)


def pages(path: Path):
    if path.suffix.lower() == ".pdf":
        for number, page in enumerate(PdfReader(path).pages, 1):
            yield number, page.extract_text() or ""
        return

    raw = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() == ".html":
        html = BeautifulSoup(raw, "html.parser")
        for tag in html(["script", "style"]):
            tag.decompose()
        for tag in html.find_all(re.compile(r"^h[1-6]$")):
            tag.replace_with(f"\n{'#' * int(tag.name[1])} {tag.get_text(' ', strip=True)}\n")
        raw = html.get_text("\n")
    yield 0, raw


def sections(text: str, default: str):
    heading = default
    lines = []
    fenced = False
    for line in text.splitlines():
        if line.strip().startswith(("```", "~~~")):
            fenced = not fenced
        match = None if fenced else re.match(r"^#{1,6}\s+(.+)", line)
        if match:
            yield heading, "\n".join(lines)
            heading, lines = match[1].strip(), []
        else:
            lines.append(line)
    yield heading, "\n".join(lines)


def load_corpus(folder: Path) -> tuple[int, list[Document]]:
    documents = []
    count = 0
    for path in sorted(folder.iterdir()):
        fmt = path.suffix.lower().lstrip(".")
        if not path.is_file() or path.is_symlink() or fmt not in FORMATS:
            continue
        title = path.stem.replace("-", " ").title()
        previous_count = len(documents)
        for page, text in pages(path):
            for section, body in sections(text, title):
                for chunk in SPLITTER.split_text(body):
                    documents.append(Document(page_content=" ".join(chunk.split()), metadata={
                        "source": path.name, "title": title, "section": section,
                        "page": page, "format": fmt,
                    }))
        count += len(documents) > previous_count
    return count, documents
