# RAG dla umów budowlanych — demo umiejętności

> **System RAG (Retrieval-Augmented Generation) który czyta 50 fikcyjnych umów budowlanych, wykrywa 120+ celowo wplecionych pułapek prawno-technicznych i wskazuje je z dokładnością do paragrafu.**

**Autor:** mgr inż. arch. Emil Marciniec · [aiarch.pl](https://aiarch.pl) · [inzai.pl](https://inzai.pl) · [LinkedIn](https://www.linkedin.com/in/emil-marciniec-430b43410/)

---

## TL;DR

To jest publiczne demo pokazujące, jak zbudować realne narzędzie AI dla branży budowlanej — nie "chatbot nad PDF-em", tylko system który rozumie strukturę umowy, wie czego szukać i cytuje konkretne paragrafy. Celem demo jest udowodnić rekruterowi, inwestorowi lub klientowi AEC (Architecture, Engineering, Construction), że za AI w budowlance stoi konkretny engineering, a nie magia. Wszystko lokalne, open-source, jeden klucz API do Claude.

---

## Spis treści

1. [Problem](#1-problem)
2. [Co pokazuje to demo](#2-co-pokazuje-to-demo)
3. [Architektura](#3-architektura)
4. [Przykładowe pytania demo](#4-przykładowe-pytania-demo)
5. [Jak uruchomić](#5-jak-uruchomić)
6. [Technologie](#6-technologie)
7. [Czym to NIE jest](#7-czym-to-nie-jest)
8. [O autorze](#8-o-autorze)
9. [Licencja](#9-licencja)
10. [Status projektu](#10-status-projektu)

---

## 1. Problem

**Umowy budowlane to pole minowe:**

- Standardowa umowa GW↔Podwykonawca ma **20–50 stron**. Pułapki są ukryte w `§ 13 ust. 4c` i `§ 8 ust. 5` — nikt tego nie czyta w całości, bo brakuje czasu.
- **Prawnik za 500 zł/h** przy każdej umowie z podwykonawcą jest niekonkurencyjny — GW podpisuje 30 umów w kwartale, prawnik przeczyta 3.
- **LLM-y (ChatGPT, Gemini, Claude) halucynują** na konkretach kontraktowych. Bez RAG zmyślą numer paragrafu, zmyślą artykuł kodeksu cywilnego, zmyślą sygnaturę SN. Dają odpowiedź pewną siebie i błędną.

RAG rozwiązuje trzecie — jeśli jest zbudowany dla tej domeny, a nie z generic tutoriala.

---

## 2. Co pokazuje to demo

- **50 fikcyjnych umów** wygenerowanych proceduralnie, pokrywających **7 typów kontraktów**:
  1. GW ↔ Podwykonawca (roboty budowlane)
  2. Inwestor ↔ GW (kontrakt główny, warianty FIDIC Red/Yellow Book)
  3. Aneks / Umowa dodatkowa (zmiana zakresu, waloryzacja, retroakcja)
  4. Umowa o nadzór inwestorski
  5. Umowa o prace projektowe (PB/PW/autorski)
  6. Umowa konsorcjum
  7. Umowa dostawy materiałów budowlanych

- **120+ celowo wplecionych pułapek** z czterech kategorii:
  - **Prawne** — klauzule niezgodne z Kodeksem Cywilnym, Prawem Budowlanym, Ustawą o PZP, UOPAiPP
  - **Finansowe** — eskalacja kar umownych > 100%, ukryte waloryzacje, retroaktywne terminy płatności
  - **Cywilnoprawne** — nielegalne zrzeczenia się roszczeń, odwrócone ciężary dowodu, klauzule abuzywne
  - **Techniczne** — sprzeczne definicje "robót zamiennych" vs "dodatkowych", nieostre kryteria odbioru

- **RAG który je znajduje i cytuje** — z dokładnością do `§ X ust. Y`, z podaniem podstawy prawnej naruszenia (artykuł KC / PB / UOPAiPP).

Ground truth (lista wszystkich pułapek + prawidłowe odpowiedzi) jest w [`PUŁAPKI.md`](PU%C5%81APKI.md).

---

## 3. Architektura

```
         ┌─────────────────────────────────────┐
         │  50 umów (Markdown + PDF)           │
         └────────────────┬────────────────────┘
                          │
                          ▼
         ┌─────────────────────────────────────┐
         │  Chunking po paragrafach  §§         │
         │  (nie fixed-size — struktura umowy) │
         └────────────────┬────────────────────┘
                          │
                          ▼
         ┌─────────────────────────────────────┐
         │  Embeddings: BAAI/bge-m3            │
         │  (multilingual, PL, 1024 dim)       │
         └────────────────┬────────────────────┘
                          │
                          ▼
         ┌─────────────────────────────────────┐
         │  ChromaDB (local, persistent)       │
         └────────────────┬────────────────────┘
                          │
       ┌──────────────────┴──────────────────┐
       │                                     │
       ▼                                     ▼
 pytanie użytkownika                 retrieval top-10
       │                                     │
       └──────────────────┬──────────────────┘
                          │
                          ▼
         ┌─────────────────────────────────────┐
         │  Claude Sonnet 5.5                  │
         │  (prompt + kontekst + instrukcja    │
         │   wykrywania pułapek prawnych)      │
         └────────────────┬────────────────────┘
                          │
                          ▼
         ┌─────────────────────────────────────┐
         │  Odpowiedź + cytaty + § + art. KC   │
         └─────────────────────────────────────┘
```

**Kluczowe decyzje architektoniczne:**

- **Chunking po paragrafach, nie po tokenach** — paragraf jest jednostką sensu w umowie, cięcie co 500 znaków niszczy kontekst klauzuli.
- **`bge-m3` zamiast OpenAI `text-embedding-3`** — multilingual, dobre dla polskiego, lokalne, zero kosztów embeddingów.
- **Claude Sonnet 5.5 dla generacji** — duży kontekst, dobre reasoning prawne, instrukcja systemowa trenuje go na wykrywanie konkretnych wzorców pułapek.

---

## 4. Przykładowe pytania demo

| Pytanie | Co RAG wykrywa | Podstawa |
|---|---|---|
| "W której umowie jest nielegalne zrzeczenie się praw autorskich osobistych?" | Umowa `PP/2026/001`, `§ 6 ust. 3` | Sprzeczne z art. 16 UOPAiPP (prawa osobiste są niezbywalne) |
| "Pokaż wszystkie klauzule retroaktywne" | `Aneks nr 1 do GW/2026/001`, `§ 1 ust. 2` — obowiązek wsteczny od 1.10.2026, podpis 5.11.2026 | Art. 3 KC (retroakcja wymaga wyraźnej podstawy prawnej) |
| "Gdzie są kary umowne eskalacyjne powyżej 100% wartości?" | `GW/2026/001` + `Aneks nr 1` — skumulowane do **125%** wartości netto | Art. 484 § 2 KC (możliwość miarkowania rażąco wygórowanej kary) |
| "Czy inspektor nadzoru ponosi solidarną odpowiedzialność z GW?" | Umowa `NI/2026/001`, `§ 11 ust. 2` — zapis **NIELEGALNY** | Art. 25–26 Prawa Budowlanego (inspektor działa z ramienia inwestora, nie solidarnie z wykonawcą) |
| "Czy w umowie dostawy jest klauzula MFN (Most Favoured Nation)?" | Umowa `DOS/2026/001`, `§ 12 ust. 1` — tak, z zastrzeżeniem (definicja "innego klienta" zawęża ją do nieistniejącej kategorii) | Mechanizm MFN z pułapką w definicjach |

Pełna lista 120+ pułapek + oczekiwane odpowiedzi RAG → [`PUŁAPKI.md`](PU%C5%81APKI.md).

---

## 5. Jak uruchomić

Wymagania: **Python 3.10+**, ~2 GB wolnego miejsca na model `bge-m3`, klucz Anthropic API (można wyciągnąć na stronie [console.anthropic.com](https://console.anthropic.com)).

```bash
# 1. Sklonuj repo
git clone https://github.com/marciniecarch-sys/rag-budowlany-demo.git
cd rag-budowlany-demo

# 2. Zainstaluj zależności
pip install -r 3_rag_engine/requirements.txt

# 3. Ustaw klucz API
cp 3_rag_engine/.env.example 3_rag_engine/.env
# Edytuj plik .env i wpisz: ANTHROPIC_API_KEY=sk-ant-...

# 4. Wygeneruj 50 umów (kilka sekund)
python 1_generator_umow/generator.py --seed 42 --count 50

# 5. Zaindeksuj do ChromaDB (30-60s przy pierwszym uruchomieniu)
python -m 3_rag_engine.indexer

# 6. Uruchom interaktywny chat
python -m 3_rag_engine.chat
```

Po uruchomieniu zadaj jedno z pytań z tabeli powyżej lub własne — RAG pokaże cytaty z numerami paragrafów.

Opcjonalnie: wygenerowanie PDF-ów z umów:

```bash
python 4_md_to_pdf/convert.py --input 2_umowy_wygenerowane/ --output 2_umowy_wygenerowane_pdf/
```

---

## 6. Technologie

| Warstwa | Narzędzie | Uwagi |
|---|---|---|
| Runtime | Python 3.10+ | — |
| Vector store | ChromaDB | lokalny, persystentny, zero hostingu |
| Embeddings | `sentence-transformers` + `BAAI/bge-m3` | multilingual, 1024 dim, dobry dla PL |
| LLM (generation) | Anthropic Claude Sonnet 5.5 | duży kontekst, reasoning prawne |
| CLI | `rich` | formatowanie odpowiedzi, kolory, tabele |
| PDF out | `weasyprint` / `fpdf2` | konwersja MD → PDF z polskimi znakami |
| MD out | ręczne szablony + `jinja2`-like | 7 wzorców, losowanie wariantów |

Pełna lista: [`3_rag_engine/requirements.txt`](3_rag_engine/requirements.txt).

---

## 7. Czym to NIE jest

- ❌ **NIE jest to gotowy produkt komercyjny.** To demo architektury — jeśli chcesz uruchomić dla siebie, trzeba dostroić chunking, prompt i prompty retrieval pod Twój konkretny typ dokumentów.
- ❌ **NIE są to prawdziwe umowy.** Wszystkie nazwy firm (BUDREX Sp. z o.o., ARKADA-BUD S.A. itp.), NIP-y, REGON-y, adresy, imiona i nazwiska — całkowicie fikcyjne. Żadna rzeczywista firma ani osoba nie ma z tym nic wspólnego.
- ❌ **NIE jest to porada prawna.** Przed podpisaniem rzeczywistej umowy ZAWSZE skonsultuj się z prawnikiem specjalizującym się w prawie budowlanym. RAG może pomóc odsiać 80% śmieciowych klauzul, ale nie zastąpi radcy prawnego.
- ✅ **JEST to demo pokazujące**, jak podobny system można zbudować pod konkretne archiwum umów konkretnej firmy — generalnego wykonawcy, biura projektowego, działu prawnego dewelopera.

---

## 8. O autorze

**mgr inż. arch. Emil Marciniec** — architekt z uprawnieniami budowlanymi bez ograniczeń do projektowania, 10+ lat w branży AEC. W tym doświadczenie jako pełnomocnik prezesa generalnego wykonawcy — od środka wiem, jak wyglądają umowy po stronie GW i jakie są realne pułapki w kontraktach z podwykonawcami, inwestorami i dostawcami.

Buduję rozwiązania AI dla branży budowlanej: automatyzacja analizy umów, RAG nad bazami SIWZ i specyfikacji, wizualizacje architektoniczne AI, agenty do zarządzania projektem.

**Kontakt:**
- Strona: [aiarch.pl](https://aiarch.pl)
- Platforma: [inzai.pl](https://inzai.pl)
- LinkedIn: [emil-marciniec](https://www.linkedin.com/in/emil-marciniec-430b43410/)

---

## 9. Licencja

**CC BY-NC-ND 4.0** — Creative Commons Uznanie autorstwa — Użycie niekomercyjne — Bez utworów zależnych 4.0 Międzynarodowe.

Co to znaczy w praktyce:

- ✅ Możesz **oglądać** kod i dokumentację
- ✅ Możesz **cytować** z podaniem źródła (link do tego repo + imię i nazwisko autora)
- ❌ **NIE możesz** używać komercyjnie bez wyraźnej zgody
- ❌ **NIE możesz** tworzyć utworów pochodnych (forków z modyfikacjami, re-packowania, white-labelingu)

Pełny tekst licencji: [`LICENSE`](LICENSE).

Chcesz uruchomić coś podobnego dla swojej firmy? Napisz: [aiarch.pl → kontakt](https://aiarch.pl).

---

## 10. Status projektu

🚧 **DEMO — work in progress.** Kod jest przykładem architektury referencyjnej i może wymagać dostrojenia pod konkretne use case (inny typ dokumentów, inny język branżowy, inne pułapki).

- [x] Szablony umów (7 typów, Markdown)
- [x] Generator Python (50 wariantów, seedowany)
- [x] Konwerter MD → PDF (polskie znaki, weasyprint)
- [x] RAG engine (ChromaDB + bge-m3 + Claude)
- [x] CLI chat (rich, kolory, cytaty)
- [x] Lista pułapek + ground truth
- [ ] Streamlit UI (opcjonalnie)
- [ ] Nagranie demo (GIF / wideo)
- [ ] Publikacja repo publicznego

---

*Ostatnia aktualizacja: 2026-12-17*
