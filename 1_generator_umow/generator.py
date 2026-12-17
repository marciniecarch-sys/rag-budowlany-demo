# -*- coding: utf-8 -*-
"""
Generator wariantów fikcyjnych umów budowlanych do demo RAG.

DANE FIKCYJNE - do celów demonstracyjnych, zero podobieństwa do rzeczywistych firm.
Wszystkie generowane numery NIP/KRS/REGON są wymyślone (choć zachowują poprawną
sumę kontrolną, by wyglądały realistycznie).

Uruchomienie:
    python generator.py --seed 42 --count 50 --out ../2_umowy_wygenerowane/

Autor: Emil Marciniec (we współpracy z Claude)
"""

from __future__ import annotations

import argparse
import logging
import random
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

# Import słownika danych - obok tego skryptu
sys.path.insert(0, str(Path(__file__).parent))
import dane_fikcyjne as DF  # noqa: E402


# ============================================================================
# KONFIGURACJA LOGGERA
# ============================================================================

logger = logging.getLogger("generator_umow")


def setup_logger(verbose: bool = False) -> None:
    """Konfiguracja loggera z czytelnym formatem."""
    level = logging.DEBUG if verbose else logging.INFO
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter(
        "[%(asctime)s] %(levelname)-7s %(message)s",
        datefmt="%H:%M:%S",
    ))
    logger.setLevel(level)
    logger.handlers = [handler]


# ============================================================================
# FUNKCJE POMOCNICZE - NUMERY URZĘDOWE (FIKCYJNE)
# ============================================================================

def wygeneruj_fikcyjny_nip(rng: random.Random) -> str:
    """
    Generuje fikcyjny, ale poprawny matematycznie numer NIP (10 cyfr).

    DANE FIKCYJNE - do celów demonstracyjnych.
    Suma kontrolna liczona zgodnie z algorytmem NIP (wagi 6-5-7-2-3-4-5-6-7).
    """
    wagi = [6, 5, 7, 2, 3, 4, 5, 6, 7]
    while True:
        cyfry = [rng.randint(0, 9) for _ in range(9)]
        # Pierwsza cyfra NIP nie może być zerem
        if cyfry[0] == 0:
            continue
        suma = sum(c * w for c, w in zip(cyfry, wagi))
        kontrolna = suma % 11
        if kontrolna == 10:
            # Niepoprawny - wylosuj od nowa
            continue
        cyfry.append(kontrolna)
        return "".join(str(c) for c in cyfry)


def wygeneruj_fikcyjny_regon(rng: random.Random) -> str:
    """
    Generuje fikcyjny REGON 9-cyfrowy z poprawną sumą kontrolną.

    DANE FIKCYJNE - do celów demonstracyjnych.
    """
    wagi = [8, 9, 2, 3, 4, 5, 6, 7]
    while True:
        cyfry = [rng.randint(0, 9) for _ in range(8)]
        if cyfry[0] == 0:
            continue
        suma = sum(c * w for c, w in zip(cyfry, wagi))
        kontrolna = suma % 11
        if kontrolna == 10:
            kontrolna = 0
        cyfry.append(kontrolna)
        return "".join(str(c) for c in cyfry)


def wygeneruj_fikcyjny_krs(rng: random.Random) -> str:
    """
    Generuje fikcyjny KRS 10-cyfrowy (bez sumy kontrolnej - KRS jej nie ma).

    DANE FIKCYJNE - do celów demonstracyjnych.
    """
    return "".join(str(rng.randint(0, 9)) for _ in range(10))


# ============================================================================
# FUNKCJE POMOCNICZE - DATY
# ============================================================================

def wygeneruj_losowy_datetime(
    rng: random.Random,
    start: datetime,
    end: datetime,
) -> datetime:
    """Zwraca losową datę w zakresie [start, end]."""
    delta = end - start
    sekundy = int(delta.total_seconds())
    return start + timedelta(seconds=rng.randint(0, sekundy))


_MIESIACE_PL = {
    1: "stycznia", 2: "lutego", 3: "marca", 4: "kwietnia",
    5: "maja", 6: "czerwca", 7: "lipca", 8: "sierpnia",
    9: "września", 10: "października", 11: "listopada", 12: "grudnia",
}


def format_data_pl(d: datetime) -> str:
    """Zwraca datę w formacie '15 stycznia 2026 r.'."""
    return f"{d.day} {_MIESIACE_PL[d.month]} {d.year} r."


# ============================================================================
# FUNKCJE POMOCNICZE - KWOTY
# ============================================================================

def format_kwota_pln(kwota: int | float) -> str:
    """
    Formatuje kwotę do postaci '2 450 000 zł' (spacje, 'zł', bez groszy).
    """
    kwota_int = int(round(kwota))
    # Separator tysięcy = spacja (standard polski)
    formatted = f"{kwota_int:,}".replace(",", " ")
    return f"{formatted} zł"


def format_kwota_brutto_pln(kwota: int | float, vat: int = 23) -> str:
    """Formatuje kwotę brutto z VAT."""
    return format_kwota_pln(kwota * (1 + vat / 100))


# Słownik: cyfra -> słowo (dla kwot słownie)
_JEDNOSCI = ["", "jeden", "dwa", "trzy", "cztery", "pięć", "sześć",
             "siedem", "osiem", "dziewięć"]
_NASTKI = ["dziesięć", "jedenaście", "dwanaście", "trzynaście", "czternaście",
           "piętnaście", "szesnaście", "siedemnaście", "osiemnaście", "dziewiętnaście"]
_DZIESIATKI = ["", "", "dwadzieścia", "trzydzieści", "czterdzieści",
               "pięćdziesiąt", "sześćdziesiąt", "siedemdziesiąt",
               "osiemdziesiąt", "dziewięćdziesiąt"]
_SETKI = ["", "sto", "dwieście", "trzysta", "czterysta", "pięćset",
          "sześćset", "siedemset", "osiemset", "dziewięćset"]


def _trzycyfrowa_slowami(n: int) -> str:
    """Konwersja liczby 0-999 na słowa."""
    if n == 0:
        return ""
    setki = n // 100
    reszta = n % 100
    czesci = []
    if setki > 0:
        czesci.append(_SETKI[setki])
    if 10 <= reszta < 20:
        czesci.append(_NASTKI[reszta - 10])
    else:
        dz = reszta // 10
        j = reszta % 10
        if dz > 0:
            czesci.append(_DZIESIATKI[dz])
        if j > 0:
            czesci.append(_JEDNOSCI[j])
    return " ".join(czesci)


def kwota_slownie(kwota: int | float) -> str:
    """
    Zwraca kwotę słownie w formie 'dwa miliony czterysta pięćdziesiąt tysięcy
    złotych 00/100'. Wystarczająco dobre do demo.
    """
    k = int(round(kwota))
    grosze = int(round((kwota - k) * 100))
    if grosze < 0 or grosze >= 100:
        grosze = 0
    if k == 0:
        return "zero złotych 00/100"
    # Rozbijamy na mln / tys / jedn
    miliony = k // 1_000_000
    tysiace = (k % 1_000_000) // 1_000
    jednostki = k % 1_000
    czesci = []
    if miliony > 0:
        mln_slowa = _trzycyfrowa_slowami(miliony)
        if miliony == 1:
            czesci.append(f"{mln_slowa} milion")
        elif 2 <= miliony % 10 <= 4 and not (10 <= miliony % 100 <= 20):
            czesci.append(f"{mln_slowa} miliony")
        else:
            czesci.append(f"{mln_slowa} milionów")
    if tysiace > 0:
        tys_slowa = _trzycyfrowa_slowami(tysiace)
        if tysiace == 1:
            czesci.append("tysiąc")
        elif 2 <= tysiace % 10 <= 4 and not (10 <= tysiace % 100 <= 20):
            czesci.append(f"{tys_slowa} tysiące")
        else:
            czesci.append(f"{tys_slowa} tysięcy")
    if jednostki > 0:
        czesci.append(_trzycyfrowa_slowami(jednostki))
    return f"{' '.join(czesci)} złotych {grosze:02d}/100"


# ============================================================================
# GENERATORY DANYCH KONTEKSTOWYCH
# ============================================================================

def wygeneruj_osobe(rng: random.Random, plec: str | None = None) -> str:
    """Zwraca 'Imię Nazwisko'."""
    if plec is None:
        plec = rng.choice(["M", "K"])
    if plec == "M":
        return f"{rng.choice(DF.imiona_meskie)} {rng.choice(DF.nazwiska)}"
    return f"{rng.choice(DF.imiona_zenskie)} {rng.choice(DF.nazwiska_zenskie)}"


def wygeneruj_adres(rng: random.Random, miasto: str | None = None) -> str:
    """Zwraca 'ul. Nazwa 12, 00-000 Miasto'."""
    if miasto is None:
        miasto = rng.choice(DF.miejscowosci)
    ulica = rng.choice(DF.ulice)
    nr = rng.randint(1, 250)
    kod = f"{rng.randint(10, 99):02d}-{rng.randint(0, 999):03d}"
    return f"ul. {ulica} {nr}, {kod} {miasto}"


def wygeneruj_numer_umowy(rng: random.Random, rok: int) -> str:
    """Zwraca np. 'GW/2026/142' lub 'INW/2026/05/08'."""
    prefiksy = ["GW", "INW", "PW", "UM", "UMB", "DZ"]
    return f"{rng.choice(prefiksy)}/{rok}/{rng.randint(1, 300):03d}"


def kwota_w_zakresie(rng: random.Random, bazowa: int, procent: int = 30) -> int:
    """Zwraca kwotę w zakresie bazowa ±procent%, zaokrągloną do 1000 zł."""
    delta = int(bazowa * procent / 100)
    kwota = rng.randint(bazowa - delta, bazowa + delta)
    return max(1000, (kwota // 1000) * 1000)


# ============================================================================
# DYSPOZYTOR - mapowanie placeholder -> funkcja generująca wartość
# ============================================================================

def zbuduj_kontekst_umowy(
    rng: random.Random,
    numer_szablonu: int,
) -> dict[str, Any]:
    """
    Buduje spójny zestaw danych dla JEDNEJ umowy.

    Zwraca dict z wszystkimi możliwymi placeholderami występującymi w szablonach.
    Dane są wzajemnie spójne (np. KWOTA_BRUTTO = KWOTA_NETTO * 1.23,
    DATA_ZAKONCZENIA > DATA_ROZPOCZECIA, osoby firmy A != osoby firmy B).
    """

    # --- STRONY UMOWY ---
    # Inwestor (dla umów 02, 04, 05)
    nazwa_inwestora = rng.choice(DF.firmy_inwestorzy)
    # GW (dla większości umów)
    nazwa_gw = rng.choice(DF.firmy_wykonawcy)
    # Podwykonawca (różny od GW)
    pula_wykonawcow = [f for f in DF.firmy_wykonawcy if f != nazwa_gw]
    nazwa_podwykonawcy = rng.choice(pula_wykonawcow)
    # Projektant
    nazwa_projektanta = rng.choice(DF.firmy_projektanci)
    # Dostawca
    nazwa_dostawcy = rng.choice(DF.firmy_dostawcy)
    # Inspektor nadzoru
    nazwa_nadzoru = rng.choice(DF.firmy_nadzor)

    # --- MIEJSCOWOŚCI ---
    miasto_zawarcia = rng.choice(DF.miejscowosci)
    miasto_inwestycji = rng.choice(DF.miejscowosci)

    # --- OSOBY REPREZENTUJĄCE ---
    osoba_gw_1 = wygeneruj_osobe(rng, "M")
    osoba_gw_2 = wygeneruj_osobe(rng)
    while osoba_gw_2 == osoba_gw_1:
        osoba_gw_2 = wygeneruj_osobe(rng)
    osoba_inwestora_1 = wygeneruj_osobe(rng)
    osoba_inwestora_2 = wygeneruj_osobe(rng)
    while osoba_inwestora_2 == osoba_inwestora_1:
        osoba_inwestora_2 = wygeneruj_osobe(rng)
    osoba_podwykonawcy = wygeneruj_osobe(rng)
    osoba_projektanta = wygeneruj_osobe(rng)
    osoba_dostawcy = wygeneruj_osobe(rng)
    osoba_nadzoru = wygeneruj_osobe(rng)

    # Uprawnienia budowlane projektanta (fikcyjne)
    nr_uprawnien = (
        f"{rng.choice(['MAP', 'MAZ', 'PDK', 'POM', 'WMK'])}/"
        f"{rng.randint(1, 999):03d}/{rng.randint(90, 23)}"
    )

    # --- DATY ---
    # Data zawarcia: ±6 miesięcy od "teraz"
    dzis = datetime(2026, 1, 1) + timedelta(days=rng.randint(-180, 180))
    data_zawarcia = dzis
    # Realizacja: start 7-60 dni po zawarciu
    data_rozpoczecia = data_zawarcia + timedelta(days=rng.randint(7, 60))
    # Czas realizacji: 90-540 dni
    dni_realizacji = rng.randint(90, 540)
    data_zakonczenia = data_rozpoczecia + timedelta(days=dni_realizacji)

    # Kamienie milowe (7 sztuk) - dla szablonu 02
    kamienie = []
    for i in range(7):
        d_offset = int(dni_realizacji * (i + 1) / 7)
        kamienie.append(data_rozpoczecia + timedelta(days=d_offset))

    # --- KWOTY ---
    # Bazowa kwota zależy od typu umowy (numer szablonu)
    bazy_kwot = {
        1: 2_500_000,   # 01 GW-podwykonawca
        2: 18_000_000,  # 02 Inwestor-GW (duże)
        3: 450_000,     # 03 umowa dodatkowa
        4: 180_000,     # 04 nadzór inwestorski
        5: 320_000,     # 05 prace projektowe
        6: 25_000_000,  # 06 konsorcjum
        7: 800_000,     # 07 dostawa materiałów
    }
    baza = bazy_kwot.get(numer_szablonu, 1_000_000)
    kwota_netto = kwota_w_zakresie(rng, baza, 30)
    kwota_brutto = int(kwota_netto * 1.23)

    # Milestonów wartości (dla szablonu 02)
    wartosci_milestone = []
    for i in range(7):
        wartosci_milestone.append(int(kwota_netto * [0.1, 0.15, 0.15, 0.2, 0.15, 0.15, 0.1][i]))

    # Kaucja gwarancyjna
    procent_kaucji = rng.choice([5, 8, 10])
    procent_zabezpieczenia = rng.choice([5, 10, 15])
    kwota_zabezpieczenia = int(kwota_brutto * procent_zabezpieczenia / 100)

    # Suma ubezpieczenia OC
    suma_ubezpieczenia = kwota_w_zakresie(rng, 5_000_000, 40)

    # --- KONTEKST INWESTYCJI ---
    typ_inw = rng.choice(DF.typy_inwestycji)
    nazwa_inwestycji = f"{typ_inw.capitalize()} przy ul. {rng.choice(DF.ulice)} w {miasto_inwestycji}"
    przedmiot_robot = rng.choice(DF.przedmioty_robot)

    # --- NUMER UMOWY ---
    numer_umowy = wygeneruj_numer_umowy(rng, data_zawarcia.year)

    # ========================================================================
    # ZŁOŻENIE PEŁNEGO DICTA
    # ========================================================================
    ctx: dict[str, Any] = {
        # Nazwy stron
        "NAZWA_GW": nazwa_gw,
        "NAZWA_PODWYKONAWCY": nazwa_podwykonawcy,
        "NAZWA_INWESTORA": nazwa_inwestora,
        "NAZWA_PROJEKTANTA": nazwa_projektanta,
        "NAZWA_DOSTAWCY": nazwa_dostawcy,
        "NAZWA_NADZORU": nazwa_nadzoru,

        # Adresy
        "ADRES_GW": wygeneruj_adres(rng),
        "ADRES_PODWYKONAWCY": wygeneruj_adres(rng),
        "ADRES_INWESTORA": wygeneruj_adres(rng),
        "ADRES_PROJEKTANTA": wygeneruj_adres(rng),
        "ADRES_DOSTAWCY": wygeneruj_adres(rng),
        "ADRES_INWESTYCJI": f"{rng.choice(DF.ulice)} {rng.randint(1, 250)}",
        "ADRES_PLACU_BUDOWY": f"{rng.choice(DF.ulice)} {rng.randint(1, 250)}, {miasto_inwestycji}",

        # Miasta
        "MIASTO_ZAWARCIA": miasto_zawarcia,
        "MIASTO_INWESTYCJI": miasto_inwestycji,

        # Numery KRS/NIP/REGON
        "KRS_GW": wygeneruj_fikcyjny_krs(rng),
        "KRS_PODWYKONAWCY": wygeneruj_fikcyjny_krs(rng),
        "KRS_INWESTORA": wygeneruj_fikcyjny_krs(rng),
        "KRS_PROJEKTANTA": wygeneruj_fikcyjny_krs(rng),
        "KRS_DOSTAWCY": wygeneruj_fikcyjny_krs(rng),
        "NIP_GW": wygeneruj_fikcyjny_nip(rng),
        "NIP_PODWYKONAWCY": wygeneruj_fikcyjny_nip(rng),
        "NIP_INWESTORA": wygeneruj_fikcyjny_nip(rng),
        "NIP_PROJEKTANTA": wygeneruj_fikcyjny_nip(rng),
        "NIP_DOSTAWCY": wygeneruj_fikcyjny_nip(rng),
        "REGON_GW": wygeneruj_fikcyjny_regon(rng),
        "REGON_PODWYKONAWCY": wygeneruj_fikcyjny_regon(rng),
        "REGON_INWESTORA": wygeneruj_fikcyjny_regon(rng),
        "REGON_PROJEKTANTA": wygeneruj_fikcyjny_regon(rng),
        "REGON_DOSTAWCY": wygeneruj_fikcyjny_regon(rng),

        # Osoby
        "OSOBA_GW_1": osoba_gw_1,
        "OSOBA_GW_2": osoba_gw_2,
        "OSOBA_PODWYKONAWCY": osoba_podwykonawcy,
        "OSOBA_INWESTORA_1": osoba_inwestora_1,
        "OSOBA_INWESTORA_2": osoba_inwestora_2,
        "OSOBA_PROJEKTANTA": osoba_projektanta,
        "OSOBA_DOSTAWCY": osoba_dostawcy,
        "OSOBA_NADZORU": osoba_nadzoru,

        # Stanowiska
        "STANOWISKO_GW_1": rng.choice(DF.stanowiska),
        "STANOWISKO_GW_2": rng.choice(DF.stanowiska),
        "STANOWISKO_PODWYKONAWCY": rng.choice(DF.stanowiska),
        "STANOWISKO_INWESTORA_1": rng.choice(DF.stanowiska),
        "STANOWISKO_INWESTORA_2": rng.choice(DF.stanowiska),
        "STANOWISKO_PROJEKTANTA": rng.choice(DF.stanowiska),
        "STANOWISKO_DOSTAWCY": rng.choice(DF.stanowiska),
        "STANOWISKO_NADZORU": "Inspektor Nadzoru Inwestorskiego",

        # Nr uprawnień
        "NR_UPRAWNIEN": nr_uprawnien,
        "NR_UPRAWNIEN_PROJEKTANTA": nr_uprawnien,
        "NR_UPRAWNIEN_NADZORU": f"UPB/{rng.randint(100, 999)}/{rng.randint(10, 22)}",

        # Numer umowy
        "NUMER_UMOWY": numer_umowy,
        "NUMER_EGZEMPLARZA": str(rng.randint(1, 4)),

        # Daty
        "DATA_ZAWARCIA": format_data_pl(data_zawarcia),
        "DATA_ROZPOCZECIA": format_data_pl(data_rozpoczecia),
        "DATA_ZAKONCZENIA": format_data_pl(data_zakonczenia),

        # Kamienie milowe (szablon 02)
        "M1_DATA": format_data_pl(kamienie[0]),
        "M2_DATA": format_data_pl(kamienie[1]),
        "M3_DATA": format_data_pl(kamienie[2]),
        "M4_DATA": format_data_pl(kamienie[3]),
        "M5_DATA": format_data_pl(kamienie[4]),
        "M6_DATA": format_data_pl(kamienie[5]),
        "M7_DATA": format_data_pl(kamienie[6]),
        "M1_WARTOSC": format_kwota_pln(wartosci_milestone[0]),
        "M2_WARTOSC": format_kwota_pln(wartosci_milestone[1]),
        "M3_WARTOSC": format_kwota_pln(wartosci_milestone[2]),
        "M4_WARTOSC": format_kwota_pln(wartosci_milestone[3]),
        "M5_WARTOSC": format_kwota_pln(wartosci_milestone[4]),
        "M6_WARTOSC": format_kwota_pln(wartosci_milestone[5]),
        "M7_WARTOSC": format_kwota_pln(wartosci_milestone[6]),

        # Czasy w dniach (dla terminów)
        "DNI_REALIZACJI": str(dni_realizacji),
        "DNI_PRZEKAZANIA_PLACU": str(rng.choice([7, 10, 14, 21, 30])),
        "DNI_USUNIECIA_ZASTRZEZEN": str(rng.choice([7, 14, 21, 30])),
        "DNI_POWIADOMIENIA_POGODA": str(rng.choice([2, 3, 5, 7])),
        "DNI_WERYFIKACJI_FAKTURY": str(rng.choice([7, 10, 14, 21])),
        "DNI_PRZEDLUZENIA_ZABEZPIECZENIA": str(rng.choice([14, 21, 30, 45])),
        "DNI_DO_ESKALACJI_KAR": str(rng.choice([15, 20, 30, 45])),
        "DNI_ZGLOSZENIA_ODBIORU": str(rng.choice([3, 5, 7, 10])),
        "DNI_PRZYSTAPIENIA_ODBIORU": str(rng.choice([3, 5, 7, 10, 14])),
        "DNI_USUNIECIA_WAD": str(rng.choice([7, 14, 21, 30])),
        "DNI_ZGLOSZENIA_WADY": str(rng.choice([7, 14, 21, 30])),
        "DNI_NA_ZMIANE_PROJEKTU": str(rng.choice([14, 21, 30, 45])),
        "DNI_OPOZNIENIA_DO_ODSTAPIENIA": str(rng.choice([14, 21, 30, 45, 60])),
        "DNI_OPOZNIENIA_PLATNOSCI_ODSTAPIENIE": str(rng.choice([30, 45, 60, 90])),
        "DNI_OPOZNIENIA_ZAMAWIAJACEGO_ODSTAPIENIE": str(rng.choice([21, 30, 45, 60])),
        "DNI_OPOZNIENIA_PLATNOSCI": str(rng.choice([14, 21, 30])),
        "DNI_POWIADOMIENIA_FAKTORING": str(rng.choice([7, 14, 21])),
        "DNI_NA_ODPOWIEDZ_CESJA": str(rng.choice([14, 21, 30])),
        "DNI_MEDIACJI": str(rng.choice([21, 30, 45, 60])),
        "DNI_NOTICE_CLAIM": str(rng.choice([7, 14, 21, 28])),
        "DNI_NOTICE_FM": str(rng.choice([3, 5, 7, 14])),
        "DNI_PELNE_ROSZCZENIE": str(rng.choice([28, 45, 60, 90])),
        "DNI_WYCENA_VO": str(rng.choice([7, 14, 21, 30])),
        "DNI_NEGOCJACJE_VO": str(rng.choice([7, 14, 21])),
        "DNI_ZATWIERDZENIA_WYCENY": str(rng.choice([7, 14, 21])),
        "DNI_DO_DAB": str(rng.choice([7, 14, 21, 30])),
        "DNI_DECYZJA_DAB": str(rng.choice([14, 21, 30, 45])),
        "DNI_DECYZJA_INWESTORA": str(rng.choice([7, 14, 21])),
        "DNI_ODWOLANIE_DAB": str(rng.choice([7, 14, 21])),
        "DNI_ODWOLANIE_SAD": str(rng.choice([14, 21, 30])),
        "DNI_WYKONANIA_DAB": str(rng.choice([14, 21, 30])),
        "DNI_MILCZACEGO_ZATWIERDZENIA": str(rng.choice([7, 14, 21])),
        "DNI_NA_USUNIECIE_NARUSZEN": str(rng.choice([14, 21, 30, 45])),
        "DNI_FM_DO_ODSTAPIENIA": str(rng.choice([60, 90, 120])),
        "DNI_ZAWIESZENIA_DO_ODSTAPIENIA": str(rng.choice([30, 45, 60, 90])),
        "DNI_REAKCJI_NORMALNE": str(rng.choice([3, 5, 7, 14])),
        "DNI_ODBIORU_TECHNICZNEGO": str(rng.choice([3, 5, 7, 10])),
        "DNI_USUNIECIA_USTEREK": str(rng.choice([7, 14, 21, 30])),
        "DNI_ZGLOSZENIE_WARUNKOW_GEO": str(rng.choice([7, 14, 21])),
        "DNI_PRZED_WYGASNIECIEM_GWARANCJI": str(rng.choice([14, 30, 60, 90])),
        "GODZINY_REAKCJI": str(rng.choice([2, 4, 8, 12, 24, 48])),

        # Okresy (miesiące/lata)
        "OKRES_GWARANCJI": str(rng.choice([24, 36, 48, 60])),
        "OKRES_REKOJMI": str(rng.choice([24, 36, 60])),
        "OKRES_WAD_UKRYTYCH": str(rng.choice([3, 5, 10])),
        "OKRES_WAD_KONSTRUKCJI": str(rng.choice([5, 7, 10])),
        "OKRES_WYCEN": str(rng.choice([30, 60, 90])),
        "OKRES_ELEWACJE": str(rng.choice([36, 48, 60])),
        "OKRES_INSTALACJE_PRACE": str(rng.choice([24, 36, 48])),
        "OKRES_HYDROIZOLACJE": str(rng.choice([36, 60, 120])),
        "OKRES_MALARSKIE": str(rng.choice([12, 24, 36])),
        "OKRES_POKRYCIA": str(rng.choice([60, 120, 180])),
        "LATA_POUFNOSCI": str(rng.choice([3, 5, 7, 10])),
        "MIESIACE_PB_PO_ODBIORZE": str(rng.choice([6, 12, 18, 24])),
        "TEMP_GRANICZNA": str(rng.choice([0, -5, 5])),
        "TEMP_GRANICZNA_GWARANCJI": str(rng.choice([0, -5, 5])),
        "OPADY_MM": str(rng.choice([15, 20, 25, 30])),
        "WIATR_KM": str(rng.choice([50, 60, 70, 80])),

        # Procenty
        "PROCENT_WALORYZACJI_STAL": str(rng.choice([10, 15, 20, 25])),
        "PROCENT_WALORYZACJI_PALIWA": str(rng.choice([10, 15, 20])),
        "PROCENT_WALORYZACJI_ENERGII": str(rng.choice([10, 15, 20])),
        "MAX_PROCENT_KOREKTY": str(rng.choice([3, 5, 7, 10])),
        "PROCENT_KAUCJI": str(procent_kaucji),
        "PROCENT_ZABEZPIECZENIA": str(procent_zabezpieczenia),
        "PROCENT_ZWROTU_PO_ODBIORZE": str(rng.choice([50, 60, 70])),
        "PROCENT_KARY_OPOZNIENIE": rng.choice(["0,05", "0,1", "0,15", "0,2", "0,25"]),
        "PROCENT_KARY_WADY": rng.choice(["0,1", "0,15", "0,2"]),
        "PROCENT_KARY_ODSTAPIENIA": str(rng.choice([10, 15, 20, 25])),
        "PROCENT_KARY_ESKALACJA": rng.choice(["0,3", "0,4", "0,5"]),
        "MAX_PROCENT_KARY": str(rng.choice([10, 15, 20, 30])),
        "MAX_PROCENT_KARY_LACZNY": str(rng.choice([15, 20, 25, 30])),
        "PROCENT_KARY_ANTI": str(rng.choice([5, 10, 15])),
        "PROCENT_CPI_PROG": str(rng.choice([3, 5, 7, 10])),
        "PROCENT_FLUKTUACJI_EUR": str(rng.choice([5, 7, 10])),
        "PROCENT_IMPORTU": str(rng.choice([20, 30, 40, 50])),
        "PROCENT_MATERIALOW_FSC": str(rng.choice([30, 50, 70])),
        "PROCENT_MAX_VARIATIONS": str(rng.choice([10, 15, 20, 25])),
        "PROCENT_MAX_WALORYZACJI": str(rng.choice([5, 7, 10])),
        "PROCENT_PB": str(rng.choice([30, 50, 70])),
        "PROCENT_RECYKLINGU": str(rng.choice([50, 70, 80])),
        "PROCENT_REDUKCJI_BEZ_REKOMPENSATY": str(rng.choice([5, 10, 15])),
        "PROCENT_RETENCJI": str(rng.choice([5, 10, 15])),
        "PROCENT_VARIATIONS": str(rng.choice([5, 10, 15])),
        "PROCENT_ZALICZKI": str(rng.choice([5, 10, 15, 20])),
        "STAWKA_VAT": "23",

        # Kwoty
        "KWOTA_NETTO": format_kwota_pln(kwota_netto),
        "KWOTA_BRUTTO": format_kwota_pln(kwota_brutto),
        "KWOTA_NETTO_SLOWNIE_TEKST": kwota_slownie(kwota_netto),
        "KWOTA_BRUTTO_SLOWNIE_TEKST": kwota_slownie(kwota_brutto),
        "KWOTA_ZABEZPIECZENIA": format_kwota_pln(kwota_zabezpieczenia),
        "KWOTA_FRANSZYZY": format_kwota_pln(rng.choice([5000, 10000, 20000, 50000])),
        "KWOTA_FRANSZYZY_GW": format_kwota_pln(rng.choice([10000, 25000, 50000, 100000])),
        "KWOTA_KARA_MILESTONE": format_kwota_pln(rng.choice([5000, 10000, 20000])),
        "KWOTA_KARY_POUFNOSC": format_kwota_pln(rng.choice([10000, 25000, 50000])),
        "KWOTA_KARY_UBEZPIECZENIE": format_kwota_pln(rng.choice([10000, 20000, 30000])),
        "KWOTA_KARY_BHP": format_kwota_pln(rng.choice([20000, 50000, 100000])),
        "KWOTA_KARA_ESG": format_kwota_pln(rng.choice([25000, 50000, 100000])),
        "KWOTA_KARA_JAKOSC": format_kwota_pln(rng.choice([10000, 20000, 50000])),
        "KWOTA_KARA_USTERKA": format_kwota_pln(rng.choice([500, 1000, 2000, 5000])),
        "STAWKA_DZIENNA_KOSZTOW": format_kwota_pln(rng.choice([5000, 10000, 20000, 50000])),
        "KAPITAL_INWESTORA": format_kwota_pln(rng.choice([1_000_000, 5_000_000, 10_000_000, 25_000_000])),
        "SUMA_UBEZPIECZENIA": format_kwota_pln(suma_ubezpieczenia),
        "SUMA_OC": format_kwota_pln(kwota_w_zakresie(rng, 10_000_000, 30)),
        "SUMA_CAR": format_kwota_pln(kwota_w_zakresie(rng, kwota_netto, 10)),
        "SUMA_EAR": format_kwota_pln(kwota_w_zakresie(rng, 5_000_000, 40)),
        "SUMA_ALOP": format_kwota_pln(kwota_w_zakresie(rng, 2_000_000, 40)),

        # Formy, strony
        "FORMA_ZABEZPIECZENIA": rng.choice(DF.formy_zabezpieczenia),
        "STRONA_PLACACA_OCHRONE": rng.choice(["Zamawiający", "Podwykonawca", "Strony po połowie"]),
        "LICZBA_EGZEMPLARZY": rng.choice(["2", "3", "4"]),
        "EGZEMPLARZE_NA_STRONE": rng.choice(["1", "2"]),
        "LICZBA_TRANSZ": str(rng.choice([3, 4, 5, 6, 7])),
        "LICZBA_CZLONKOW_DAB": str(rng.choice([3, 5])),
        "TERMIN_PLATNOSCI": str(rng.choice([14, 21, 30, 45, 60])),
        "DARMOWE_MEDIA_KWH": str(rng.choice([5000, 10000, 15000])),
        "DARMOWE_MEDIA_M3": str(rng.choice([100, 200, 300, 500])),
        "WLASCIWOSC_SADU": rng.choice(DF.wlasciwosci_sadu),
        "WLASCIWOSC_SPOROW": rng.choice(DF.wlasciwosci_sadu),
        "TYP_WYNAGRODZENIA": rng.choice(["ryczałtowe", "kosztorysowe", "mieszane"]),
        "PROPORCJA_RYCZALT_KOSZTORYS": rng.choice(["70/30", "60/40", "80/20"]),
        "PROJEKTUJE_CZY_NIE": rng.choice(["projektuje i wykonuje", "wyłącznie wykonuje"]),
        "METODA_DELAY_ANALYSIS": rng.choice(DF.metody_delay_analysis),
        "WSKAZNIK_PLYNNOSCI": f"{rng.uniform(1.2, 2.5):.1f}",
        "WSPOLCZYNNIK_WALORYZACJI": f"{rng.uniform(0.5, 0.8):.2f}",
        "EMISJE_CO2_LIMIT": str(rng.randint(200, 500)),
        "KUBATURA": f"{rng.randint(5000, 150000):,}".replace(",", " ") + " m³",
        "POW_UZYTKOWA": f"{rng.randint(1500, 50000):,}".replace(",", " ") + " m²",
        "INSTALACJE_LISTA": rng.choice(DF.instalacje_listy),
        "PARAMETRY_OBIEKTU": (
            f"{rng.randint(3, 15)} kondygnacji nadziemnych, "
            f"{rng.randint(1, 3)} podziemne, "
            f"konstrukcja żelbetowa monolityczna"
        ),

        # Przedmiot i zakres
        "PRZEDMIOT_ROBOT": przedmiot_robot,
        "NAZWA_INWESTYCJI": nazwa_inwestycji,
        "WYLACZENIA_ZAKRESU": rng.choice(DF.wylaczenia_zakresu),
        "DODATKOWE_WYLACZENIE_GWARANCJI": rng.choice(DF.dodatkowe_wylaczenia_gwarancji),
    }

    return ctx


# ============================================================================
# SILNIK PODSTAWIEŃ
# ============================================================================

PLACEHOLDER_RE = re.compile(r"\{\{([A-Z_0-9]+)\}\}")


def podstaw_placeholdery(
    tekst: str,
    kontekst: dict[str, Any],
) -> tuple[str, list[str]]:
    """
    Zastępuje {{PLACEHOLDER}} wartościami z kontekstu.
    Zwraca (tekst_po_podstawieniu, lista_brakujacych_placeholderow).
    """
    brakujace: list[str] = []

    def _repl(match: re.Match[str]) -> str:
        klucz = match.group(1)
        if klucz in kontekst:
            return str(kontekst[klucz])
        brakujace.append(klucz)
        return match.group(0)  # Zostaw niezmienione

    wynik = PLACEHOLDER_RE.sub(_repl, tekst)
    return wynik, brakujace


# ============================================================================
# WALIDACJA PUŁAPEK
# ============================================================================

# Słowa-klucze charakterystyczne dla "pułapek" - sekcji istotnych dla demo RAG.
# Jeśli brakuje któregoś - zgłaszamy ostrzeżenie.
PULAPKI_SLOWA_KLUCZOWE = [
    "kaskada",         # kaskada zależności
    "milczące",        # milczące uznanie odbioru
    "eskalacja",       # eskalacja kar
    "waloryzacyjna",   # klauzula waloryzacyjna
    "potrącenia",      # potrącenia z wynagrodzenia
    "poufności",       # poufność
    "cesji",           # zakaz cesji z wyjątkami
    "przepadku",       # termin przepadku roszczeń
    "wyłączenia",      # wyłączenia z gwarancji
    "zawieszenie",     # zawieszenie uprawnienia do odstąpienia
]


def zwaliduj_pulapki(tekst: str, nazwa: str) -> int:
    """
    Sprawdza czy w tekście umowy są wszystkie słowa-klucze pułapek.
    Zwraca liczbę znalezionych pułapek.
    """
    tekst_lower = tekst.lower()
    znalezione = [p for p in PULAPKI_SLOWA_KLUCZOWE if p in tekst_lower]
    brakujace = [p for p in PULAPKI_SLOWA_KLUCZOWE if p not in tekst_lower]
    logger.debug(
        "  %s: pułapki %d/%d (brakuje: %s)",
        nazwa, len(znalezione), len(PULAPKI_SLOWA_KLUCZOWE),
        ", ".join(brakujace) if brakujace else "—",
    )
    return len(znalezione)


# ============================================================================
# GENEROWANIE SLUGA FIRMY (dla nazwy pliku)
# ============================================================================

_SLUG_MAP = str.maketrans(
    "ąćęłńóśźżĄĆĘŁŃÓŚŹŻ ",
    "acelnoszzACELNOSZZ_",
)


def slug_firmy(nazwa: str, max_len: int = 25) -> str:
    """Zamienia 'Budimar Konstrukcje sp. z o.o.' -> 'Budimar_Konstrukcje'."""
    s = nazwa.split(" sp.")[0].split(" S.A.")[0]
    s = s.translate(_SLUG_MAP)
    s = re.sub(r"[^A-Za-z0-9_]", "", s)
    s = re.sub(r"_+", "_", s).strip("_")
    return s[:max_len]


# ============================================================================
# GŁÓWNA FUNKCJA GENERACJI
# ============================================================================

def generuj_umowy(
    szablony_dir: Path,
    out_dir: Path,
    liczba_wariantow: int,
    seed: int,
) -> dict[str, int]:
    """
    Generuje `liczba_wariantow` umów z szablonów w `szablony_dir`,
    rozkładając równomiernie wariant na każdy szablon.
    Zwraca statystyki.
    """
    rng = random.Random(seed)

    # Znajdź dostępne szablony
    szablony = sorted(szablony_dir.glob("*.md"))
    if not szablony:
        logger.error("Brak szablonów w %s", szablony_dir)
        return {"wygenerowane": 0, "szablony": 0}

    logger.info("Znaleziono %d szablonów: %s",
                len(szablony), [s.name for s in szablony])

    # Oblicz ile wariantów przypada na szablon
    # (równomierny rozdział z reszty)
    bazowa = liczba_wariantow // len(szablony)
    reszta = liczba_wariantow % len(szablony)

    out_dir.mkdir(parents=True, exist_ok=True)

    stats = {
        "wygenerowane": 0,
        "szablony": len(szablony),
        "brakujace_placeholdery": 0,
        "pulapki_sredna": 0.0,
    }
    suma_pulapek = 0

    for idx, szablon_path in enumerate(szablony):
        tresc_szablonu = szablon_path.read_text(encoding="utf-8")

        # Wyciągnij numer szablonu (01, 02, ...)
        m = re.match(r"(\d+)_", szablon_path.name)
        numer_szablonu = int(m.group(1)) if m else idx + 1

        n_wariantow = bazowa + (1 if idx < reszta else 0)
        logger.info("Szablon %s -> %d wariantów",
                    szablon_path.name, n_wariantow)

        for i in range(n_wariantow):
            ctx = zbuduj_kontekst_umowy(rng, numer_szablonu)
            tekst, brakujace = podstaw_placeholdery(tresc_szablonu, ctx)

            if brakujace:
                logger.warning(
                    "  Wariant %d/%d: brakuje placeholderów: %s",
                    i + 1, n_wariantow,
                    ", ".join(sorted(set(brakujace)))[:200],
                )
                stats["brakujace_placeholdery"] += len(set(brakujace))

            # Nazwa pliku wyjściowego
            slug_wyk = slug_firmy(
                ctx.get("NAZWA_PODWYKONAWCY") or
                ctx.get("NAZWA_GW") or
                "umowa"
            )
            nazwa_pliku = f"{numer_szablonu:02d}_{i + 1:02d}_{slug_wyk}.md"
            out_path = out_dir / nazwa_pliku

            # Dopisz nagłówek "DANE FIKCYJNE"
            naglowek = (
                "<!-- DANE FIKCYJNE - do celów demonstracyjnych.\n"
                "     Zero podobieństwa do rzeczywistych firm/osób.\n"
                f"     Wygenerowano {datetime.now():%Y-%m-%d %H:%M:%S} "
                f"(seed={seed}, wariant {i + 1}). -->\n\n"
            )
            out_path.write_text(naglowek + tekst, encoding="utf-8")

            # Walidacja pułapek
            pulapki = zwaliduj_pulapki(tekst, nazwa_pliku)
            suma_pulapek += pulapki

            stats["wygenerowane"] += 1
            logger.info(
                "  [%3d/%3d] %s (pułapki: %d/%d)",
                stats["wygenerowane"], liczba_wariantow,
                nazwa_pliku, pulapki, len(PULAPKI_SLOWA_KLUCZOWE),
            )

    if stats["wygenerowane"] > 0:
        stats["pulapki_sredna"] = suma_pulapek / stats["wygenerowane"]

    return stats


# ============================================================================
# CLI
# ============================================================================

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generator wariantów fikcyjnych umów budowlanych (demo RAG)",
    )
    parser.add_argument(
        "--seed", type=int, default=42,
        help="Seed dla random (reprodukowalność). Default: 42",
    )
    parser.add_argument(
        "--count", type=int, default=50,
        help="Liczba umów do wygenerowania. Default: 50",
    )
    parser.add_argument(
        "--out", type=Path,
        default=Path(__file__).parent.parent / "2_umowy_wygenerowane",
        help="Folder wyjściowy. Default: ../2_umowy_wygenerowane/",
    )
    parser.add_argument(
        "--szablony", type=Path,
        default=Path(__file__).parent / "szablony",
        help="Folder z szablonami .md. Default: ./szablony/",
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true",
        help="Włącz debug logging",
    )

    args = parser.parse_args()
    setup_logger(args.verbose)

    logger.info("=" * 60)
    logger.info("Generator umów budowlanych (demo RAG)")
    logger.info("=" * 60)
    logger.info("Seed:      %d", args.seed)
    logger.info("Count:     %d", args.count)
    logger.info("Szablony:  %s", args.szablony.resolve())
    logger.info("Out:       %s", args.out.resolve())
    logger.info("-" * 60)

    if not args.szablony.exists():
        logger.error("Folder szablonów nie istnieje: %s", args.szablony)
        return 2

    stats = generuj_umowy(
        szablony_dir=args.szablony,
        out_dir=args.out,
        liczba_wariantow=args.count,
        seed=args.seed,
    )

    logger.info("-" * 60)
    logger.info("GOTOWE. Statystyki:")
    logger.info("  wygenerowane:          %d / %d", stats["wygenerowane"], args.count)
    logger.info("  szablony:              %d", stats["szablony"])
    logger.info("  brakujące placeholdery: %d (łącznie)", stats["brakujace_placeholdery"])
    logger.info("  pułapki (średnia):     %.1f / %d",
                stats["pulapki_sredna"], len(PULAPKI_SLOWA_KLUCZOWE))
    logger.info("=" * 60)

    return 0 if stats["wygenerowane"] == args.count else 1


if __name__ == "__main__":
    sys.exit(main())
