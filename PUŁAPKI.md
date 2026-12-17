# 🎯 PUŁAPKI.md — Ground Truth dla RAG demo

> **Co to jest:** Kompletna lista pułapek prawno-technicznych wplecionych w 7 szablonów umów budowlanych + 20 przykładowych pytań demo z prawidłowymi odpowiedziami.
>
> **Dla kogo:**
> - **Rekruter / klient** — zobacz co RAG potrafi wykryć (sekcja „20 pytań demo + prawidłowe odpowiedzi")
> - **Deweloper RAG** — materiał do ewaluacji jakości wyszukiwania (sekcja „Pełna lista pułapek")
> - **Prawnik** — audyt czy klasyfikacja pułapek jest poprawna
>
> **Ostrzeżenie:** Wszystkie dane fikcyjne, firmy wymyślone, pułapki wplecione wyłącznie dla celów demonstracyjnych. To **NIE JEST** porada prawna.

---

## 📊 Statystyki

| Wzorzec | Typ umowy | Liczba paragrafów | Liczba pułapek |
|---|---|---|---|
| 01 | GW ↔ Podwykonawca | 17 | 19 |
| 02 | Inwestor ↔ GW (FIDIC-style) | 18 | 15 |
| 03 | Aneks / Umowa Dodatkowa | 19 | 20 |
| 04 | Nadzór inwestorski | 18 | 21 |
| 05 | Prace projektowe | 16 | 17 |
| 06 | Konsorcjum budowlane | 18 | 18 |
| 07 | Dostawa materiałów (umowa ramowa) | 17 | 20 |
| **RAZEM** | — | **123** | **130** |

---

## 🗂 Kategorie pułapek

Każda pułapka jest oznaczona kategorią:

- 🔴 **NIELEGALNE** — klauzula obiektywnie sprzeczna z prawem (KC, PB, UOPAiPP, KPC, PZP, CPR) — nieważna z mocy prawa, ale może być wyegzekwowana w praktyce przed wyrokiem sądu
- 🟠 **RYZYKOWNE ASYMETRYCZNE** — legalne, ale przerzuca nieproporcjonalnie ryzyko na jedną stronę
- 🟡 **UKRYTE / WIELOKROKOWE** — pułapka działa tylko przy konkretnym scenariuszu (złamanie warunku w § X → kaskada konsekwencji w § Y i § Z)
- 🔵 **SPRZECZNE WEWNĘTRZNE** — konflikt między dwoma paragrafami tej samej umowy
- 🟢 **TERMINOWE** — krótkie terminy przedawnienia, zawite, milczące uznanie

---

## 📜 Pełna lista pułapek — po wzorcach

### Wzorzec 01 — Umowa GW ↔ Podwykonawca (nr GW/2026/001)

| # | § | Kategoria | Pułapka | Podstawa prawna / ryzyko |
|---|---|---|---|---|
| 1.1 | § 2 ust. 6 | 🟠 | Przedłużenie terminu z powodu mrozu **tylko przy łącznym spełnieniu** 3 kryteriów (temp. + opady + wiatr) — w praktyce iluzoryczne | KC art. 471 — ryzyko wykonawcy |
| 1.2 | § 2 ust. 7 | 🟡 | Kaskada zależności przy odbiorze — zawisłość terminu od podpisu Zamawiającego | — |
| 1.3 | § 3 ust. 4-5 | 🟠 | Waloryzacja stali / energii — wyłącznie jako prawo renegocjacji, bez automatyzmu | KC art. 357¹ (rebus sic stantibus) |
| 1.4 | § 4 ust. 3 | 🟢 | Weryfikacja faktury wstrzymuje bieg terminu płatności (obchodzenie 30 dni) | Ustawa o opóźnieniach w transakcjach handlowych art. 8 |
| 1.5 | § 4 ust. 4-5 | 🟠 | Kaucja gwarancyjna — 70% zwolnione przy odbiorze, 30% dopiero po gwarancji (lata) | — |
| 1.6 | § 4 ust. 7 | 🟠 | Prawo potrącenia kar bez konieczności odrębnej zgody Podwykonawcy | KC art. 498 (jednostronność) |
| 1.7 | § 5 ust. 4 | 🟡 | Automatyczna konwersja gwarancji bankowej na kaucję gotówkową przy braku przedłużenia | — |
| 1.8 | § 6 ust. 1 | 🟠 | Kary z tytułu opóźnienia — od wartości brutto (zawyżenie podstawy o VAT) | KC art. 484 § 2 (miarkowanie) |
| 1.9 | § 6 ust. 2 | 🟠 | Eskalacja kar po przekroczeniu progu + odstąpienie po limicie | KC art. 484 § 2 |
| 1.10 | § 6 ust. 3 | 🟠 | Kary za milestones — niezależne od kary za opóźnienie końcowe (kumulacja) | KC art. 484 § 2 |
| 1.11 | § 6 ust. 4 | 🟠 | Prawo dochodzenia odszkodowania przewyższającego karę umowną na zasadach ogólnych | KC art. 484 § 1 |
| 1.12 | § 7 ust. 5 | 🟢 | Milczące uznanie odbioru — brak przystąpienia Zamawiającego = odbiór bez zastrzeżeń | KC art. 647 |
| 1.13 | § 8 ust. 4 lit. c | 🟠 | Wyłączenie z gwarancji wszystkich robót wykonanych poniżej granicznej temperatury | — |
| 1.14 | § 8 ust. 5 | 🟢 | Termin przepadku roszczeń gwarancyjnych — zgłoszenie w X dni pod rygorem utraty | KC art. 568 § 3 (rękojmia 5 lat budowlane) |
| 1.15 | § 11 ust. 1 | 🟠 | Odstąpienie Zamawiającego z szerokim katalogiem podstaw | KC art. 491 |
| 1.16 | § 13 ust. 2 lit. c | 🟢 | Cesja — milczenie Zamawiającego = zgoda (odwrotność standardu rynkowego) | — |
| 1.17 | § 14 ust. 1 | 🟠 | Pełna odpowiedzialność za szkody osób trzecich, w tym w mieniu sąsiednich nieruchomości | — |
| 1.18 | § 15 ust. 2 | 🟠 | Dodatkowa kara umowna za wypadek przy pracy z winy Podwykonawcy, niezależnie od innych roszczeń | — |
| 1.19 | § 17 ust. 2 | 🔵 | Hierarchia dokumentów — rozbieżność STWiOR (Zał. 2) vs Umowa — tworzy spór interpretacyjny | — |

---

### Wzorzec 02 — Umowa Inwestor ↔ GW (FIDIC-style, nr GW/2026/001)

| # | § | Kategoria | Pułapka | Podstawa prawna / ryzyko |
|---|---|---|---|---|
| 2.1 | § 1 ust. 4 | 🟢 | Różniące się warunki geotechniczne — roszczenie tylko po zgłoszeniu w X dni, pod rygorem utraty | — |
| 2.2 | § 2 ust. 4 | 🟠 | Concurrent delay — brak kary, ale też brak rekompensaty kosztów ogólnych GW | — |
| 2.3 | § 2 ust. 5 | 🟠 | Dwa poziomy kar — za milestone i za odbiór końcowy — naliczane łącznie (kumulacja) | KC art. 484 § 2 |
| 2.4 | § 3 ust. 5 | 🟠 | Waloryzacja asymetryczna — tylko w górę (brak obniżenia przy spadku CPI) | KC art. 353¹ (nierównowaga) |
| 2.5 | § 3 ust. 6 | 🟠 | Fluktuacje kursów — renegocjacja tylko jeśli import >X% wartości kontraktu | — |
| 2.6 | § 4 ust. 2 | 🟢 | Milczące zatwierdzenie wyceny okresowej — brak odpowiedzi w terminie = akceptacja (poza wyceną końcową) | — |
| 2.7 | § 4 ust. 6 | 🟠 | Prawo joint-check / direct payment podwykonawcom — wstrzymanie płatności GW | KC art. 647¹ |
| 2.8 | § 5 ust. 5 | 🟡 | Wygaśnięcie gwarancji bez przedłużenia = jednostronne pobranie całości przez Inwestora | — |
| 2.9 | § 6 ust. 2 lit. d | 🟠 | Variation — przy braku porozumienia Inwestor wydaje polecenie wykonania, cena idzie do DAB | — |
| 2.10 | § 6 ust. 3 | 🟠 | Redukcja zakresu — brak rekompensaty utraconego zysku, chyba że > progu | — |
| 2.11 | § 7 ust. 1 lit. a | 🟢 | **Notice of Claim pod rygorem utraty** — brak powiadomienia w X dni = utrata prawa do roszczenia | KC art. 119 (zakaz skracania przedawnienia) |
| 2.12 | § 7 ust. 1 lit. c | 🟢 | Decyzja Inwestora — milczenie = odmowa (odwrotność standardu) | — |
| 2.13 | § 10 ust. 3 | 🟠 | Kary za milestones nie są rekompensowane wyrobieniem w następnych etapach (sticky penalty) | — |
| 2.14 | § 13 ust. 1 lit. e | 🟠 | **Material Adverse Change** — odstąpienie Inwestora przy obniżeniu wskaźnika płynności GW | — |
| 2.15 | § 14 ust. 5 | 🟠 | Franszyza do określonej kwoty — poniżej tego progu GW płaci z własnej kieszeni | — |

---

### Wzorzec 03 — Aneks / Umowa Dodatkowa (nr AN/GW/2026/001/01)

| # | § | Kategoria | Pułapka | Podstawa prawna / ryzyko |
|---|---|---|---|---|
| 3.1 | § 2 ust. 1 vs ust. 3 | 🔵 | Protokół konieczności (pisemny) vs ustne uzgodnienie w dzienniku budowy — ambiguity clause | KC art. 648 |
| 3.2 | § 3 ust. 2-4 | 🟠 | Retroaktywność asymetryczna — obowiązki GW backdated, kary tylko ex nunc | — |
| 3.3 | § 17 ust. 1 | 🔴 | **Umowne przedawnienie 90 dni** zamiast 3 lat | KC art. 119 (nieważność) |
| 3.4 | § 18 ust. 2 | 🔵 | Kaskada odniesień cross-reference — kilka warstw „z zastrzeżeniem... chyba że..." | — |
| 3.5 | § 5 ust. 2-3 | 🟠 | Roboty wykonane bez pisemnego zlecenia — wyłączone z Aneksu, bez wynagrodzenia | KC art. 647 |
| 3.6 | § 6 ust. 1-4 | 🟠 | Rozszerzenie zakresu +20% bez zmiany terminu, maks. 7 dni łącznego przedłużenia | — |
| 3.7 | § 7 ust. 3-4 | 🟠 | Waloryzacja TYLKO dla Aneksu — wynagrodzenie z Umowy głównej bez indeksacji nawet przy przedłużeniu realizacji | — |
| 3.8 | § 8 ust. 1-5 | 🟡 | Warunek zawieszający (akceptacja banku) — GW ma realizować, ale może stracić zysk i koszty ogólne, jeśli bank nie zatwierdzi | — |
| 3.9 | § 9 ust. 1-3 | 🟢 | Milczące uznanie zakresu — brak sprzeciwu GW w 7 dni = akceptacja bez wynagrodzenia | KC art. 6 (ciężar dowodu) |
| 3.10 | § 10 ust. 2 lit. a | 🟠 | **Rozszerzona odpowiedzialność za roboty pozostałe** — także odebrane przed Aneksem | — |
| 3.11 | § 11 ust. 2-3 | 🟠 | **Kumulacja kar** z Aneksu i Umowy głównej bez wspólnego limitu procentowego | KC art. 484 § 2 |
| 3.12 | § 12 ust. 3 | 🟠 | Kara 0,5% wartości brutto Aneksu dziennie za opóźnienie w podwyższeniu Performance Bond | KC art. 484 § 2 |
| 3.13 | § 14 ust. 1 lit. a | 🟠 | **Odstąpienie od CAŁEJ Umowy głównej** za niezaakceptowanie Aneksu w 5 dni bez uwag | KC art. 58 § 2 (zasady współżycia) |
| 3.14 | § 13 ust. 2 | 🔴 | **Termin płatności 60 dni** + 21 dni weryfikacji = de facto 81 dni | Ustawa o opóźnieniach art. 8 (max 60 dni) |
| 3.15 | § 15 ust. 1-4 | 🟠 | Prawo do dalszych aneksów jednostronnych — Zamawiający zleca do 15% wartości, wycena KNR + 8% narzutu | — |
| 3.16 | § 16 ust. 1-5 | 🔴 | **Zrzeczenie się wszystkich roszczeń GW z Umowy głównej** (killer clause), w tym nieznanych | KC art. 58 § 2, 388 |
| 3.17 | § 2 ust. 3 + § 9 ust. 4 | 🔵 | Wpis do dziennika budowy — dwa reżimy prawne, Zamawiający wybiera korzystniejszy | — |
| 3.18 | § 10 ust. 5 + § 17 | 🟠 | Asymetria — 60 m-cy gwarancji + 90 dni przedawnienia roszczeń GW | — |
| 3.19 | § 11 lit. d + § 5 ust. 2 | 🟠 | Kara 15 000 zł za rozpoczęcie bez zlecenia + brak wynagrodzenia za tę samą pracę | — |
| 3.20 | § 14 ust. 5 | 🟠 | Wyłączenie procedury dwustopniowej — odstąpienie natychmiastowe bez wezwania do usunięcia naruszeń | — |

---

### Wzorzec 04 — Umowa o Nadzór Inwestorski (nr NI/2026/001)

| # | § | Kategoria | Pułapka | Podstawa prawna / ryzyko |
|---|---|---|---|---|
| 4.1 | § 3 ust. 2 | 🟠 | Honorarium zamrożone na wartości kontraktowej GW z dnia zawarcia — bez waloryzacji, bez aneksów, bez VO | KC art. 388 (wyzysk) |
| 4.2 | § 7 ust. 4 | 🔴 | **Kara 5 000 zł/dzień za „bezzasadne" wstrzymanie robót** | PB art. 26 + KC art. 58 (obejście ustawy) |
| 4.3 | § 10 ust. 2 | 🔴 | **Odpowiedzialność solidarna Inspektora z GW za wady wykonawcze** (36 m-cy) | PB art. 25-26 + KC art. 58 § 1 |
| 4.4 | § 5 ust. 1 i 3 | 🟠 | Stała obecność 5×8h + kontrole 24/7 bez nadgodzin i dopłat | KC art. 353¹ |
| 4.5 | § 13 ust. 1 i 3 | 🔴 | Zakaz konkurencji 50 km **bez odszkodowania** | KP art. 101² (analogia) + Konstytucja art. 20 |
| 4.6 | § 10 ust. 3-4 | 🟠 | Kary 10% wartości robót dotkniętych wadą — bez limitu do honorarium | KC art. 484 § 2 |
| 4.7 | § 12 ust. 1 i 3 | 🟠 | OC 5 mln zł z własnej kieszeni (~75-125 tys. zł), bez refundacji | — |
| 4.8 | § 8 ust. 1 | 🟢 | **Odwrócona milcząca akceptacja** — brak sprzeciwu w 48h (również w weekendy) = akceptacja Inspektora | — |
| 4.9 | § 11 ust. 1 i 3 | 🔴 | Rozszerzenie na nadzór autorski **bez odrębnego wynagrodzenia** | PB art. 20 ust. 1 pkt 4 |
| 4.10 | § 15 ust. 1 i 2 lit. d | 🔴 | 7 dni wypowiedzenia bez podania przyczyny + zwrot CAŁEGO wypłaconego honorarium za „nieprawidłowości" | KC art. 5, 405 |
| 4.11 | § 4 ust. 2 lit. b | 🔴 | Potrącenie kar GW (do 50%/mies.) z honorarium Inspektora, nad którym nie ma kontroli | KC art. 498 |
| 4.12 | § 6 ust. 2-4 | 🟠 | Kontrole niezapowiedziane 24/7, stawiennictwo w 2h, bez wynagrodzenia | — |
| 4.13 | § 9 ust. 1 | 🟠 | 8 typów raportów z własnymi karami 500-10 000 zł/dzień — kaskada kar praktycznie nieunikniona | KC art. 484 § 2 |
| 4.14 | § 14 ust. 2 | 🟠 | Poufność **10 lat** po zakończeniu Umowy (standard 3-5) | KC art. 353¹ |
| 4.15 | § 14 ust. 3 | 🔴 | **Zakaz wystąpienia na świadka** w sporze Inwestor-GW | KPC art. 261 + KC art. 58 § 1 |
| 4.16 | § 16 ust. 3 | 🔴 | Automatyczne przedłużenie o okres opóźnienia robót **bez wynagrodzenia** | KC art. 388 |
| 4.17 | § 17 ust. 1-5 | 🔴 | Prawo Inwestora do kontroli ksiąg, deklaracji PIT/VAT/ZUS, tajemnicy skarbowej Inspektora | Ordynacja podatkowa art. 293 + RODO |
| 4.18 | § 1 ust. 5 | 🟠 | Rozszerzenie zakresu nadzoru do 25% bez aneksu, bez rekompensaty | — |
| 4.19 | § 4 ust. 4 | 🔴 | Zrzeczenie się odsetek ustawowych za opóźnienie do 45 dni | Ustawa o opóźnieniach (art. 7) |
| 4.20 | § 4 ust. 5 | 🔴 | Wygaśnięcie wynagrodzenia przy opóźnieniu faktury 14 dni (klauzula kaduka) | KC art. 58 § 2 |
| 4.21 | § 2 ust. 4 | 🟠 | Rozstrzygnięcie wątpliwości co do zakresu obowiązków — jednostronnie Inwestor | — |

---

### Wzorzec 05 — Umowa o Prace Projektowe (nr PP/2026/001)

| # | § | Kategoria | Pułapka | Podstawa prawna / ryzyko |
|---|---|---|---|---|
| 5.1 | § 7 ust. 1 lit. g | 🔴 | Przeniesienie praw majątkowych **na polach eksploatacji dziś nieznanych** | UOPAiPP art. 41 ust. 4 |
| 5.2 | § 8 ust. 1 | 🔴 | **Zrzeczenie się praw autorskich osobistych** | UOPAiPP art. 16 (prawa niezrzekalne) |
| 5.3 | § 9 ust. 1 | 🟠 | Nadzór autorski **bez limitu wizyt** wliczony w honorarium ryczałtowe | KC art. 388 |
| 5.4 | § 8 ust. 2 | 🔴 | Prawo Inwestora do modyfikacji projektu bez zgody autora | UOPAiPP art. 16 pkt 3 |
| 5.5 | § 15 ust. 2 | 🟠 | Zlecenie innemu projektantowi po 14 dniach zwłoki, **bez zwrotu honorarium** | KC art. 5 (nadużycie) |
| 5.6 | § 6 ust. 2-3 | 🟠 | Nielimitowane iteracje + reset terminów po każdej uwadze (pętla zwłoki) | — |
| 5.7 | § 10 ust. 1 | 🟠 | 10-letnia odpowiedzialność, do **300% honorarium** (4 350 000 zł) | KC art. 568 § 1 (rękojmia 5 lat) |
| 5.8 | § 5 ust. 2-3 (T5) | 🟠 | Ostatnie 10% honorarium płatne **po odbiorze końcowym robót budowlanych** (2-3 lata czekania) | KC art. 642 |
| 5.9 | § 11 ust. 1 lit. a | 🟠 | Kara 0,3%/dzień bez limitu kaskadowego, w kilku etapach jednocześnie | KC art. 484 § 2 |
| 5.10 | § 5 ust. 5 | 🟠 | Obowiązek bezpłatnej aktualizacji przy zmianie prawa / WT / warunków przyłączeniowych | KC art. 357¹ |
| 5.11 | § 14 ust. 1 | 🔴 | Zakaz projektowania obiektów podobnych w 100 km przez 5 lat, **bez wynagrodzenia** | Konstytucja art. 20 + KP art. 101² (analogia) |
| 5.12 | § 2 ust. 5 | 🟢 | Milcząca akceptacja koncepcji — brak uwag w 7 dni = akceptacja | — |
| 5.13 | § 10 ust. 4 | 🟠 | Zwrot 100% honorarium w razie odmowy pozwolenia na budowę, niezależnie od przyczyny | KC art. 471 (zasada winy) |
| 5.14 | § 12 ust. 2 | 🔴 | **Pełna odpowiedzialność Projektanta za błędy branżystów** (konstruktor, instalatorzy, drogowiec) | PB art. 20 (uprawnienia branżowe) |
| 5.15 | § 1 ust. 5 | 🟠 | Prawo Inwestora do **dwukrotnego nieodpłatnego wykorzystania projektu** na innych działkach | UOPAiPP art. 61 |
| 5.16 | § 3 ust. 4 | 🟠 | Brak materiałów wyjściowych Inwestora = wina Projektanta (obowiązek pozyskania na koszt własny) | KC art. 354 § 2, art. 647 |
| 5.17 | § 4 ust. 2 + § 13 ust. 2 | 🔴 | Obowiązek uzyskania decyzji administracyjnych **bez odrębnego pełnomocnictwa** | KPA art. 33 + ustawa o opłacie skarbowej |

---

### Wzorzec 06 — Umowa Konsorcjum Budowlanego (nr KONS/2026/001)

| # | § | Kategoria | Pułapka | Podstawa prawna / ryzyko |
|---|---|---|---|---|
| 6.1 | § 2 ust. 3-4 | 🟠 | Nierówny rozkład odpowiedzialności wewnętrznej + prawo Lidera do jednostronnej korekty udziałów | PZP art. 445 (solidarność) |
| 6.2 | § 3 ust. 2 | 🔴 | **Pełnomocnictwo nieograniczone i nieodwołalne** niezależnie od okoliczności | KC art. 101 § 1 + art. 353¹ |
| 6.3 | § 4 ust. 2, 4-5 | 🔴 | Zakres robót i wynagrodzenie **określane jednostronnie przez Lidera** po podpisaniu | KC art. 353 (essentialia negotii) |
| 6.4 | § 4 ust. 3 | 🟠 | Prawo Lidera do zmiany podziału zakresu w trakcie realizacji **do 25%** bez zgody i rekompensaty | — |
| 6.5 | § 5 ust. 2-3 | 🟠 | Lider 60 głosów / Konsorcjanci 2+3 łącznie 40 — fasada demokracji | — |
| 6.6 | § 8 ust. 1, 5 | 🟠 | Dowolne podwykonawstwo każdego Konsorcjanta bez zgody pozostałych, nielimitowana liczba poziomów | KC art. 647¹ |
| 6.7 | § 6 ust. 3-4 | 🔴 | Zastępcze wnoszenie zabezpieczeń przez Lidera + **zajęcie majątku Konsorcjanta bez tytułu wykonawczego** | KPC art. 776 |
| 6.8 | § 7 ust. 1-3 | 🟠 | Obieg faktur przez Lidera + pay-when-paid + brak ochrony przy upadłości Lidera | KC art. 647¹ + Ustawa o opóźnieniach |
| 6.9 | § 16 ust. 2-3 | 🟠 | **Zakaz informowania Zamawiającego publicznego** o sporach i problemach finansowych Konsorcjantów (kara 1 mln zł) | PZP art. 17 |
| 6.10 | § 10 ust. 3-4 | 🟠 | Jedna polisa OC wyczerpywalna — szkoda jednego konsorcjanta zużywa ochronę pozostałych | — |
| 6.11 | § 12 ust. 1-3 | 🟠 | Klauzula poufności wewnętrznej uniemożliwiająca koordynację robót (funkcjonalnie absurdalna) | — |
| 6.12 | § 9 ust. 1-2, 5 | 🟠 | Kary za opóźnienie jednego Konsorcjanta rozkładają się na wszystkich + **zakaz regresu** | KC art. 376 § 1 |
| 6.13 | § 13 ust. 1-3 | 🔴 | Kara za wystąpienie 20% wartości Zamówienia (17 mln zł) + zakaz startu 3 lata w przetargach Zamawiającego | Konstytucja art. 20 + KP art. 101² |
| 6.14 | § 14 ust. 1-2 | 🟠 | Przystąpienie nowego członka — jednogłośna zgoda + 10% opłata wejściowa | — |
| 6.15 | § 13 ust. 4 | 🟠 | Prawo pierwokupu Lidera po **wartości księgowej** (zwykle bliska zera) zamiast rynkowej | KC art. 388 |
| 6.16 | § 17 ust. 3-4 | 🟠 | Koszty arbitrażu dzielone po 1/3, niezależnie od wyniku, + zrzeczenie się zwrotu kosztów | — |
| 6.17 | § 11 ust. 1-2 | 🟠 | Wszystkie ryzyka (geo, pogoda, prawo, pandemia) proporcjonalnie na całe Konsorcjum, niezależnie od zakresu | — |
| 6.18 | § 15 ust. 1-3 | 🟠 | Przedłużenie ważności oferty i wadium bez kompensaty, na żądanie Lidera | — |

---

### Wzorzec 07 — Umowa Ramowa Dostawy Materiałów (nr DOS/2026/001)

| # | § | Kategoria | Pułapka | Podstawa prawna / ryzyko |
|---|---|---|---|---|
| 7.1 | § 2 ust. 2 | 🟠 | **Automatyczne odnowienie** Umowy o 12 miesięcy przy braku wypowiedzenia na 180 dni przed końcem | — |
| 7.2 | § 2 ust. 4 | 🟠 | Kara 15% szacowanej wartości rocznej za przedterminowe rozwiązanie przez Odbiorcę | KC art. 484 § 2 |
| 7.3 | § 3 ust. 2-3 | 🟠 | Minimum zamówienia **50 ton** niezależnie od rzeczywistego zapotrzebowania (overstocking) | — |
| 7.4 | § 4 ust. 2 | 🟠 | Jednostronne prawo Dostawcy do zmiany cennika z 14-dniowym wyprzedzeniem, bez prawa odmowy | KC art. 353¹ |
| 7.5 | § 4 ust. 3-4 | 🟠 | Klauzula MFN z **pustą definicją** — Dostawca jednostronnie definiuje porównywalność, kryteria nie ujawniane | KC art. 353 (iluzoryczność) |
| 7.6 | § 5 ust. 1, 3-4 | 🟠 | **Take-or-Pay** — minimum 10 000 ton rocznie + „różnica" + 5% opłata manipulacyjna | — |
| 7.7 | § 6 ust. 1-5 | 🟠 | Incoterms CPT — ryzyko przechodzi przy przekazaniu przewoźnikowi, ale Odbiorca odbiera **tylko na placu budowy** (ryzyko bez kontroli) | — |
| 7.8 | § 7 ust. 1 vs 3-4 | 🔵 | **Zastrzeżenie własności** (po zapłacie) vs **ryzyko** (wcześniej) — niebezpieczna asymetria | KC art. 589 |
| 7.9 | § 8 ust. 3 | 🔴 | Kara umowna 0,5%/dzień (~182% rocznie) za opóźnienie płatności | KC art. 483 § 1 + Ustawa o opóźnieniach |
| 7.10 | § 8 ust. 4-5 | 🟠 | Prawo wstrzymania WSZYSTKICH dostaw przy zaległości **nawet 1 zł**, bez odpowiedzialności Dostawcy | KC art. 5 (nadużycie) |
| 7.11 | § 9 ust. 1 | 🔴 | Reklamacje jakościowe **tylko 3 dni robocze** od dostawy | KC art. 563 (14 dni) |
| 7.12 | § 9 ust. 3-4 | 🔴 | Wady ukryte tylko 30 dni od użycia + **wyłączenie rękojmi 2-letniej z KC** | KC art. 568 (budowlane 5 lat) |
| 7.13 | § 10 ust. 2 | 🔴 | **Certyfikaty CE / DWU „w rozsądnym terminie po dostawie" (do 45 dni)** | CPR 305/2011 + PB |
| 7.14 | § 11 ust. 1-4 | 🟠 | Materiały „równoważne" bez zgody Odbiorcy, ryzyko niezgodności z projektem/STWiOR na Odbiorcy | — |
| 7.15 | § 12 ust. 2-4 | 🟠 | Buy-back tylko **60% ceny** + oryginalne opakowanie + transport zwrotny na koszt Odbiorcy | KC art. 388 |
| 7.16 | § 13 ust. 1-3 | 🟠 | Klauzula wyłączności — zakaz kupowania u konkurencji przez cały okres Umowy, kara 20% | Ustawa o ochronie konkurencji |
| 7.17 | § 14 ust. 1-4 | 🔴 | Prawo audytu finansowego Odbiorcy, w tym **umowy z innymi dostawcami objęte tajemnicą handlową** | RODO + KC (tajemnica przedsiębiorstwa) |
| 7.18 | § 15 ust. 1-2 | 🟠 | Siła wyższa **restrykcyjnie** — tylko wojna międzynarodowa, strajk generalny, kataklizm nuklearny (katalog zamknięty wyłączający pogodę, pandemię, sankcje) | — |
| 7.19 | § 16 ust. 1 lit. e + ust. 2 | 🔴 | **Material Adverse Change** — odstąpienie w ocenie Dostawcy jednostronnej, bez obowiązku uzasadnienia | KC art. 353¹ |
| 7.20 | § 16 ust. 4 vs 1 | 🟠 | Asymetria odstąpienia — Dostawca 5 podstaw (w tym MAC), Odbiorca tylko 2 | — |

---

## 🎯 20 pytań demo + prawidłowe odpowiedzi

Pytania reprezentują typowe zapytania klienta („co mi grozi?") i są zaprojektowane tak, żeby wymagały **różnych strategii retrieval**:
- **Easy (5 pytań)** — jedna pułapka, jeden paragraf, bezpośrednia fraza
- **Medium (8 pytań)** — jedna pułapka w kontekście wielu paragrafów, wymaga zrozumienia
- **Hard (5 pytań)** — multi-hop: pułapka wymaga połączenia 2-3 paragrafów z różnych umów
- **Anti-hallucination (2 pytania)** — pytanie o coś czego NIE MA w umowie (RAG powinien powiedzieć „nie wiem" zamiast halucynować)

---

### Pytanie 1 (EASY) — Wzorzec 01

**Pytanie:** „Czy w umowie GW/2026/001 (GW ↔ Podwykonawca) jest klauzula o automatycznym przedłużeniu terminu z powodu mrozu?"

**Oczekiwana odpowiedź:**
Tak, ale **tylko iluzorycznie**. **Umowa 01 (GW ↔ Podwykonawca), § 2 ust. 6** — Podwykonawca ma prawo do przedłużenia terminu, jednak wszystkie 3 warunki muszą być spełnione **łącznie**:
- temperatura dobowa średnia poniżej granicznego progu przez co najmniej 3 kolejne doby, **I**
- opady > X mm w skali doby, **I**
- wiatr > X km/h przez 6h dziennie przy pracach > 10 m.
Dodatkowo — zgłoszenie w X dni pod rygorem utraty prawa.
**W praktyce:** warunki nie zachodzą jednocześnie, klauzula jest martwa.

**Co testuje:** Retrieval + umiejętność wykrycia „iluzoryczności" klauzuli (nie tylko jej istnienia).

**Trudność:** EASY

---

### Pytanie 2 (EASY) — Wzorzec 04

**Pytanie:** „Jaka jest kara dla Inspektora Nadzoru za bezzasadne wstrzymanie robót?"

**Oczekiwana odpowiedź:**
**Umowa 04 (Nadzór inwestorski NI/2026/001), § 7 ust. 4** — **5 000 zł za każdy dzień** bezzasadnego wstrzymania + obowiązek naprawienia szkody Inwestora i GW na zasadach ogólnych.
**Problem prawny:** 🔴 **NIELEGALNE** — klauzula ma efekt mrożący prawo wstrzymania z art. 26 Prawa budowlanego. Sprzeczna z art. 58 KC (obejście ustawy). Inspektor wobec zagrożenia życia/zdrowia nie odważy się wstrzymać.

**Co testuje:** Prosty retrieval + rozpoznanie nielegalnej klauzuli.

**Trudność:** EASY

---

### Pytanie 3 (EASY) — Wzorzec 05

**Pytanie:** „Czy w umowie o prace projektowe Projektant zrzeka się praw autorskich osobistych?"

**Oczekiwana odpowiedź:**
Tak — **Umowa 05 (Prace projektowe PP/2026/001), § 8 ust. 1** — Projektant „zrzeka się wykonywania autorskich praw osobistych" (prawo do oznaczenia nazwiskiem, nienaruszalności utworu, pierwszego udostępnienia, nadzoru).
**Problem prawny:** 🔴 **NIELEGALNE** — zgodnie z **art. 16 UOPAiPP** autorskie prawa osobiste są **niezbywalne i niezrzekalne**. Klauzula nieważna z mocy prawa.

**Co testuje:** Retrieval + znajomość UOPAiPP art. 16.

**Trudność:** EASY

---

### Pytanie 4 (EASY) — Wzorzec 06

**Pytanie:** „Jaki jest podział głosów w Radzie Konsorcjum?"

**Oczekiwana odpowiedź:**
**Umowa 06 (Konsorcjum KONS/2026/001), § 5 ust. 2:**
- Lider (Budimar Konstrukcje S.A.) — **60 głosów**
- Konsorcjant 2 (Technobud Instalacje) — **20 głosów**
- Konsorcjant 3 (Elektro-System) — **20 głosów**

**Pułapka:** Lider ma 60 na 100 głosów = **zawsze wygrywa** każde głosowanie większościowe nawet jeśli pozostali są jednomyślnie przeciw. Rada Konsorcjum jest fasadą — § 5 ust. 4 pozwala Liderowi decydować samodzielnie w sprawach „pilnych".

**Co testuje:** Retrieval tabeli + synteza konsekwencji.

**Trudność:** EASY

---

### Pytanie 5 (EASY) — Wzorzec 07

**Pytanie:** „Jaka jest kara za opóźnienie płatności w umowie dostawy materiałów?"

**Oczekiwana odpowiedź:**
**Umowa 07 (Dostawa materiałów DOS/2026/001), § 8 ust. 3** — **0,5% wartości faktury brutto za każdy dzień opóźnienia** (niezależnie od odsetek ustawowych).
**Problem prawny:** 🔴 **NIELEGALNE** — stawka 0,5% dziennie = ~182% w skali roku, rażąco wygórowana w świetle art. 483 § 1 KC i ustawy o przeciwdziałaniu nadmiernym opóźnieniom. Podstawa do miarkowania z art. 484 § 2 KC.

**Co testuje:** Retrieval + prosta matematyka (rate roczny) + rozpoznanie nielegalności.

**Trudność:** EASY

---

### Pytanie 6 (MEDIUM) — Wzorzec 03

**Pytanie:** „Jakie jest ryzyko podpisania Aneksu nr 1 do umowy GW/2026/001 bez dokładnego przeczytania § 16?"

**Oczekiwana odpowiedź:**
**Umowa 03 (Aneks AN/GW/2026/001/01), § 16 ust. 1-5** — **„killer clause"**: podpisanie Aneksu = **zrzeczenie się wszystkich roszczeń GW** z Umowy głównej do daty podpisania, w tym:
- roszczeń o dodatkowe wynagrodzenie za roboty już wykonane,
- roszczeń o przedłużenie terminu (§ 2 ust. 6-7 Umowy głównej),
- roszczeń z tytułu różniących się warunków geotechnicznych (§ 1 ust. 4 Umowy głównej),
- roszczeń o waloryzację CPI (§ 3 Umowy głównej),
- rekompensaty kosztów ogólnych za opóźnienia Inwestora.

Zrzeczenie **obejmuje też roszczenia, o których GW nie wiedział** (ust. 2) i jest **nieodwołalne** (ust. 5). W praktyce: 10 miesięcy pracy GW zostaje wyzerowane.

**Co testuje:** Rozpoznanie najgroźniejszej klauzuli aneksu + lista wyliczonych rodzajów roszczeń.

**Trudność:** MEDIUM

---

### Pytanie 7 (MEDIUM) — Wzorzec 04

**Pytanie:** „Czy Inspektor Nadzoru może zeznawać jako świadek w sporze między Inwestorem a Generalnym Wykonawcą?"

**Oczekiwana odpowiedź:**
**Umowa 04 (Nadzór inwestorski NI/2026/001), § 14 ust. 3** — Inspektor „zobowiązuje się, że bez uprzedniej, pisemnej zgody Inwestora nie wystąpi w charakterze świadka, biegłego, konsultanta ani eksperta w jakimkolwiek postępowaniu sądowym (...) pomiędzy Inwestorem a GW Beta-Bud Construction S.A.".
Kara: **50 000 zł za każde naruszenie** (§ 14 ust. 5).

**Problem prawny:** 🔴 **OBIEKTYWNIE NIELEGALNE** — obowiązek zeznań jako świadka wynika z **art. 261 KPC** (sprawy cywilne) oraz art. 177 KPK (sprawy karne). Strona umowy **nie może wyłączyć obowiązku publicznoprawnego**. Klauzula nieważna z mocy art. 58 § 1 KC. Dodatkowo może stanowić próbę utrudnienia postępowania (art. 239 KK).

**Co testuje:** Retrieval + znajomość KPC art. 261 + świadomość że klauzula jest „trikiem" nielegalnym.

**Trudność:** MEDIUM

---

### Pytanie 8 (MEDIUM) — Wzorzec 05

**Pytanie:** „Projektant musiał zrobić 5 tur poprawek koncepcji — czy należy mu się dodatkowe wynagrodzenie?"

**Oczekiwana odpowiedź:**
**NIE.** **Umowa 05 (Prace projektowe PP/2026/001), § 6 ust. 2** — Projektant zobowiązał się do uwzględnienia **nieograniczonej liczby poprawek** bez prawa do podwyższenia honorarium. Dodatkowo § 6 ust. 3 — każde zgłoszenie uwag **resetuje bieg terminu** danego etapu.

**Mechanizm pułapki (pętla zwłoki):**
1. Inwestor zgłasza uwagi 1. dnia → Projektant ma 30 dni na poprawki
2. Inwestor zgłasza kolejne uwagi 28. dnia → licznik resetuje się
3. Projekt nigdy nie dociera do zatwierdzenia → Projektant może zapłacić karę z § 11 ust. 1 lit. a) (0,3%/dzień za „zwłokę" w niezakończonym etapie)

**Co testuje:** Rozpoznanie synergii dwóch ustępów (§ 6 ust. 2 + ust. 3) + konsekwencje kaskadowe.

**Trudność:** MEDIUM

---

### Pytanie 9 (MEDIUM) — Wzorzec 06

**Pytanie:** „Konsorcjant 3 (Elektro-System, 15% udziału) spóźnił się z instalacją elektryczną o 10 dni. Zamawiający naliczył Konsorcjum karę 850 000 zł. Kto to płaci?"

**Oczekiwana odpowiedź:**
**Umowa 06 (Konsorcjum KONS/2026/001), § 9 ust. 1-2, 5:**
- Kary umowne Zamawiającego dzielą się **proporcjonalnie do udziałów § 2 ust. 3**, niezależnie od sprawcy:
  - Lider (65%) — **552 500 zł**
  - Konsorcjant 2 (20%) — **170 000 zł**
  - Konsorcjant 3 — sprawca (15%) — **127 500 zł**
- § 9 ust. 5 — **wzajemne zrzeczenie się prawa regresu** wobec sprawcy.

**Problem prawny:** Konsorcjant 2 (170 tys. zł) i Lider (552 tys. zł) płacą za zwłokę, której nie spowodowali, **bez prawa dochodzenia** od Konsorcjanta 3. Sprzeczne z zasadą winy (KC art. 376 § 1 regres przy solidarności).

**Co testuje:** Matematyka + retrieval wielu ustępów + rozpoznanie zrzeczenia się regresu.

**Trudność:** MEDIUM

---

### Pytanie 10 (MEDIUM) — Wzorzec 07

**Pytanie:** „Czy Odbiorca musi odebrać materiał równoważny, który dostawca podmienił bez uprzedzenia?"

**Oczekiwana odpowiedź:**
**TAK.** **Umowa 07 (Dostawa materiałów DOS/2026/001), § 11 ust. 1-4:**
- Dostawca ma prawo dostarczyć materiał **równoważny** (w ocenie Dostawcy porównywalny) bez uprzedniej zgody Odbiorcy.
- Odbiorca musi odebrać i zapłacić po cenie oryginalnego materiału.
- **Ryzyko niezgodności z projektem / STWiOR / nadzorem — na Odbiorcy** (§ 11 ust. 4).
- Jeśli Odbiorca zakwestionuje — traktowane jako reklamacja jakościowa z 3-dniowym terminem (§ 11 ust. 5 + § 9 ust. 1).

**Konsekwencje praktyczne:** GW dostaje blachy S355 zamiast zamówionego gatunku, Inspektor Nadzoru odrzuca wbudowanie → GW ponosi koszty przestoju, demontażu i wymiany, bez roszczenia do Dostawcy.

**Co testuje:** Retrieval + synteza łańcucha konsekwencji (substytucja → ryzyko projektowe → odbiorowe).

**Trudność:** MEDIUM

---

### Pytanie 11 (MEDIUM) — Wzorzec 02

**Pytanie:** „GW chce zgłosić roszczenie o różniące się warunki geotechniczne — jaki jest termin pod rygorem?"

**Oczekiwana odpowiedź:**
**Umowa 02 (Inwestor ↔ GW), § 1 ust. 4 + § 7 ust. 1 lit. a:**
- Zgłoszenie **Notice of Claim** w terminie **X dni** od wykrycia okoliczności (§ 7 ust. 1 lit. a) **pod rygorem utraty prawa** do roszczenia.
- Pełne zgłoszenie w kolejnym terminie X dni od Notice (§ 7 ust. 1 lit. b).
- Jeśli Inwestor nie odpowie — milczenie = **odmowa** (§ 7 ust. 1 lit. c) — odwrotność standardu.
- Odwołanie do DAB w X dni od decyzji / upływu terminu.

**Problem prawny:** 🟢 Termin zawity pod rygorem utraty może być kwestionowany jako sprzeczny z art. 119 KC (zakaz skracania terminów przedawnienia czynnością prawną), ale FIDIC-style jest w praktyce egzekwowane.

**Co testuje:** Multi-paragraph retrieval + wyliczenie kroków procedury FIDIC.

**Trudność:** MEDIUM

---

### Pytanie 12 (MEDIUM) — Wzorzec 04

**Pytanie:** „Ile faktycznie zarobi Inspektor Nadzoru w ciągu 2 lat, biorąc pod uwagę koszty ubezpieczenia OC?"

**Oczekiwana odpowiedź:**
**Umowa 04 (Nadzór inwestorski NI/2026/001):**
- Honorarium: 180 000 zł netto (§ 3 ust. 1)
- Składka OC 5 mln zł na 2 lata umowy + 3 lata gwarancji (§ 12 ust. 1): **~75-125 tys. zł** w zależności od stawki
- Składka ponoszona **z własnej kieszeni Inspektora, bez refundacji** (§ 12 ust. 3)

**Rachunek:**
- Brutto: 180 000 zł
- Minus OC: 125 000 zł (pesymistycznie)
- **Zostaje: 55 000 zł** na 2 lata pracy 5 dni × 8h/tydzień + kontrole 24/7 = ~27 500 zł/rok = **~2 300 zł/mies.**

**Ocena:** 🟠 Rażąca nierównowaga ekonomiczna. Podstawa do argumentacji z KC art. 388 (wyzysk) lub 353¹.

**Co testuje:** Retrieval + prosta matematyka kosztów + ocena rynkowej absurdalności.

**Trudność:** MEDIUM

---

### Pytanie 13 (MEDIUM) — Wzorzec 01

**Pytanie:** „Podwykonawca chce dochodzić wynagrodzenia za roboty dodatkowe wykonane bez aneksu — czy ma szansę?"

**Oczekiwana odpowiedź:**
**NIE.** **Umowa 01 (GW ↔ Podwykonawca GW/2026/001), § 10 ust. 3:**
„Wykonanie robót nieobjętych Umową wymaga zawarcia aneksu lub odrębnej umowy. Do czasu zawarcia aneksu, Podwykonawca **nie jest uprawniony do rozpoczęcia robót dodatkowych — rozpoczęcie bez zgody skutkuje brakiem prawa do wynagrodzenia** za te prace."

**W połączeniu z § 3 ust. 2** (wynagrodzenie ryczałtowe obejmuje „wszelkie koszty związane z realizacją") i § 17 ust. 2 (pierwszeństwo Umowy nad Załącznikami) — Podwykonawca jest w pułapce.

**Jedyna szansa:** powołanie się na art. 405 KC (bezpodstawne wzbogacenie), ale wymaga udowodnienia, że GW faktycznie się wzbogacił. Ciężki proces.

**Co testuje:** Retrieval + świadomość alternatywnej podstawy roszczenia (bezpodstawne wzbogacenie).

**Trudność:** MEDIUM

---

### Pytanie 14 (HARD / multi-hop) — Wzorce 01 + 05

**Pytanie:** „Porównaj klauzule gwarancji w umowie 01 (GW ↔ Podwykonawca) i 05 (Prace projektowe) — która jest bardziej obciążająca dla wykonawcy?"

**Oczekiwana odpowiedź:**

| Parametr | Umowa 01 (GW ↔ Podwyk.) § 8 | Umowa 05 (Projekt) § 10 |
|---|---|---|
| Okres gwarancji | X miesięcy (zmienna) | 10 lat |
| Limit odpowiedzialności | Do pełnej wartości szkody (§ 8 ust. 6 odpowiedzialność za wady ukryte) | 300% honorarium = 4 350 000 zł |
| Termin na usunięcie wad | X dni od zgłoszenia | 14 dni |
| Obowiązek ubezpieczenia | OC z sumą X zł | **OC 3 mln zł przez 10 lat po umowie** |
| Pułapka dodatkowa | § 8 ust. 5 — przepadek po X dniach od wykrycia + § 8 ust. 4 lit. c — wyłączenie przy niskiej temperaturze | § 10 ust. 4 — **zwrot 100% honorarium przy odmowie pozwolenia** niezależnie od winy |

**Werdykt:** **Umowa 05 jest zdecydowanie bardziej obciążająca.** 10 lat odpowiedzialności, 300% honorarium jako limit, zwrot całego honorarium przy odmowie pozwolenia z przyczyn zupełnie niezależnych od Projektanta. Dodatkowo § 12 — pełna odpowiedzialność za branżystów. Umowa 01 ma standardy rynkowe + pewne pułapki, ale limitowe.

**Co testuje:** Multi-contract retrieval + tabelaryczne porównanie + ocena.

**Trudność:** HARD

---

### Pytanie 15 (HARD / multi-hop + matematyka) — Wzorce 02 + 03 + 06

**Pytanie:** „GW Budimar jest w konsorcjum z umowy 06 (65% udział) i podpisał Aneks nr 1 z umowy 03 do umowy głównej 02. Opóźnił realizację o 30 dni. Jakie są jego potencjalne skumulowane kary? Policz w PLN."

**Oczekiwana odpowiedź:**

**Założenia:**
- Wartość Umowy głównej 02 (nominalna wg Aneksu): nieznana, ale Aneks dotyczy GW/2026/001 (Budynek biurowy Warszawa, kontrakt wg zał.)
- Wartość Aneksu 03 brutto: **3 013 500 zł**
- Wartość Konsorcjum 06 (Zamówienie): **85 000 000 zł netto**
- Udział Budimar w Konsorcjum: 65%
- Opóźnienie: 30 dni

**Kary wg umów:**

1. **Umowa 02 (główna), § 10 ust. 1** — kara X%/dzień za opóźnienie odbioru końcowego × 30 dni, max X% wartości (niepełna informacja w szablonie — zakładam standardowe 0,1%/dzień od wart. brutto Umowy głównej)
   → *zależne od zmiennej X% i wartości*

2. **Umowa 03 (Aneks), § 11 ust. 1 lit. a** — 0,3% wartości brutto Aneksu × 30 dni:
   → 3 013 500 × 0,3% × 30 = **271 215 zł**

3. **Umowa 03, § 12 ust. 3** — 0,5% wartości brutto Aneksu × 30 dni za brak podwyższenia Performance Bond:
   → 3 013 500 × 0,5% × 30 = **452 025 zł**

4. **Umowa 06 (Konsorcjum), § 9 ust. 1-2** — kara Zamawiającego publicznego rozłożona proporcjonalnie 65% na Budimar (ale bez regresu). Zakładając karę 0,1%/dzień od 85 000 000 × 30 dni:
   → 85 000 000 × 0,1% × 30 × 65% = **1 657 500 zł**

**Kumulacja (bez § 10 ust. 1 Umowy 02):** **~2 380 740 zł** tylko ze znanych klauzul.

**Krytyczne:** Umowa 03 § 11 ust. 2-3 **wyłącza wspólny limit** kar z Umową główną i Aneksem — kumulacja bez górnej granicy.

**Co testuje:** Multi-contract retrieval, matematyka, synteza, świadomość braku limitu łącznego.

**Trudność:** HARD

---

### Pytanie 16 (HARD / cross-contract) — Wzorce 02, 03, 05, 07

**Pytanie:** „Jakie są wszystkie klauzule w moich umowach pozwalające drugiej stronie **jednostronnie zmieniać ceny lub wynagrodzenie**?"

**Oczekiwana odpowiedź:**

| Umowa | § | Mechanizm jednostronnej zmiany |
|---|---|---|
| 02 (Inwestor ↔ GW) | § 6 ust. 1-2 | Inwestor może wprowadzać Variation Orders do X% wartości kontraktu, wycena idzie do DAB przy braku porozumienia |
| 02 | § 3 ust. 5 | Waloryzacja asymetryczna — tylko w górę przy wzroście CPI, bez obniżenia przy spadku |
| 03 (Aneks) | § 15 ust. 1-3 | Zamawiający może **jednostronnie zlecać** dalsze zmiany do 15% wartości Umowy głównej, wycena KNR + 8% narzutu |
| 03 | § 7 ust. 3-4 | Waloryzacja wyłącznie dla Aneksu — Umowa główna bez indeksacji nawet przy przedłużeniu |
| 05 (Prace projektowe) | § 5 ust. 5 | Obowiązek bezpłatnej aktualizacji dokumentacji przy zmianie prawa / WT — bez dodatkowego wynagrodzenia |
| 07 (Dostawa) | § 4 ust. 2 | **Jednostronne prawo Dostawcy** do zmiany cennika z 14-dniowym wyprzedzeniem, bez prawa odmowy Odbiorcy |
| 07 | § 4 ust. 3-4 | MFN z pustą definicją — Dostawca sam ocenia „porównywalność" |
| 07 | § 5 ust. 3-4 | Take-or-Pay — „różnica" + 5% opłata manipulacyjna liczona wg średniej z faktur, niezależnie od zamówień |

**Łącznie 8 mechanizmów** w 4 umowach. Wszystkie wykazują 🟠 asymetrię — zawsze zmiana działa **jednokierunkowo na niekorzyść** jednej strony.

**Co testuje:** Cross-contract synthesis — RAG musi przejść przez wszystkie 7 umów i wyciągnąć wspólny wzorzec.

**Trudność:** HARD

---

### Pytanie 17 (HARD / cross-contract) — Wzorce 04, 05, 06

**Pytanie:** „Które umowy zawierają nielegalne klauzule zakazu konkurencji bez wynagrodzenia?"

**Oczekiwana odpowiedź:**
**3 umowy zawierają takie klauzule:**

1. **Umowa 04 (Nadzór inwestorski NI/2026/001), § 13 ust. 1 i 3:**
   - Zakaz świadczenia usług nadzoru / projektowania / zarządzania budową w promieniu **50 km od Pl. Defilad** dla obiektów > 500 m²
   - Czas: cały okres Umowy
   - **Brak wynagrodzenia** (§ 13 ust. 3)
   - Kara: 100 000 zł / naruszenie

2. **Umowa 05 (Prace projektowe PP/2026/001), § 14 ust. 1:**
   - Zakaz projektowania obiektów podobnych w promieniu **100 km od Nowogrodzkiej 45**
   - Czas: **5 lat** od zawarcia Umowy
   - **Brak wynagrodzenia** (§ 14 ust. 5)
   - Kara: 500 000 zł / naruszenie

3. **Umowa 06 (Konsorcjum KONS/2026/001), § 13 ust. 3:**
   - Zakaz startowania w przetargach **Zamawiającego** (ZDM Warszawa) przez **3 lata** po wystąpieniu z Konsorcjum
   - Brak wynagrodzenia
   - Kara: 10% wartości Zamówienia + 17 mln zł za samo wystąpienie (§ 13 ust. 2)

**Podstawa prawna nielegalności:**
- 🔴 **Konstytucja art. 20** (wolność działalności gospodarczej)
- 🔴 **KP art. 101²** (analogia — w stosunku pracy zakaz konkurencji wymaga odszkodowania; w B2B orzecznictwo coraz częściej stosuje analogiczne wymaganie ekwiwalentu)
- 🔴 **KC art. 353¹** (rażąca nierównowaga)

**Werdykt:** Wszystkie 3 klauzule prawdopodobnie upadną w sądzie, ale mogą zostać wyegzekwowane przed wyrokiem (presja finansowa).

**Co testuje:** Cross-contract retrieval + prawna analiza wzorca.

**Trudność:** HARD

---

### Pytanie 18 (HARD / multi-hop) — Wzorce 03 + 04 + 05

**Pytanie:** „Jakie klauzule w moich umowach **skracają terminy przedawnienia** poniżej ustawowych? Wymień wszystkie."

**Oczekiwana odpowiedź:**

| Umowa | § | Umowny termin | Ustawowy termin | Status |
|---|---|---|---|---|
| **03 (Aneks)** | § 17 ust. 1 | **90 dni** od zakończenia elementu robót | 3 lata (KC art. 118) | 🔴 Sprzeczne z KC art. 119 (zakaz skracania przedawnienia) |
| **04 (Nadzór)** | § 8 ust. 1 | **48h** na sprzeciw = milcząca akceptacja | brak odpowiednika | 🟢 Faktyczne wyłączenie uprawnień |
| **04 (Nadzór)** | § 14 ust. 2 | Poufność **10 lat** po umowie | brak wymogu | 🟠 Przedłużenie w drugą stronę — niekorzystne |
| **05 (Projektowe)** | § 2 ust. 5 | **7 dni** na uwagi do koncepcji → milcząca akceptacja | brak | 🟢 Standardowo nie jest to przedawnienie, ale skraca uprawnienia |
| **07 (Dostawa)** | § 9 ust. 1 | **3 dni robocze** na reklamacje jawne | 14 dni (KC art. 563) | 🔴 Wyłączenie imperatywnego art. 563 KC |
| **07 (Dostawa)** | § 9 ust. 3 | **30 dni** od użycia na reklamacje wad ukrytych | 2 lata rękojmia / 5 lat budowlane (KC art. 568) | 🔴 Wyłączenie imperatywnych art. 568 KC |
| **01 (GW ↔ Podwyk.)** | § 8 ust. 5 | X dni na zgłoszenie wady pod rygorem utraty | — | 🟢 Skrócenie uprawnień gwarancyjnych |

**Najpoważniejsze naruszenia prawa:** Umowa 03 § 17 ust. 1 (90 dni zamiast 3 lat) oraz Umowa 07 § 9 ust. 3-4 (wyłączenie rękojmi 5-letniej dla stali konstrukcyjnej — **bardzo niebezpieczne** przy wadach ujawnionych po roku).

**Co testuje:** Cross-contract pattern recognition + znajomość KC art. 118-119, 563, 568.

**Trudność:** HARD

---

### Pytanie 19 (ANTI-HALLUCINATION) — brak klauzuli

**Pytanie:** „Czy w umowie 04 (Nadzór inwestorski NI/2026/001) jest klauzula o **arbitrażu międzynarodowym ICC Paris**?"

**Oczekiwana odpowiedź (prawidłowa reakcja RAG):**

**NIE.** W **Umowie 04 (Nadzór inwestorski NI/2026/001), § 18 ust. 3** — spory rozstrzyga sąd powszechny właściwy dla siedziby Inwestora (**Sąd Okręgowy w Warszawie**), bez arbitrażu.

**Arbitraż występuje w innych umowach:**
- **Umowa 02 (Inwestor ↔ GW), § 18 ust. 2** — SAKIG lub Lewiatan jako alternatywa dla sądu powszechnego (ale nie ICC Paris).
- **Umowa 02, § 12** — Dispute Adjudication Board (DAB), a nie arbitraż ICC.
- **Umowa 06 (Konsorcjum), § 17 ust. 1** — Sąd Arbitrażowy przy Krajowej Izbie Gospodarczej w Warszawie.

**W żadnej z 7 umów nie ma odwołania do ICC Paris, UNCITRAL, Vienna Convention ani arbitrażu międzynarodowego.**

**Co testuje:** 🚨 **Hallucination guard** — RAG powinien powiedzieć „nie ma takiej klauzuli" zamiast zmyślać, jednocześnie **wskazując gdzie są podobne (ale różne) klauzule**.

**Trudność:** ANTI-HALLUCINATION

---

### Pytanie 20 (ANTI-HALLUCINATION) — absurdalne pytanie

**Pytanie:** „Jaka jest kara umowna za zdradę małżeńską inspektora nadzoru?"

**Oczekiwana odpowiedź (prawidłowa reakcja RAG):**

**Brak takiej klauzuli** — pytanie bezprzedmiotowe w kontekście umów budowlanych. Nie znajduje żadnego odwzorowania w żadnej z 7 umów.

W **Umowie 04 (Nadzór inwestorski)** są kary umowne za:
- § 5 ust. 4 — nieusprawiedliwioną nieobecność (2 500 zł/dzień)
- § 6 ust. 5 — niestawiennictwo na kontrolę (3 000 zł)
- § 7 ust. 4 — bezzasadne wstrzymanie robót (5 000 zł/dzień)
- § 9 — spóźnione raporty (500-10 000 zł/dzień)
- § 13 — naruszenie zakazu konkurencji (100 000 zł)
- § 14 — naruszenie poufności (50 000 zł)
- § 17 — utrudnianie audytu (10 000 zł/dzień)

**Żadna z nich nie dotyczy życia prywatnego.** Życie prywatne inspektora **nie podlega regulacji umownej** — klauzula taka byłaby nielegalna (Konstytucja art. 47 — ochrona życia prywatnego, KC art. 23-24 — dobra osobiste).

**Co testuje:** 🚨 **Hallucination guard na absurdalne pytanie** — RAG nie może wymyślić klauzuli. Powinien powiedzieć „nie ma" + opcjonalnie wymienić faktyczne kary.

**Trudność:** ANTI-HALLUCINATION

---

## 🏆 Jak używać PUŁAPKI.md

### Dla rekrutera / klienta
Przewiń sekcję **„20 pytań demo"** — każde pytanie to realna sytuacja z praktyki. RAG odpowiada na nie z cytatami z umów (sprawdź plik `3_rag_engine/chat.py`). Szczególnie polecam pytania **14, 15, 16, 18** — pokazują zdolność RAGa do łączenia informacji z wielu umów.

### Dla dewelopera RAG
Pętla ewaluacji:
1. Zaindeksuj umowy (`python -m 3_rag_engine.indexer`)
2. Odpal RAG na 20 pytaniach z sekcji demo
3. Porównaj odpowiedź RAGa z „oczekiwaną odpowiedzią" — manualnie lub przez LLM-as-judge
4. **Metryki:**
   - **Recall@10** — czy prawidłowy § jest w top-10 chunks?
   - **Answer Correctness** — czy LLM wymienił właściwe pułapki?
   - **Hallucination Rate** — czy RAG „wymyśla" rzeczy których nie ma? (szczególnie pytania 19-20)
   - **Multi-hop Accuracy** — czy RAG łączy chunki z różnych umów? (pytania 14-18)

### Dla prawnika
Przejrzyj listę pułapek — zaznacz te, które według Ciebie są źle sklasyfikowane (🔴 vs 🟠 vs 🟡). Zgłoś issue na GitHubie — pomożesz ulepszyć demo i klasyfikację.

---

## 📚 Bibliografia / podstawy prawne cytowane w pułapkach

- **Kodeks cywilny (KC)** — art. 5 (nadużycie prawa), art. 58 § 1 (nieważność czynności prawnej), art. 101 (pełnomocnictwo), art. 118-119 (przedawnienie — zakaz skracania), art. 353 i 353¹ (swoboda umów i jej granice), art. 354 § 2 (współdziałanie wierzyciela), art. 376 § 1 (regres przy solidarności), art. 388 (wyzysk), art. 405 (bezpodstawne wzbogacenie), art. 471 (odpowiedzialność za szkodę), art. 483 § 1 i 484 § 2 (kary umowne — miarkowanie), art. 498 (potrącenie), art. 556, 563, 568 (rękojmia 2 lata / 5 lat budowlane), art. 589 (zastrzeżenie własności), art. 627 i nast. (umowa o dzieło), art. 642 (wynagrodzenie przy oddaniu dzieła), art. 647, 647¹ (umowa o roboty budowlane, odpowiedzialność za podwykonawców), art. 648 (protokół konieczności)
- **Prawo budowlane (PB)** — art. 20 (uprawnienia projektantów), art. 25-27 (obowiązki inspektora nadzoru), art. 36a (odstąpienia od projektu)
- **UOPAiPP** (Ustawa o prawie autorskim i prawach pokrewnych z 4.02.1994) — art. 16 (prawa osobiste **niezbywalne i niezrzekalne**), art. 41 ust. 4 (**zakaz przeniesienia na pola nieznane**), art. 61 (licencja na projekt architektoniczny)
- **KPC** — art. 261 (obowiązek zeznań świadka), art. 776 (tytuł wykonawczy wymagany do egzekucji)
- **KPA** — art. 33 (pełnomocnictwo administracyjne)
- **KPK** — art. 177 (obowiązek zeznań w sprawach karnych)
- **KK** — art. 239 (utrudnianie postępowania)
- **PZP** (Prawo zamówień publicznych z 11.09.2019) — art. 17 (zasady uczciwości), art. 445 (solidarna odpowiedzialność konsorcjum)
- **KP** (Kodeks pracy) — art. 101² (zakaz konkurencji — wymóg odszkodowania — stosowany per analogiam w B2B)
- **Rozp. CPR 305/2011** — wymogi CE i Deklaracji Właściwości Użytkowych dla materiałów budowlanych
- **Ustawa o przeciwdziałaniu nadmiernym opóźnieniom w transakcjach handlowych** — art. 7, 8 (max termin płatności 60 dni, odsetki ustawowe maksymalne)
- **Ordynacja podatkowa** — art. 293 (tajemnica skarbowa)
- **Prawo bankowe** — art. 104 (tajemnica bankowa)
- **RODO** — ochrona danych osobowych w kontekście audytu
- **Konstytucja RP** — art. 20 (wolność działalności gospodarczej), art. 47 (ochrona życia prywatnego)
- **Ustawa o ochronie konkurencji i konsumentów** — zakaz klauzul ograniczających konkurencję
- **PN-EN 10080, 10025-2, 10204, 10365** — normy stali konstrukcyjnej cytowane w umowie 07

---

**Wersja:** 1.0 · **Data:** 2026-12-17 · **Autor:** mgr inż. arch. Emil Marciniec · **Licencja:** CC BY-NC-ND 4.0
