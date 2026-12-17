"""Indexer: ładuje umowy .md z `2_umowy_wygenerowane/`, dzieli na paragrafy §§,
liczy embeddingi (bge-m3) i zapisuje do persistent ChromaDB.

Uruchomienie:
    python -m 3_rag_engine.indexer
    # lub z folderu silnika:
    python indexer.py
"""

from __future__ import annotations

import hashlib
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

import chromadb
from chromadb.config import Settings
from rich.console import Console
from rich.progress import (
    BarColumn,
    MofNCompleteColumn,
    Progress,
    SpinnerColumn,
    TextColumn,
    TimeElapsedColumn,
)
from sentence_transformers import SentenceTransformer

# ---------------------------------------------------------------------------
# Config — import jako moduł lub jako skrypt
# ---------------------------------------------------------------------------

try:  # uruchomiony jako `python -m 3_rag_engine.indexer`
    from .config import (
        CHROMA_DB_DIR,
        COLLECTION_NAME,
        EMBEDDING_MODEL,
        MAX_CHUNK_CHARS,
        UMOWY_DIR,
    )
except ImportError:  # odpalony bezpośrednio `python indexer.py`
    sys.path.insert(0, str(Path(__file__).parent))
    from config import (  # type: ignore[no-redef]
        CHROMA_DB_DIR,
        COLLECTION_NAME,
        EMBEDDING_MODEL,
        MAX_CHUNK_CHARS,
        UMOWY_DIR,
    )

console = Console()

# ---------------------------------------------------------------------------
# Regexy do parsowania markdownu umów
# ---------------------------------------------------------------------------

# Paragraf: linia zaczynająca się od "## § N." (np. "## § 5. ODBIORY")
PARAGRAPH_RE = re.compile(r"^##\s+§\s+(\d+)\.?\s*(.*)$", re.MULTILINE)

# Separator paragrafów używany w szablonach
SECTION_SEP = "\n---\n"

# Typowe wzorce metadanych na początku pliku (pierwsze ~30 linii)
NUMER_UMOWY_RE = re.compile(r"nr\s+([A-Z0-9/\-]+)", re.IGNORECASE)
DATA_ZAWARCIA_RE = re.compile(r"zawarta w dniu\s+\**([\d\-\.\s]+)", re.IGNORECASE)
STRONA_BOLD_RE = re.compile(r"\*\*([^*]{3,120})\*\*")


# ---------------------------------------------------------------------------
# Struktury danych
# ---------------------------------------------------------------------------


@dataclass
class ContractMeta:
    """Metadane wyciągnięte z nagłówka umowy."""

    umowa_id: str  # unikalny id (np. "01_1" — nazwa pliku bez .md)
    typ_umowy: str  # np. "gw_podwykonawca", "inwestor_gw"
    numer_umowy: str = ""
    data_zawarcia: str = ""
    strona_1: str = ""  # np. GW / Inwestor
    strona_2: str = ""  # np. Podwykonawca / GW
    source_file: str = ""


@dataclass
class Chunk:
    """Fragment tekstu umowy gotowy do zaindeksowania."""

    chunk_id: str
    text: str
    metadata: dict = field(default_factory=dict)


# ---------------------------------------------------------------------------
# Parsowanie pojedynczej umowy
# ---------------------------------------------------------------------------


def _detect_typ_umowy(source_file: Path) -> str:
    """Zgadnij typ umowy z nazwy pliku lub nazwy folderu źródłowego.

    Założenie: pliki wygenerowane mają prefix typu pierwotnego szablonu,
    np. `01_wariant1.md` → szablon `01_umowa_gw_podwykonawca.md` → typ "gw_podwykonawca".
    Fallback: cały stem pliku.
    """
    stem = source_file.stem
    # spróbuj wyciągnąć prefix NN_
    m = re.match(r"^(\d{2})_", stem)
    if m:
        prefix = m.group(1)
        # mapy heurystyczne — jeśli nie znajdziemy, zwracamy prefix
        mapa = {
            "01": "gw_podwykonawca",
            "02": "inwestor_gw",
            "03": "umowa_dodatkowa",
            "04": "nadzor_inwestorski",
            "05": "prace_projektowe",
            "06": "konsorcjum",
            "07": "dostawa_materialow",
        }
        return mapa.get(prefix, f"typ_{prefix}")
    return stem


def _parse_header(text: str, source_file: Path) -> ContractMeta:
    """Wyciągnij metadane z nagłówka umowy (pierwsze ~2000 znaków)."""
    head = text[:2500]

    numer = ""
    m = NUMER_UMOWY_RE.search(head)
    if m:
        numer = m.group(1).strip()

    data = ""
    m = DATA_ZAWARCIA_RE.search(head)
    if m:
        data = m.group(1).strip().rstrip("*").strip()

    # wyciągnij pierwsze dwa boldowane podmioty jako strony umowy
    strony = STRONA_BOLD_RE.findall(head)
    # odfiltruj typowe nagłówki
    skip = {"Generalnym Wykonawcą", "Zamawiającym", "Podwykonawcą", "Wykonawcą", "Stronami", "Stroną"}
    strony = [s for s in strony if s not in skip and len(s) < 120]

    return ContractMeta(
        umowa_id=source_file.stem,
        typ_umowy=_detect_typ_umowy(source_file),
        numer_umowy=numer,
        data_zawarcia=data,
        strona_1=strony[0] if len(strony) >= 1 else "",
        strona_2=strony[1] if len(strony) >= 2 else "",
        source_file=str(source_file.name),
    )


def _split_long_chunk(text: str, max_chars: int, overlap: int) -> list[str]:
    """Jeśli § jest bardzo długi, potnij z lekkim overlapem."""
    if len(text) <= max_chars:
        return [text]
    pieces: list[str] = []
    start = 0
    while start < len(text):
        end = min(start + max_chars, len(text))
        pieces.append(text[start:end])
        if end == len(text):
            break
        start = end - overlap
    return pieces


def _iter_paragraphs(text: str) -> Iterable[tuple[str, str, str]]:
    """Zwraca kolejno: (paragraf_etykieta, tytul_paragrafu, tresc).

    Paragraf = fragment od `## § N.` do kolejnego `## § M.` (albo do końca).
    """
    # znajdź wszystkie wystąpienia nagłówków paragrafów z offsetami
    headers = list(PARAGRAPH_RE.finditer(text))
    if not headers:
        # brak paragrafów — zwróć cały tekst jako jeden chunk
        yield ("(brak)", "", text.strip())
        return

    for i, h in enumerate(headers):
        num = h.group(1)
        title = h.group(2).strip()
        start = h.start()
        end = headers[i + 1].start() if i + 1 < len(headers) else len(text)
        body = text[start:end].strip()
        # obetnij separator "---" jeśli tam został
        body = body.rstrip("-").rstrip().rstrip("-").strip()
        yield (f"§ {num}", title, body)


def parse_contract_file(path: Path) -> tuple[ContractMeta, list[Chunk]]:
    """Wczytaj plik i podziel na chunki per paragraf."""
    text = path.read_text(encoding="utf-8")
    meta = _parse_header(text, path)

    chunks: list[Chunk] = []
    for paragraf, title, body in _iter_paragraphs(text):
        if not body.strip():
            continue
        pieces = _split_long_chunk(body, MAX_CHUNK_CHARS, overlap=100)
        for idx, piece in enumerate(pieces):
            base_id = f"{meta.umowa_id}__{paragraf.replace(' ', '')}"
            chunk_id = base_id if len(pieces) == 1 else f"{base_id}__p{idx}"
            # stabilny suffix dla duplikatów
            chunk_id = hashlib.md5(chunk_id.encode()).hexdigest()[:16] + "_" + base_id
            chunks.append(
                Chunk(
                    chunk_id=chunk_id,
                    text=piece,
                    metadata={
                        "umowa_id": meta.umowa_id,
                        "typ_umowy": meta.typ_umowy,
                        "paragraf": paragraf,
                        "tytul_paragrafu": title,
                        "numer_umowy": meta.numer_umowy,
                        "data_zawarcia": meta.data_zawarcia,
                        "strona_1": meta.strona_1,
                        "strona_2": meta.strona_2,
                        "source_file": meta.source_file,
                    },
                )
            )
    return meta, chunks


# ---------------------------------------------------------------------------
# Indeksowanie: ChromaDB + embeddings
# ---------------------------------------------------------------------------


def get_chroma_client() -> chromadb.ClientAPI:
    CHROMA_DB_DIR.mkdir(parents=True, exist_ok=True)
    return chromadb.PersistentClient(
        path=str(CHROMA_DB_DIR),
        settings=Settings(anonymized_telemetry=False),
    )


def build_index(reset: bool = True) -> dict:
    """Pełny pipeline: pliki → chunki → embeddingi → ChromaDB.

    Args:
        reset: jeśli True — czyści kolekcję przed indeksowaniem.
    Returns:
        słownik ze statystykami (plików, chunków, czasu).
    """
    if not UMOWY_DIR.exists():
        console.print(
            f"[red]Folder z umowami nie istnieje:[/red] {UMOWY_DIR}\n"
            f"[yellow]Najpierw wygeneruj umowy w kroku 2.[/yellow]"
        )
        return {"files": 0, "chunks": 0}

    md_files = sorted(UMOWY_DIR.rglob("*.md"))
    if not md_files:
        console.print(f"[yellow]Brak plików .md w {UMOWY_DIR}[/yellow]")
        return {"files": 0, "chunks": 0}

    console.print(f"[cyan]Znaleziono[/cyan] {len(md_files)} [cyan]plików umów.[/cyan]")

    console.print(f"[cyan]Ładuję model embeddings:[/cyan] {EMBEDDING_MODEL}")
    model = SentenceTransformer(EMBEDDING_MODEL)

    client = get_chroma_client()

    if reset:
        try:
            client.delete_collection(COLLECTION_NAME)
            console.print(f"[dim]Wyczyściłem starą kolekcję '{COLLECTION_NAME}'.[/dim]")
        except Exception:
            pass

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )

    total_chunks = 0
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        MofNCompleteColumn(),
        TimeElapsedColumn(),
        console=console,
    ) as progress:
        task = progress.add_task("Indeksowanie…", total=len(md_files))

        for path in md_files:
            try:
                meta, chunks = parse_contract_file(path)
            except Exception as exc:  # noqa: BLE001
                console.print(f"[red]Błąd w {path.name}:[/red] {exc}")
                progress.advance(task)
                continue

            if not chunks:
                progress.advance(task)
                continue

            ids = [c.chunk_id for c in chunks]
            docs = [c.text for c in chunks]
            metas = [c.metadata for c in chunks]

            # embeddingi batchem
            embeddings = model.encode(
                docs,
                normalize_embeddings=True,
                show_progress_bar=False,
            ).tolist()

            collection.upsert(
                ids=ids,
                documents=docs,
                metadatas=metas,
                embeddings=embeddings,
            )

            total_chunks += len(chunks)
            progress.update(
                task,
                description=f"Indeksuję: {path.name} (+{len(chunks)} §§)",
            )
            progress.advance(task)

    console.print(
        f"\n[green]OK.[/green] Zaindeksowano "
        f"[bold]{len(md_files)}[/bold] umów → "
        f"[bold]{total_chunks}[/bold] chunków w kolekcji "
        f"[bold]{COLLECTION_NAME}[/bold]."
    )
    console.print(f"[dim]ChromaDB:[/dim] {CHROMA_DB_DIR}")

    return {"files": len(md_files), "chunks": total_chunks}


if __name__ == "__main__":
    build_index(reset=True)
