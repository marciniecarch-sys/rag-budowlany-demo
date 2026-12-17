# Generator wariantów umów budowlanych (demo RAG)

Skrypt generuje 50 unikalnych wariantów fikcyjnych umów budowlanych z 7 szablonów `.md` — do demo systemu RAG na realistycznym korpusie dokumentów prawnych.

> **DANE FIKCYJNE** — wszystkie nazwy firm, osób, adresów i numerów (NIP/KRS/REGON) są wymyślone. Zero podobieństwa do rzeczywistych podmiotów. NIP/REGON zachowują poprawną sumę kontrolną wyłącznie po to, żeby demo wyglądało profesjonalnie.

---

## Jak uruchomić

```powershell
cd "e:\22. Cloude\_RAG_DEMO\1_generator_umow"
python generator.py --seed 42 --count 50 --out ../2_umowy_wygenerowane/
```

Albo w minimalnej formie (domyślne wartości):

```powershell
python generator.py
```

---

## Parametry CLI

| Flaga         | Default                              | Opis                                             |
|---------------|--------------------------------------|--------------------------------------------------|
| `--seed`      | `42`                                 | Seed dla `random` — reprodukowalność wyników     |
| `--count`     | `50`                                 | Łączna liczba umów do wygenerowania              |
| `--out`       | `../2_umowy_wygenerowane/`           | Folder docelowy na `.md`                         |
| `--szablony`  | `./szablony/`                        | Folder źródłowy z szablonami                     |
| `-v`          | —                                    | Verbose (debug logging + statystyki pułapek)     |

---

## Co produkuje

- **50 plików `.md`** w `../2_umowy_wygenerowane/` — każdy to kompletna umowa budowlana
- Nazewnictwo: `{numer_szablonu:02d}_{nr_wariantu:02d}_{slug_firmy}.md`
  - np. `01_03_Budimar_Konstrukcje.md`, `02_07_Erbud_Tech.md`
- Każda umowa zaczyna się od komentarza HTML `<!-- DANE FIKCYJNE... -->` z seedem i timestampem

Rozdział wariantów na szablony jest automatyczny — jeśli jest 7 szablonów i `--count 50`, każdy dostaje 7-8 wariantów (reszta rozłożona równomiernie).

---

## Zakres randomizacji

| Co jest losowane                     | Zakres / słownik                                       |
|--------------------------------------|--------------------------------------------------------|
| Nazwy firm (inwestorzy, GW, podwyk., projektanci, dostawcy) | ~15 fikcyjnych per typ (`dane_fikcyjne.py`) |
| Adresy siedzib i inwestycji          | ul. + numer + kod + miasto (12 miast, 22 ulice)       |
| Osoby reprezentujące                 | Imię + nazwisko (27 imion + 18 nazwisk, obie płcie)   |
| Daty (zawarcie, rozpoczęcie, zakończenie) | ±6 miesięcy od 2026-01-01, czas realizacji 90-540 dni |
| Kwoty                                | Bazowa per typ umowy ±30% (zaokrągl. do 1000 zł)      |
| NIP / REGON / KRS                    | Generowane programowo (poprawna suma kontrolna)       |
| Procenty kar, kaucji, waloryzacji    | Realistyczne widełki (`rng.choice`)                   |
| Okresy gwarancji / rękojmi           | 24 / 36 / 48 / 60 mies.                               |
| Formy zabezpieczenia                 | Gwarancja bankowa / ubezp. / kaucja / weksel          |

Każdy wariant jest **spójny wewnętrznie** — np. `KWOTA_BRUTTO = KWOTA_NETTO * 1.23`, `DATA_ZAKONCZENIA > DATA_ROZPOCZECIA`, `KWOTA_NETTO_SLOWNIE_TEKST` koresponduje z kwotą cyfrową (konwersja PL słownie).

---

## Zachowane „pułapki" (kluczowe dla demo RAG)

Skrypt **nie modyfikuje struktury paragrafów** — wszystkie pułapki z oryginalnych szablonów są zachowane w każdym wariancie:

- kaskada zależności przy odbiorze
- milczące uznanie odbioru (z wyjątkiem)
- eskalacja kar przy długotrwałym opóźnieniu
- klauzula waloryzacyjna cen materiałów / energii / paliw
- potrącenia z wynagrodzenia (bez odrębnej zgody)
- zachowanie poufności przez X lat po zakończeniu
- zakaz cesji z wyjątkami (faktoring, grupa kapitałowa, milczenie = zgoda)
- termin przepadku roszczeń gwarancyjnych
- wyłączenia z gwarancji (w tym temperatura wykonania)
- zawieszenie uprawnienia do odstąpienia (force majeure + opóźnienie zamawiającego)

Każda wygenerowana umowa jest walidowana — logger raportuje, ile z 10 słów-kluczy pułapek wystąpiło w tekście.

---

## Pliki w folderze

- `generator.py` — główny skrypt (CLI, logger, pętla generacji, walidacja)
- `dane_fikcyjne.py` — słowniki fikcyjnych firm, osób, miast, ulic, typów inwestycji
- `szablony/` — źródłowe szablony `.md` z placeholderami `{{NAZWA_PLACEHOLDERA}}`
- `README.md` — ten plik

---

## Zależności

Wyłącznie biblioteka standardowa Pythona 3.10+:

- `random`, `re`, `datetime`, `pathlib`, `argparse`, `logging`, `sys`

Brak `pip install`, brak virtualenv — działa „po wyjęciu z pudełka".

---

## Przykładowe scenariusze

```powershell
# Reprodukowalna generacja 50 umów (seed 42):
python generator.py --seed 42 --count 50

# Inny zestaw danych (seed 100):
python generator.py --seed 100 --count 50

# Mały zestaw do testu (10 umów):
python generator.py --count 10

# Debug verbose (widać wszystkie brakujące placeholdery):
python generator.py -v

# Niestandardowy folder wyjściowy:
python generator.py --out d:/tmp/umowy_test/
```

---

## Wyjście z loggera (przykład)

```
[13:45:02] INFO    ============================================================
[13:45:02] INFO    Generator umów budowlanych (demo RAG)
[13:45:02] INFO    ============================================================
[13:45:02] INFO    Seed:      42
[13:45:02] INFO    Count:     50
[13:45:02] INFO    Znaleziono 7 szablonów: [...]
[13:45:02] INFO    Szablon 01_umowa_gw_podwykonawca.md -> 8 wariantów
[13:45:02] INFO      [  1/ 50] 01_01_Erbud_Tech.md (pułapki: 10/10)
[13:45:02] INFO      [  2/ 50] 01_02_Technobud.md (pułapki: 10/10)
...
[13:45:03] INFO    GOTOWE. Statystyki:
[13:45:03] INFO      wygenerowane:          50 / 50
[13:45:03] INFO      szablony:              7
[13:45:03] INFO      brakujące placeholdery: 0 (łącznie)
[13:45:03] INFO      pułapki (średnia):     10.0 / 10
```
