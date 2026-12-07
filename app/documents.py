"""Extracción de texto de PDFs (LinkedIn, CVs) y archivos de texto plano."""

from __future__ import annotations

import re
from pathlib import Path

from pypdf import PdfReader


def extract_text_from_file(file_path: Path) -> str:
    suffix = file_path.suffix.lower()
    if suffix == ".pdf":
        reader = PdfReader(str(file_path))
        chunks: list[str] = []
        for page in reader.pages:
            txt = page.extract_text() or ""
            if txt.strip():
                chunks.append(txt.strip())
        raw = "\n\n".join(chunks)
    else:
        raw = file_path.read_text(encoding="utf-8", errors="ignore")

    # Normaliza espacios excesivos manteniendo saltos de párrafo
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in raw.splitlines()]
    return "\n".join(lines).strip()
