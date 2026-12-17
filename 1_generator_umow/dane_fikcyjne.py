# -*- coding: utf-8 -*-
"""
Słownik fikcyjnych danych do generatora umów budowlanych (demo RAG).

DANE FIKCYJNE - do celów demonstracyjnych, zero podobieństwa do rzeczywistych firm.
Wszystkie nazwy firm, osób, adresów i numerów (NIP, KRS, REGON) są wymyślone.
"""

# ---------------------------------------------------------------------------
# Firmy inwestorskie (strona zamawiająca w umowach z GW)
# ---------------------------------------------------------------------------
firmy_inwestorzy = [
    "Alfa Development sp. z o.o.",
    "Beta Properties S.A.",
    "Gamma Nieruchomości sp. z o.o.",
    "Delta Invest sp. z o.o.",
    "Epsilon Real Estate S.A.",
    "Zeta Capital Group sp. z o.o.",
    "Eta Holdings S.A.",
    "Theta Grupa Inwestycyjna sp. z o.o.",
    "Iota Development S.A.",
    "Kappa Property sp. z o.o.",
    "Lambda Invest Group sp. z o.o.",
    "My Nieruchomości S.A.",
    "Nu Real Estate sp. z o.o.",
    "Omikron Development sp. z o.o.",
    "Pi Holding S.A.",
]

# ---------------------------------------------------------------------------
# Firmy wykonawcze (GW, podwykonawcy)
# ---------------------------------------------------------------------------
firmy_wykonawcy = [
    "Budimar Konstrukcje sp. z o.o.",
    "Technobud S.A.",
    "Konstal-Bud sp. z o.o.",
    "Polbud Expert sp. z o.o.",
    "Mostbud Partner S.A.",
    "Budinvest Group sp. z o.o.",
    "Konstech-Bud sp. z o.o.",
    "Strata-Bud Konstrukcje sp. z o.o.",
    "Hochberg Budowa S.A.",
    "Skarpol Budownictwo sp. z o.o.",
    "Walbud Konstrukcje sp. z o.o.",
    "Unibau-Inwest S.A.",
    "Trasbud Infrastruktura sp. z o.o.",
    "Enermax Konstrukcje sp. z o.o.",
    "Instal-Bud sp. z o.o.",
]

# ---------------------------------------------------------------------------
# Biura projektowe / architektoniczne
# ---------------------------------------------------------------------------
firmy_projektanci = [
    "Pracownia Architektoniczna Nowe Formy sp. z o.o.",
    "Atelier Projekt sp. z o.o.",
    "Studio Architektury KIM sp. z o.o.",
    "Biuro Projektów Modulor sp. z o.o.",
    "Pracownia Linea Architekci sp. z o.o.",
    "Archiprojekt Grupa sp. z o.o.",
    "Metrum Pracownia Projektowa sp. z o.o.",
    "Spektrum Architekci sp. z o.o.",
    "Pracownia Octo sp. z o.o.",
    "Atelier Horyzont sp. z o.o.",
]

# ---------------------------------------------------------------------------
# Dostawcy materiałów budowlanych
# ---------------------------------------------------------------------------
firmy_dostawcy = [
    "Stalprofil Dystrybucja sp. z o.o.",
    "BetonPol Mix S.A.",
    "Centrum Stali Zbrojeniowej sp. z o.o.",
    "CementHurt sp. z o.o.",
    "Prefabet Konstrukcje S.A.",
    "Hurtownia Materiałów Budowlanych Bud-Mat sp. z o.o.",
    "Izopol Dystrybucja sp. z o.o.",
    "Termobud Materiały sp. z o.o.",
    "Ceramika-Hurt sp. z o.o.",
    "Metalbud Zbrojenia sp. z o.o.",
]

# ---------------------------------------------------------------------------
# Firmy nadzoru inwestorskiego
# ---------------------------------------------------------------------------
firmy_nadzor = [
    "Nadzory Budowlane Verifico sp. z o.o.",
    "Inspekt-Bud sp. z o.o.",
    "Pro-Inwest Nadzory sp. z o.o.",
    "Kontrola Jakości Budowlanej sp. z o.o.",
    "Inżynieria Nadzoru Verita-Pol sp. z o.o.",
    "Experto Nadzory Inwestorskie sp. z o.o.",
    "Audit-Bud Grupa sp. z o.o.",
    "Supervisor Polska sp. z o.o.",
]

# ---------------------------------------------------------------------------
# Miejscowości
# ---------------------------------------------------------------------------
miejscowosci = [
    "Warszawa", "Kraków", "Łódź", "Wrocław", "Poznań", "Gdańsk",
    "Katowice", "Lublin", "Białystok", "Rzeszów", "Szczecin", "Bydgoszcz",
    "Gdynia", "Toruń", "Kielce", "Olsztyn",
]

# ---------------------------------------------------------------------------
# Imiona i nazwiska reprezentantów
# ---------------------------------------------------------------------------
imiona_meskie = [
    "Jan", "Piotr", "Tomasz", "Krzysztof", "Michał", "Paweł",
    "Marcin", "Łukasz", "Mateusz", "Andrzej", "Adam", "Grzegorz",
    "Robert", "Jakub", "Dariusz",
]

imiona_zenskie = [
    "Anna", "Katarzyna", "Maria", "Magdalena", "Agnieszka", "Monika",
    "Ewa", "Joanna", "Dorota", "Barbara", "Aleksandra", "Natalia",
]

nazwiska = [
    "Kowalski", "Nowak", "Wójcik", "Kowalczyk", "Kamiński", "Lewandowski",
    "Zieliński", "Szymański", "Woźniak", "Dąbrowski", "Jankowski", "Mazur",
    "Pawlak", "Michalski", "Król", "Wieczorek", "Jabłoński", "Wróbel",
]

# Nazwiska zeńskie - forma żeńska (najpopularniejsze odmiany)
nazwiska_zenskie = [
    "Kowalska", "Nowak", "Wójcik", "Kowalczyk", "Kamińska", "Lewandowska",
    "Zielińska", "Szymańska", "Woźniak", "Dąbrowska", "Jankowska", "Mazur",
    "Pawlak", "Michalska", "Król", "Wieczorek", "Jabłońska", "Wróbel",
]

# ---------------------------------------------------------------------------
# Ulice
# ---------------------------------------------------------------------------
ulice = [
    "Nowogrodzka", "Słoneczna", "Lipowa", "Parkowa", "Przemysłowa",
    "Poznańska", "Krakowska", "Warszawska", "Wielicka", "Grunwaldzka",
    "Piastowska", "Jagiellońska", "Mickiewicza", "Słowackiego",
    "Sienkiewicza", "Reymonta", "Konopnickiej", "Kościuszki",
    "Piłsudskiego", "Marszałkowska", "Legionów", "Okrzei",
]

# ---------------------------------------------------------------------------
# Typy inwestycji
# ---------------------------------------------------------------------------
typy_inwestycji = [
    "budynek biurowy klasy A",
    "osiedle mieszkaniowe wielorodzinne",
    "hala produkcyjna z zapleczem socjalnym",
    "centrum handlowo-usługowe",
    "magazyn logistyczny wysokiego składowania",
    "hotel z zapleczem konferencyjnym",
    "apartamentowiec",
    "budynek użyteczności publicznej",
    "budynek mieszkalny wielorodzinny z usługami w parterze",
    "park logistyczny",
]

# ---------------------------------------------------------------------------
# Zakresy robót podwykonawczych
# ---------------------------------------------------------------------------
przedmioty_robot = [
    "robót konstrukcyjnych żelbetowych (fundamenty, stropy, słupy)",
    "robót instalacyjnych sanitarnych (wod-kan, c.o., wentylacja)",
    "robót elektrycznych i teletechnicznych",
    "robót wykończeniowych (tynki, posadzki, malowanie)",
    "robót elewacyjnych z systemem ETICS",
    "robót dachowych z pokryciem i obróbkami blacharskimi",
    "robót ziemnych i fundamentowych z zabezpieczeniem wykopu",
    "montażu konstrukcji stalowej dachu",
    "stolarki okiennej i drzwiowej zewnętrznej",
    "izolacji przeciwwilgociowych i termicznych",
]

wylaczenia_zakresu = [
    "roboty instalacji elektrycznej, wentylacji mechanicznej oraz wyposażenia technologicznego",
    "roboty wykończeniowe wnętrz oraz dostawa i montaż mebli",
    "roboty drogowe oraz zagospodarowanie terenu",
    "montaż urządzeń technologicznych oraz dźwigów osobowych",
    "dostawa i montaż stolarki okiennej aluminiowej",
]

# ---------------------------------------------------------------------------
# Stanowiska reprezentantów
# ---------------------------------------------------------------------------
stanowiska = [
    "Prezes Zarządu",
    "Wiceprezes Zarządu",
    "Członek Zarządu",
    "Dyrektor Operacyjny",
    "Dyrektor ds. Realizacji",
    "Prokurent Samoistny",
    "Pełnomocnik Zarządu",
]

# ---------------------------------------------------------------------------
# Formy zabezpieczenia
# ---------------------------------------------------------------------------
formy_zabezpieczenia = [
    "gwarancji bankowej",
    "gwarancji ubezpieczeniowej",
    "kaucji gotówkowej na rachunku bankowym",
    "weksla in blanco z deklaracją wekslową",
]

# ---------------------------------------------------------------------------
# Instalacje - listy do szablonu 02
# ---------------------------------------------------------------------------
instalacje_listy = [
    "elektryczna, wod-kan, c.o., wentylacja mechaniczna, teletechniczna",
    "sanitarne, elektryczne, niskoprądowe, HVAC, PPOŻ",
    "elektryczne (SN + NN), wentylacja i klimatyzacja, wod-kan, c.o., BMS",
    "instalacje sanitarne, elektryczne, SAP, DSO, CCTV, kontroli dostępu",
]

# ---------------------------------------------------------------------------
# Metody delay analysis (do umów inwestor-GW)
# ---------------------------------------------------------------------------
metody_delay_analysis = [
    "Time Impact Analysis (TIA) zgodnie z protokołem SCL",
    "As-Planned vs As-Built",
    "Windows Analysis z oknami miesięcznymi",
    "Collapsed As-Built",
]

# ---------------------------------------------------------------------------
# Dodatkowe wyłączenia gwarancji (do pułapek)
# ---------------------------------------------------------------------------
dodatkowe_wylaczenia_gwarancji = [
    "wad powstałych na skutek działania sił wyższych (powódź, pożar, huragan)",
    "wad związanych z normalnym zużyciem eksploatacyjnym elementów wykończeniowych",
    "uszkodzeń powstałych w trakcie prac modernizacyjnych wykonanych przez Zamawiającego po odbiorze",
    "wad wynikających z projektu dostarczonego przez Zamawiającego",
    "wad powstałych w wyniku stosowania obiektu niezgodnie z jego przeznaczeniem",
]

# ---------------------------------------------------------------------------
# Właściwości sądów / sporów
# ---------------------------------------------------------------------------
wlasciwosci_sadu = [
    "Generalnego Wykonawcy",
    "Zamawiającego",
    "Podwykonawcy",
    "Inwestora",
]
