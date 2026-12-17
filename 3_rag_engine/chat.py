"""CLI chat — REPL dla silnika RAG na umowach budowlanych.

Uruchomienie:
    python -m 3_rag_engine.chat
"""

from __future__ import annotations

import sys
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

try:
    from .config import LLM_MODEL, TOP_K
    from .generator import generate_answer
    from .indexer import build_index
    from .retriever import RetrievedChunk, collection_stats, retrieve
except ImportError:
    sys.path.insert(0, str(Path(__file__).parent))
    from config import LLM_MODEL, TOP_K  # type: ignore[no-redef]
    from generator import generate_answer  # type: ignore[no-redef]
    from indexer import build_index  # type: ignore[no-redef]
    from retriever import (  # type: ignore[no-redef]
        RetrievedChunk,
        collection_stats,
        retrieve,
    )


console = Console()


# ---------------------------------------------------------------------------
# UI helpery
# ---------------------------------------------------------------------------


BANNER = (
    "[bold cyan]RAG — Umowy budowlane[/bold cyan]\n"
    "[dim]Zadaj pytanie o klauzule, ryzyka, sprzeczności w umowach.[/dim]\n"
    "[dim]Komendy:[/dim] [green]/help  /stats  /reindex  /exit[/green]"
)


HELP = """
[bold]Komendy:[/bold]
  [green]/help[/green]      — ta pomoc
  [green]/stats[/green]     — ile umów i chunków w indeksie
  [green]/reindex[/green]   — przebuduj indeks od zera (po dodaniu nowych umów)
  [green]/exit[/green]      — wyjście (albo /quit, Ctrl+C)

[bold]Przykładowe pytania:[/bold]
  - Czy w umowie GW/2026/001 jest klauzula o jednostronnym przedłużeniu terminu?
  - Jakie są ryzyka waloryzacji cen w umowach dostawy materiałów?
  - W której umowie jest nielegalne zrzeczenie się praw autorskich osobistych?
  - Pokaż klauzule retroaktywne w aneksach.
  - Które umowy mają kary skumulowane powyżej 100% wartości kontraktu?
"""


def _print_sources(chunks: list[RetrievedChunk]) -> None:
    """Krótka tabelka ze źródłami, z których LLM mógł korzystać."""
    if not chunks:
        return
    table = Table(
        title="Źródła (top-k fragmentów)",
        show_header=True,
        header_style="bold magenta",
        show_lines=False,
    )
    table.add_column("#", justify="right", style="dim", width=3)
    table.add_column("Umowa", style="cyan")
    table.add_column("Typ", style="yellow")
    table.add_column("Paragraf", style="green")
    table.add_column("Score", justify="right", style="dim")

    for i, c in enumerate(chunks, 1):
        m = c.metadata
        table.add_row(
            str(i),
            str(m.get("umowa_id", "?")),
            str(m.get("typ_umowy", "?")),
            str(m.get("paragraf", "?")),
            f"{c.score:.3f}",
        )
    console.print(table)


def _show_stats() -> None:
    try:
        stats = collection_stats()
        console.print(
            Panel(
                f"Umów w indeksie: [bold]{stats['umowy']}[/bold]\n"
                f"Chunków:         [bold]{stats['chunks']}[/bold]\n"
                f"Model LLM:       [bold]{LLM_MODEL}[/bold]\n"
                f"Top-K:           [bold]{TOP_K}[/bold]",
                title="Statystyki",
                border_style="blue",
            )
        )
    except Exception as exc:  # noqa: BLE001
        console.print(f"[red]Błąd statystyk:[/red] {exc}")


# ---------------------------------------------------------------------------
# REPL
# ---------------------------------------------------------------------------


def _handle_command(cmd: str) -> bool:
    """Zwraca True jeśli to była komenda (obsłużona), False jeśli to pytanie."""
    cmd_norm = cmd.strip().lower()
    if cmd_norm in {"/exit", "/quit", "exit", "quit"}:
        console.print("[dim]Do zobaczenia.[/dim]")
        raise SystemExit(0)
    if cmd_norm == "/help":
        console.print(HELP)
        return True
    if cmd_norm == "/stats":
        _show_stats()
        return True
    if cmd_norm == "/reindex":
        console.print("[yellow]Przebudowuję indeks od zera…[/yellow]")
        build_index(reset=True)
        return True
    return False


def _answer_question(query: str) -> None:
    console.print("[dim]Szukam relevantnych fragmentów…[/dim]")
    chunks = retrieve(query, top_k=TOP_K)

    if not chunks:
        console.print(
            "[yellow]Nic nie znalazłem w indeksie. Sprawdź /stats lub /reindex.[/yellow]"
        )
        return

    _print_sources(chunks)
    console.print(Panel("[bold]Odpowiedź:[/bold]", border_style="green"))
    try:
        generate_answer(query, chunks, stream_to_console=True)
    except Exception as exc:  # noqa: BLE001
        console.print(f"\n[red]Błąd generatora:[/red] {exc}")


def main() -> None:
    console.print(Panel(BANNER, border_style="cyan"))
    _show_stats()

    while True:
        try:
            query = Prompt.ask("\n[bold cyan]Pytanie[/bold cyan]").strip()
        except (EOFError, KeyboardInterrupt):
            console.print("\n[dim]Do zobaczenia.[/dim]")
            return

        if not query:
            continue

        if query.startswith("/"):
            if _handle_command(query):
                continue
            console.print(f"[red]Nieznana komenda:[/red] {query}  (/help)")
            continue

        _answer_question(query)


if __name__ == "__main__":
    main()
