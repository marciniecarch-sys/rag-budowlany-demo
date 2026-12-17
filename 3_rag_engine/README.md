# Silnik RAG — umowy budowlane

Lokalny Retrieval-Augmented Generation na fikcyjnych umowach budowlanych.
Pokazuje, jak w praktyce zaimplementować wyszukiwanie klauzul, wykrywanie
ryzyk i sprzeczności w dokumentach prawnych branży budowlanej (AEC).

## Stack

| Warstwa      | Narzędzie                                    |
|--------------|----------------------------------------------|
| Vector store | ChromaDB (persistent, lokalny)               |
| Embeddings   | `BAAI/bge-m3` (multilingual, świetny dla PL) |
| LLM          | Anthropic Claude (Sonnet / Opus)             |
| Interfejs    | Python REPL + `rich` (ładna konsola)         |

## Wymagania

- Python 3.10+
- ~2 GB wolnego miejsca (model `bge-m3` jest duży — ~2 GB po pobraniu)
- Klucz API Anthropic: <https://console.anthropic.com/>

## Instalacja

```bash
cd "e:\22. Cloude\_RAG_DEMO\3_rag_engine"
python -m venv .venv
.venv\Scripts\activate          # Windows PowerShell:  .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Konfiguracja klucza API

**Klucz API NIGDY nie trafia do kodu ani do Gita.** Trzymamy go w `.env`:

```bash
# skopiuj szablon
copy .env.example .env         # PowerShell:  Copy-Item .env.example .env
```

Otwórz `.env` i wpisz swój klucz:

```text
ANTHROPIC_API_KEY=sk-ant-api03-...
```

Plik `.env` jest w `.gitignore` — nie trafi do repozytorium.

## Krok 1 — indeksowanie umów

Umowy w markdownie powinny być w folderze
`e:\22. Cloude\_RAG_DEMO\2_umowy_wygenerowane\` (generator z kroku 2 projektu
umieszcza je tam automatycznie).

Zaindeksuj:

```bash
# z katalogu _RAG_DEMO:
python -m 3_rag_engine.indexer

# lub z folderu silnika:
cd 3_rag_engine
python indexer.py
```

Indexer:

1. Rekursywnie wczytuje `.md` z `2_umowy_wygenerowane/`.
2. Parsuje nagłówek — wyciąga `numer_umowy`, `data_zawarcia`, strony umowy.
3. Dzieli każdą umowę po paragrafach `## § N.` (regex `^##\s+§\s+(\d+)`).
4. Dla każdego paragrafu liczy embedding (`bge-m3`, znormalizowany).
5. Zapisuje do kolekcji `umowy_budowlane` w ChromaDB (`chroma_db/`).

Metadane każdego chunka:
`umowa_id`, `typ_umowy`, `paragraf`, `tytul_paragrafu`,
`numer_umowy`, `data_zawarcia`, `strona_1`, `strona_2`, `source_file`.

Pierwsze uruchomienie pobiera model `bge-m3` z HuggingFace (~2 GB, raz).

## Krok 2 — chat

```bash
python -m 3_rag_engine.chat
```

REPL. Komendy:

| Komenda      | Działanie                                               |
|--------------|---------------------------------------------------------|
| `/help`      | Pomoc + przykładowe pytania                             |
| `/stats`     | Liczba umów i chunków w indeksie                        |
| `/reindex`   | Pełne przebudowanie indeksu (po dodaniu nowych umów)    |
| `/exit`      | Wyjście (albo `/quit`, Ctrl+C)                          |

Flow pojedynczego pytania:
**pytanie → `retriever.retrieve()` top-K fragmentów → `generator.generate_answer()`
z Claude API (streaming) → wyświetlenie odpowiedzi + tabela źródeł.**

## Przykładowe pytania demo

1. Czy w umowie GW/2026/001 jest klauzula pozwalająca na jednostronne przedłużenie terminu?
2. Jakie są ryzyka waloryzacji cen w umowach dostawy materiałów?
3. W której umowie jest nielegalne zrzeczenie się praw autorskich osobistych?
4. Pokaż wszystkie klauzule retroaktywne w aneksach.
5. Które umowy mają kary skumulowane powyżej 100% wartości kontraktu?

## Strategia chunkingu

Chunking jest **per paragraf `§`** — nie po stałej liczbie tokenów.

Dlaczego:

- Umowy są z natury modularne — każdy `§` to jedna klauzula tematyczna
  (termin, wynagrodzenie, kary, odbiory, prawa autorskie, siła wyższa).
- Dzięki temu wyszukiwanie zwraca CAŁĄ klauzulę, a nie urwaną połowę zdania
  w środku ust. 4 — LLM dostaje kontekst wystarczający do oceny ryzyka.
- Numer paragrafu idzie do metadanych — łatwe cytowanie w odpowiedzi
  (`[umowa: 01_1, § 5]`).
- Bardzo długie paragrafy są automatycznie dzielone z lekkim overlapem
  (`MAX_CHUNK_CHARS=4000`, `overlap=100`), żeby zmieścić się w oknie
  modelu embeddings.

## Konfiguracja — `config.py`

Najważniejsze parametry:

```python
EMBEDDING_MODEL = "BAAI/bge-m3"
LLM_MODEL       = "claude-sonnet-5-5"    # nadpisywane przez LLM_MODEL w .env
TOP_K           = 10
MAX_CHUNK_CHARS = 4000
```

Ścieżki (konfigurowane automatycznie przez `Path(__file__)`):

```text
UMOWY_DIR      = _RAG_DEMO/2_umowy_wygenerowane/
CHROMA_DB_DIR  = _RAG_DEMO/3_rag_engine/chroma_db/
```

## Bezpieczeństwo

- `ANTHROPIC_API_KEY` — **tylko** w `.env`, **nigdy** w kodzie.
- `.env` i `chroma_db/` są w `.gitignore`.
- Odpytywanie API: niski `temperature=0.2` (odpowiedzi faktograficzne).
- System prompt zabrania zmyślania: jeśli w fragmentach brak odpowiedzi,
  model ma to powiedzieć wprost.

## Struktura plików silnika

```text
3_rag_engine/
├── __init__.py
├── config.py            # ścieżki, modele, parametry, ANTHROPIC_API_KEY z env
├── indexer.py           # .md → chunki → embeddingi → ChromaDB
├── retriever.py         # pytanie → top-K relevantnych chunków
├── generator.py         # chunki + pytanie → Claude API (streaming)
├── chat.py              # CLI REPL
├── requirements.txt
├── .env.example         # szablon — skopiuj do .env i uzupełnij
├── chroma_db/           # persistent vector store (nie commituj)
└── README.md            # ten plik
```
