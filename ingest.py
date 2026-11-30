"""Indexe tous les documents du dossier data/ (PDF, CSV, JSON, MD, TXT).

FAQ CSV  : colonnes question,answer (et optionnellement url)
FAQ JSON : liste d'objets {"question": ..., "answer": ..., "url": ...}
"""
import csv
import json
import re
from pathlib import Path

import pymupdf

from rag import add_chunks, embed_passages, get_collection

DATA_DIR = Path("data")


SENT_SPLIT = re.compile(r"(?<=[.!?…»])\s+(?=[A-ZÀ-ÖØ-Þ«\"“(\d])")


def split_long(p, size):
    """Découpe un long paragraphe en phrases ; coupe à un espace si une phrase dépasse `size`."""
    pieces = []
    for s in SENT_SPLIT.split(p):
        while len(s) > size:
            cut = s.rfind(" ", 0, size)
            cut = cut if cut > size // 2 else size
            pieces.append(s[:cut].strip())
            s = s[cut:].strip()
        if s:
            pieces.append(s)
    return pieces


def chunk_text(text, size=700, overlap=100):
    """Regroupe paragraphes et phrases entières en chunks d'environ `size` caractères.
    La dernière phrase d'un chunk est reprise au début du suivant si elle est courte."""
    units = []
    for p in (x.strip() for x in text.split("\n\n")):
        if not p:
            continue
        if len(p) <= size:
            units.append(("\n\n", p))
        else:
            units.extend((" ", s) for s in split_long(p, size))
    chunks, cur, last = [], "", ""
    for sep, u in units:
        if cur and len(cur) + len(sep) + len(u) > size:
            chunks.append(cur)
            cur = last + sep + u if last and len(last) + len(sep) + len(u) <= size else u
        else:
            cur = cur + sep + u if cur else u
        last = u if len(u) <= overlap else ""
    if cur:
        chunks.append(cur)
    return chunks


def clean_pdf_text(text):
    """Recolle les mots coupés en fin de ligne et les retours à la ligne au milieu des phrases."""
    text = re.sub(r"-\n(?=[a-zà-ÿ])", "", text)
    return re.sub(r"(?<!\n)\n(?!\n)", " ", text)


def load_pdf(path):
    with pymupdf.open(path) as doc:
        for i, page in enumerate(doc, start=1):
            for j, chunk in enumerate(chunk_text(clean_pdf_text(page.get_text()))):
                yield f"{path.name}-p{i}-{j}", chunk, {"source": path.name, "page": i, "url": ""}


def faq_rows(rows, path):
    for i, row in enumerate(rows):
        q, a = row["question"].strip(), row["answer"].strip()
        yield f"{path.name}-faq{i}", f"Question : {q}\nRéponse : {a}", {
            "source": path.name, "page": 0, "url": row.get("url", "") or "",
        }


def load_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        yield from faq_rows(csv.DictReader(f), path)


def load_json(path):
    yield from faq_rows(json.loads(path.read_text(encoding="utf-8")), path)


def load_text(path):
    for j, chunk in enumerate(chunk_text(path.read_text(encoding="utf-8"))):
        yield f"{path.name}-{j}", chunk, {"source": path.name, "page": 0, "url": ""}


LOADERS = {".pdf": load_pdf, ".csv": load_csv, ".json": load_json,
           ".md": load_text, ".txt": load_text}


def load_file(path):
    """Lit un fichier et retourne (ids, docs, metas). Liste vide si format inconnu."""
    loader = LOADERS.get(Path(path).suffix.lower())
    rows = list(loader(Path(path))) if loader else []
    return [r[0] for r in rows], [r[1] for r in rows], [r[2] for r in rows]


def index_file(path):
    """Indexe (ou réindexe) un seul fichier. Retourne le nombre de chunks."""
    ids, docs, metas = load_file(path)
    if docs:
        add_chunks(ids, docs, metas)
    return len(docs)


def main():
    ids, docs, metas = [], [], []
    for path in sorted(DATA_DIR.rglob("*")):
        if path.suffix.lower() in LOADERS:
            print(f"Lecture de {path}")
            i, d, m = load_file(path)
            ids += i
            docs += d
            metas += m
    if not docs:
        print("Aucun document trouvé dans data/")
        return
    col = get_collection(reset=True)
    col.add(ids=ids, documents=docs, metadatas=metas, embeddings=embed_passages(docs))
    print(f"{len(docs)} chunks indexés.")


if __name__ == "__main__":
    main()
