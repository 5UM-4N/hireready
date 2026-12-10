"""Read resumes and job descriptions from .txt, .md, .docx and .pdf.

DOCX is parsed with the standard library (it is a zip of XML files), so no
dependency is needed. PDF needs the optional ``pypdf`` extra.

Besides the plain text, :func:`read_document` returns layout facts that matter
for applicant tracking systems (tables, text boxes, images, multi-column
sections, contact details hidden in headers), which :mod:`hireready.ats` uses.
"""

from __future__ import annotations

import re
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional, Union

_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


@dataclass
class Document:
    text: str
    path: Optional[str] = None
    kind: str = "text"  # text | docx | pdf
    # ATS-relevant layout facts (only known for docx/pdf)
    tables: int = 0
    text_boxes: int = 0
    images: int = 0
    columns: int = 1
    header_footer_text: str = ""
    pages: Optional[int] = None
    warnings: List[str] = field(default_factory=list)


def read_document(source: Union[str, Path]) -> Document:
    """Read a file path. Use :func:`from_text` for in-memory strings."""
    p = Path(source)
    ext = p.suffix.lower()
    if ext == ".docx":
        return _read_docx(p)
    if ext == ".pdf":
        return _read_pdf(p)
    if ext in (".doc", ".pages", ".odt", ".rtf"):
        raise ValueError(f"{ext} files aren't supported. Save the file as .docx, .pdf or .txt first.")
    return Document(text=p.read_text(encoding="utf-8-sig", errors="replace"), path=str(p), kind="text")


def from_text(text: str) -> Document:
    return Document(text=text)


_PARA = re.compile(r"<w:p\b[^>]*?(?:/>|>.*?</w:p>)", re.S)
_LIST_ITEM = re.compile(r"<w:numPr>|<w:pStyle w:val=\"List[^\"]*\"")


def _unescape(s: str) -> str:
    for a, b in (("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&apos;", "'"), ("&amp;", "&")):
        s = s.replace(a, b)
    return s


def _docx_paragraph_text(xml: bytes) -> str:
    """Plain text of a WordprocessingML part, one line per paragraph.

    Word list items (numbering or a "List…" style) have no bullet character in
    their text, so they are prefixed with "- " to stay recognisable as bullets.
    """
    s = xml.decode("utf-8", errors="replace")
    lines = []
    for para in _PARA.findall(s):
        body = re.sub(r"<w:tab/>", "\t", para)
        body = re.sub(r"<w:br[^>]*/>", "\n", body)
        text = _unescape(re.sub(r"<[^>]+>", "", body)).rstrip()
        if text and _LIST_ITEM.search(para):
            text = "- " + text.lstrip()
        lines.append(text)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


def _read_docx(p: Path) -> Document:
    try:
        z = zipfile.ZipFile(p)
    except zipfile.BadZipFile as exc:
        raise ValueError(f"{p} is not a valid .docx file") from exc
    with z:
        names = z.namelist()
        body = z.read("word/document.xml")
        hf = [n for n in names if re.match(r"word/(header|footer)\d*\.xml$", n)]
        hf_text = "\n".join(_docx_paragraph_text(z.read(n)) for n in hf).strip()
        images = sum(1 for n in names if n.startswith("word/media/"))
    raw = body.decode("utf-8", errors="replace")
    cols = [int(m) for m in re.findall(r'<w:cols\b[^>]*w:num="(\d+)"', raw)] or [1]
    doc = Document(
        text=_docx_paragraph_text(body),
        path=str(p),
        kind="docx",
        tables=raw.count("<w:tbl>") + raw.count("<w:tbl "),
        text_boxes=raw.count("<w:txbxContent"),
        images=images,
        columns=max(cols),
        header_footer_text=hf_text,
    )
    return doc


def _read_pdf(p: Path) -> Document:
    try:
        from pypdf import PdfReader  # type: ignore
    except ImportError as exc:  # pragma: no cover - optional extra
        raise ImportError("PDF support needs pypdf: pip install 'hireready[pdf]'") from exc
    reader = PdfReader(str(p))
    pages = [page.extract_text() or "" for page in reader.pages]
    text = "\n".join(pages).strip()
    doc = Document(text=text, path=str(p), kind="pdf", pages=len(pages))
    if len(text) < 200:
        doc.warnings.append("Very little text could be extracted. If this PDF is a scanned image, ATS systems "
                            "can't read it; export it from Word or Google Docs instead.")
    return doc
