"""Retriever: wyszukuje top-k relevantnych chunków dla zadanego pytania.

Model embeddings jest ładowany lazy (przy pierwszym wywołaniu),
żeby `chat.py` startował szybko.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer

try:
    from .config import (
        CHROMA_DB_DIR,
        COLLECTION_NAME,
        EMBEDDING_MODEL,
        TOP_K,
    )
except ImportError:
    sys.path.insert(0, str(Path(__file__).parent))
    from config import (  # type: ignore[no-redef]
        CHROMA_DB_DIR,
        COLLECTION_NAME,
        EMBEDDING_MODEL,
        TOP_K,
    )


# ---------------------------------------------------------------------------
# Rezultat wyszukiwania
# ---------------------------------------------------------------------------


@dataclass
class RetrievedChunk:
    """Jeden pobrany fragment + jego metadane + score."""

    text: str
    metadata: dict[str, Any]
    distance: float  # mniejsze = lepsze (cosine distance)

    @property
    def score(self) -> float:
        """Przybliżony cosine similarity (1 - distance), do wyświetlania."""
        return max(0.0, 1.0 - self.distance)

    @property
    def source_label(self) -> str:
        """Czytelna etykieta źródła: 'UMOWA 01_1 (gw_podwykonawca) § 5'."""
        m = self.metadata
        parts = [m.get("umowa_id", "?")]
        if m.get("typ_umowy"):
            parts.append(f"({m['typ_umowy']})")
        if m.get("paragraf"):
            parts.append(m["paragraf"])
        return " ".join(parts)


# ---------------------------------------------------------------------------
# Lazy singletony
# ---------------------------------------------------------------------------

_model: SentenceTransformer | None = None
_collection: chromadb.Collection | None = None


def _get_model() -> SentenceTransformer:
    global _model
    if _model is None:
        _model = SentenceTransformer(EMBEDDING_MODEL)
    return _model


def _get_collection() -> chromadb.Collection:
    global _collection
    if _collection is None:
        client = chromadb.PersistentClient(
            path=str(CHROMA_DB_DIR),
            settings=Settings(anonymized_telemetry=False),
        )
        _collection = client.get_or_create_collection(
            name=COLLECTION_NAME,
            metadata={"hnsw:space": "cosine"},
        )
    return _collection


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def retrieve(query: str, top_k: int = TOP_K) -> list[RetrievedChunk]:
    """Zwróć top-k fragmentów najbardziej podobnych do pytania.

    Args:
        query: pytanie użytkownika.
        top_k: ile chunków zwrócić (domyślnie TOP_K z config).
    """
    if not query.strip():
        return []

    model = _get_model()
    collection = _get_collection()

    query_emb = model.encode(
        [query],
        normalize_embeddings=True,
        show_progress_bar=False,
    ).tolist()

    result = collection.query(
        query_embeddings=query_emb,
        n_results=top_k,
    )

    docs = result.get("documents", [[]])[0]
    metas = result.get("metadatas", [[]])[0]
    dists = result.get("distances", [[]])[0]

    return [
        RetrievedChunk(text=d, metadata=m or {}, distance=float(dist))
        for d, m, dist in zip(docs, metas, dists)
    ]


def collection_stats() -> dict[str, int]:
    """Statystyki kolekcji: liczba chunków i liczba unikalnych umów."""
    coll = _get_collection()
    try:
        count = coll.count()
    except Exception:
        count = 0

    unique_umowy: set[str] = set()
    if count > 0:
        data = coll.get(include=["metadatas"])
        for m in data.get("metadatas") or []:
            if m and m.get("umowa_id"):
                unique_umowy.add(m["umowa_id"])

    return {"chunks": count, "umowy": len(unique_umowy)}
