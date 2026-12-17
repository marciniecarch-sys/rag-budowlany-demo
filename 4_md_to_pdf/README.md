# md_to_pdf — konwerter umów Markdown → PDF

Skrypt `convert.py` zamienia 50 umów w `.md` z folderu `../2_umowy_wygenerowane/`
na profesjonalnie wyglądające PDF-y w folderze `../2_umowy_wygenerowane_pdf/`.

PDF-y są **opcjonalne dla RAGa** (RAG indeksuje MD). Są tu po to, żeby demo
wyglądało profesjonalnie — rekruter widzi folder 50 PDF-ów → „wow”.

---

## Wybór technologii: `fpdf2`

| Opcja | Dlaczego odrzucone / wybrane |
|---|---|
| **weasyprint** | Preferowany jakościowo (pełne CSS), **ale nie startuje na tym PC** — brak GTK/Pango DLL (`ImportError` przy `from weasyprint`). Instalacja GTK pod Windows to dodatkowa robota. |
| **md2pdf** | Wrapper nad weasyprint → ten sam problem co wyżej. |
| **fpdf2** ✅ | Pure Python, działa od razu, pełne UTF-8 przez osadzenie TTF (`DejaVuSans.ttf`), natywne hooki `header()`/`footer()`, `{nb}` dla „strona X z Y”, wbudowana obsługa tabel i markdown w komórkach. **Zero systemowych zależności.** |

Plik `style.css` został zachowany **tylko jako dokumentacja decyzji stylistycznych**
(kolory, fonty, marginesy) — convert.py nie używa go, bo fpdf2 nie czyta CSS.
Gdyby kiedyś migrować na weasyprint, CSS jest gotowy.

---

## Instalacja

```powershell
cd "e:\22. Cloude\_RAG_DEMO\4_md_to_pdf"
pip install -r requirements.txt
```

Wymagane czcionki — **już są** w Windows 11:
- `C:\Windows\Fonts\DejaVuSans.ttf`
- `C:\Windows\Fonts\DejaVuSans-Bold.ttf`
- (+ italic / bold-italic warianty)

Jeśli ich zabraknie — skrypt zwróci błąd i pokaże ścieżki do poprawy.

---

## Uruchomienie

**Domyślne (najszybsze):**

```powershell
python convert.py
```

Ścieżki domyślne:
- wejście: `../2_umowy_wygenerowane/`
- wyjście: `../2_umowy_wygenerowane_pdf/`
- 4 procesy równoległe

**Z opcjami:**

```powershell
python convert.py --parallel 8 --verbose
python convert.py --input-dir ../other --output-dir ../pdf_out
python convert.py --skip-existing            # pomija już istniejące PDF-y
python convert.py --parallel 1               # tryb sekwencyjny (debug)
python convert.py --no-verify                # pomija kontrolę polskich znaków
```

**Pomoc:**

```powershell
python convert.py --help
```

---

## Co znajdzie się w PDF

- **Strona 1:** tytuł umowy (14 pt, bold, granatowy #1e3a5f) + numer umowy
  pod spodem + linia separująca + nazwa inwestora
- **Strony 2…N:** nagłówek strony (nazwa inwestora | `Umowa nr XXX`)
  + linia separująca
- **Stopka każdej strony:** `Strona X z Y`, wyśrodkowana, szara
- **§ nagłówki:** 11 pt bold, granatowe, numerowane `§ 1`, `§ 2`, …
- **Listy:** bullety `•` dla `-`, numeracja `1.` zachowana
- **Tabele:** borders ALL + naprzemienny fill (`#f0f0f5`)
- **Marginesy:** 2 cm ze wszystkich stron
- **Font:** DejaVu Sans 10 pt, interlinia 1,15, justify
- **Filtrowane z MD przed konwersją:**
  - sekcje `## 🎯 Lista pułapek` (meta-dane dla RAG, nie dla druku)
  - wszystkie emoji (nie są drukowalne we fpdf2 bez osobnego fontu emoji)

---

## Weryfikacja polskich znaków — automatyczna

Zgodnie z globalną regułą projektu (CLAUDE.md), po konwersji skrypt
**automatycznie otwiera pierwszy PDF przez `pdfplumber`** i sprawdza, czy
zawiera co najmniej 3 różne polskie znaki z zestawu `ą ę ć ł ń ó ś ź ż`.

- ✅ Znalezione → log informacyjny `[verify] OK — znaleziono: ąćęłóż`
- ❌ Brak → **duże ostrzeżenie** z rekomendacją sprawdzenia ręcznego

### Ręczna weryfikacja (gdyby ktoś chciał powtórzyć sam)

```python
import pdfplumber
with pdfplumber.open("../2_umowy_wygenerowane_pdf/umowa_001.pdf") as pdf:
    text = pdf.pages[0].extract_text()
print([c for c in "ąęćłńóśźż" if c in text])
# Oczekiwany wynik: lista zawierająca co najmniej 3 litery
```

Jeśli test pokaże brak polskich znaków — font **nie osadził się** poprawnie.
W `convert.py` wszystkie 4 warianty TTF są rejestrowane jawnie przez `add_font()`,
więc problem może wystąpić tylko gdyby pliki `.ttf` zostały usunięte z `C:\Windows\Fonts\`.

---

## Obsługa błędów

- Każdy MD konwertowany niezależnie — awaria jednego nie zatrzymuje reszty
- Na końcu wypisane **podsumowanie**:
  - ile OK / pominięto / błędów
  - lista plików które nie przeszły + typ błędu
- Exit code: `0` jeśli wszystko OK, `1` jeśli były błędy, `2` jeśli brak fontów

---

## Struktura folderu

```text
4_md_to_pdf/
├── convert.py         — główny skrypt
├── requirements.txt   — zależności (fpdf2 + pdfplumber)
├── style.css          — dokumentacja stylu (nie używana przez fpdf2)
└── README.md          — ten plik
```

---

## Przykładowy run

```text
$ python convert.py --verbose
17:12:03 INFO Znaleziono 50 plikow .md w ...\2_umowy_wygenerowane
17:12:03 INFO Zapis do ...\2_umowy_wygenerowane_pdf
17:12:03 INFO Procesy rownolegle: 4
17:12:04 INFO OK  umowa_001.md -> umowa_001.pdf
17:12:04 INFO OK  umowa_002.md -> umowa_002.pdf
...
17:12:12 INFO [verify] umowa_001.pdf: OK — znaleziono polskie znaki: ąćęłóńśźż

========================================================================
  PODSUMOWANIE KONWERSJI
========================================================================
  Pliki wejsciowe:   50
  Skonwertowano OK:  50
  Pominieto:          0
  Bledy:              0
  Laczny czas:       8.4 s
========================================================================
```
