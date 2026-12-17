"""Konfiguracja silnika RAG dla umów budowlanych.

Wszystkie klucze API ZAWSZE w zmiennych środowiskowych (.env) — NIGDY w kodzie.
Plik .env NIE jest commitowany do Gita (jest w .gitignore).
Szablon pusty: .env.example.
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# Ładowanie zmiennych środowiskowych z .env (jeśli istnieje)
# ---------------------------------------------------------------------------

load_dotenv()

# ---------------------------------------------------------------------------
# Ścieżki projektu
# ---------------------------------------------------------------------------

# katalog samego silnika RAG (…/3_rag_engine)
ENGINE_DIR: Path = Path(__file__).parent

# katalog główny projektu demo (…/_RAG_DEMO)
PROJECT_ROOT: Path = ENGINE_DIR.parent

# źródło danych: wygenerowane umowy w markdownie
UMOWY_DIR: Path = PROJECT_ROOT / "2_umowy_wygenerowane"

# katalog persistent ChromaDB
CHROMA_DB_DIR: Path = ENGINE_DIR / "chroma_db"

# ---------------------------------------------------------------------------
# Modele
# ---------------------------------------------------------------------------

# Embeddings: BAAI/bge-m3 — multilingual, znakomity dla polskiego, 1024 dim
EMBEDDING_MODEL: str = "BAAI/bge-m3"

# LLM: Claude Sonnet (do zmiany w .env jeśli chcesz Opus)
LLM_MODEL: str = os.getenv("LLM_MODEL", "claude-sonnet-5-5")

# ---------------------------------------------------------------------------
# Parametry retrieval
# ---------------------------------------------------------------------------

TOP_K: int = 10
CHUNK_OVERLAP: int = 100  # liczba znaków overlapu (dla długich paragrafów)
MAX_CHUNK_CHARS: int = 4000  # twardy limit długości chunka — długie § dzielimy

# ---------------------------------------------------------------------------
# Kolekcja ChromaDB
# ---------------------------------------------------------------------------

COLLECTION_NAME: str = "umowy_budowlane"

# ---------------------------------------------------------------------------
# Klucze API (TYLKO z env — NIGDY w kodzie)
# ---------------------------------------------------------------------------

ANTHROPIC_API_KEY: str | None = os.getenv("ANTHROPIC_API_KEY")

# ---------------------------------------------------------------------------
# Parametry generatora
# ---------------------------------------------------------------------------

MAX_TOKENS_ANSWER: int = 2048
TEMPERATURE: float = 0.2  # niska — odpowiedzi faktograficzne, zero fantazji

SYSTEM_PROMPT: str = (
    "Jesteś ekspertem od umów budowlanych w prawie polskim. "
    "Odpowiadasz na pytania klienta WYŁĄCZNIE na podstawie dostarczonych fragmentów umów. "
    "Jeśli znajdziesz klauzulę ryzykowną, niekorzystną, niezgodną z prawem lub sprzeczną z inną "
    "klauzulą z tej samej umowy — WSKAŻ JĄ WYRAŹNIE: cytat + numer paragrafu + nazwa umowy. "
    "Jeśli dane fragmenty nie zawierają odpowiedzi — napisz to wprost zamiast zgadywać. "
    "Odpowiadaj po polsku, konkretnie, bez lania wody. Każdą tezę popieraj cytatem i źródłem "
    "w formacie [umowa: NUMER, § X]."
)


def require_api_key() -> str:
    """Zwróć klucz lub rzuć jasny błąd jeśli nie jest ustawiony."""
    if not ANTHROPIC_API_KEY:
        raise RuntimeError(
            "Brak ANTHROPIC_API_KEY. Utwórz plik .env w folderze 3_rag_engine/ "
            "na wzór .env.example i wpisz tam swój klucz z https://console.anthropic.com/."
        )
    return ANTHROPIC_API_KEY
