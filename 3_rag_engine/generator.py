"""Generator: łączy retrieved context + pytanie i generuje odpowiedź przez Claude API.

Używa streamowania — fragmenty odpowiedzi lecą do konsoli od razu.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Iterator

import anthropic
from rich.console import Console

try:
    from .config import (
        LLM_MODEL,
        MAX_TOKENS_ANSWER,
        SYSTEM_PROMPT,
        TEMPERATURE,
        require_api_key,
    )
    from .retriever import RetrievedChunk
except ImportError:
    sys.path.insert(0, str(Path(__file__).parent))
    from config import (  # type: ignore[no-redef]
        LLM_MODEL,
        MAX_TOKENS_ANSWER,
        SYSTEM_PROMPT,
        TEMPERATURE,
        require_api_key,
    )
    from retriever import RetrievedChunk  # type: ignore[no-redef]


console = Console()


# ---------------------------------------------------------------------------
# Budowanie promptu
# ---------------------------------------------------------------------------


def _format_chunk_block(chunk: RetrievedChunk, idx: int) -> str:
    """Pojedynczy blok kontekstu w stylu XML (łatwy do cytowania przez LLM)."""
    m = chunk.metadata
    header_bits = [
        f"umowa_id={m.get('umowa_id', '?')}",
        f"typ={m.get('typ_umowy', '?')}",
        f"paragraf={m.get('paragraf', '?')}",
    ]
    if m.get("numer_umowy"):
        header_bits.append(f"numer_umowy={m['numer_umowy']}")
    if m.get("data_zawarcia"):
        header_bits.append(f"data={m['data_zawarcia']}")

    return (
        f"<fragment nr=\"{idx}\" {' '.join(header_bits)}>\n"
        f"{chunk.text.strip()}\n"
        f"</fragment>"
    )


def build_user_prompt(query: str, chunks: list[RetrievedChunk]) -> str:
    """Zbuduj user prompt: kontekst (fragmenty umów) + pytanie."""
    if not chunks:
        context = "<brak_fragmentow/>"
    else:
        context = "\n\n".join(_format_chunk_block(c, i + 1) for i, c in enumerate(chunks))

    return (
        "Poniżej znajdują się fragmenty umów budowlanych wyszukane dla pytania klienta. "
        "Każdy fragment ma w nagłówku identyfikator umowy i numer paragrafu — używaj ich "
        "w cytatach.\n\n"
        f"<kontekst>\n{context}\n</kontekst>\n\n"
        f"<pytanie_klienta>\n{query.strip()}\n</pytanie_klienta>\n\n"
        "Odpowiedz zgodnie z zasadami z system prompta. Jeśli w kontekście brakuje danych, "
        "powiedz to wprost — nie zgaduj."
    )


# ---------------------------------------------------------------------------
# Generowanie — streaming
# ---------------------------------------------------------------------------


def _get_client() -> anthropic.Anthropic:
    return anthropic.Anthropic(api_key=require_api_key())


def stream_answer(
    query: str,
    chunks: list[RetrievedChunk],
    model: str = LLM_MODEL,
) -> Iterator[str]:
    """Generator tekstu — zwraca kolejne fragmenty odpowiedzi (do print/live)."""
    client = _get_client()
    user_prompt = build_user_prompt(query, chunks)

    with client.messages.stream(
        model=model,
        max_tokens=MAX_TOKENS_ANSWER,
        temperature=TEMPERATURE,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_prompt}],
    ) as stream:
        for text in stream.text_stream:
            yield text


def generate_answer(
    query: str,
    chunks: list[RetrievedChunk],
    model: str = LLM_MODEL,
    stream_to_console: bool = True,
) -> str:
    """Zwraca pełną odpowiedź (string). Opcjonalnie streamuje równolegle do konsoli."""
    pieces: list[str] = []
    for part in stream_answer(query, chunks, model=model):
        pieces.append(part)
        if stream_to_console:
            console.print(part, end="", soft_wrap=True, highlight=False)
    if stream_to_console:
        console.print()  # końcowy newline
    return "".join(pieces)
