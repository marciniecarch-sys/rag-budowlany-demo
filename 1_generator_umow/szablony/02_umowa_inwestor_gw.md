# UMOWA O GENERALNE WYKONAWSTWO
# Kontrakt główny nr {{NUMER_UMOWY}}

zawarta w dniu **{{DATA_ZAWARCIA}}** w **{{MIASTO_ZAWARCIA}}**, pomiędzy:

**{{NAZWA_INWESTORA}}** z siedzibą w {{ADRES_INWESTORA}}, wpisaną do rejestru przedsiębiorców KRS pod numerem {{KRS_INWESTORA}}, NIP: {{NIP_INWESTORA}}, REGON: {{REGON_INWESTORA}}, kapitał zakładowy: {{KAPITAL_INWESTORA}}, reprezentowaną przez:

- {{OSOBA_INWESTORA_1}} — {{STANOWISKO_INWESTORA_1}}
- {{OSOBA_INWESTORA_2}} — {{STANOWISKO_INWESTORA_2}}

zwaną dalej **"Inwestorem"** lub **"Zamawiającym"**,

a

**{{NAZWA_GW}}** z siedzibą w {{ADRES_GW}}, KRS: {{KRS_GW}}, NIP: {{NIP_GW}}, REGON: {{REGON_GW}}, reprezentowaną przez:

- {{OSOBA_GW_1}} — {{STANOWISKO_GW_1}}

zwaną dalej **"Generalnym Wykonawcą"** lub **"GW"**,

łącznie zwanymi dalej **"Stronami"**.

---

## § 1. PRZEDMIOT KONTRAKTU

1. Inwestor powierza, a GW przyjmuje do kompleksowej realizacji inwestycję pn.: **"{{NAZWA_INWESTYCJI}}"** zlokalizowaną przy {{ADRES_INWESTYCJI}}, w {{MIASTO_INWESTYCJI}}, obejmującą:

   - **wybudowanie** obiektu o parametrach: {{PARAMETRY_OBIEKTU}} (kubatura: {{KUBATURA}} m³, powierzchnia użytkowa: {{POW_UZYTKOWA}} m²),
   - **wyposażenie** obiektu w instalacje: {{INSTALACJE_LISTA}},
   - **uzyskanie pozwoleń** użytkowania oraz odbiorów technicznych.

2. Wykonanie przedmiotu Umowy obejmuje realizację systemu **"pod klucz"** z wyłączeniem wyposażenia ruchomego ustalonego odrębną umową.

3. **Zakres projektowania**: GW {{PROJEKTUJE_CZY_NIE}} projekt wykonawczy w oparciu o udostępniony projekt budowlany. W przypadku projektowania wykonawczego przez GW, GW przejmuje odpowiedzialność projektanta za prawidłowość rozwiązań technicznych w tym zakresie (§ 15 ust. 4).

4. **Warunki geotechniczne**: podstawą kalkulacji oferty jest dokumentacja geologiczno-inżynierska stanowiąca Załącznik nr 5. W przypadku **różniących się warunków** stwierdzonych w trakcie robót ziemnych, GW zgłosi roszczenie zgodnie z § 11 (procedura claim) — pod warunkiem zgłoszenia w terminie **{{DNI_ZGLOSZENIE_WARUNKOW_GEO}} dni** od ich wykrycia.

---

## § 2. HARMONOGRAM I KAMIENIE MILOWE

1. Czas realizacji inwestycji: **{{DNI_REALIZACJI}} dni kalendarzowych** od daty przekazania placu budowy, nie wcześniej niż **{{DATA_ROZPOCZECIA}}** i nie później niż **{{DATA_ZAKONCZENIA}}**.

2. **Kamienie milowe (Milestones)**:

   | Milestone | Opis | Termin | Wartość etapu |
   |---|---|---|---|
   | M1 | Zakończenie stanu zerowego | {{M1_DATA}} | {{M1_WARTOSC}} |
   | M2 | Zakończenie stanu surowego otwartego | {{M2_DATA}} | {{M2_WARTOSC}} |
   | M3 | Zakończenie stanu surowego zamkniętego | {{M3_DATA}} | {{M3_WARTOSC}} |
   | M4 | Instalacje — etap I | {{M4_DATA}} | {{M4_WARTOSC}} |
   | M5 | Instalacje — etap II + próby szczelności | {{M5_DATA}} | {{M5_WARTOSC}} |
   | M6 | Prace wykończeniowe | {{M6_DATA}} | {{M6_WARTOSC}} |
   | M7 | Odbiór techniczny + usunięcie usterek | {{M7_DATA}} | {{M7_WARTOSC}} |

3. **Metoda analizy opóźnień**: w przypadku sporu o przyczynę i skutki opóźnień, stosowana jest metoda **{{METODA_DELAY_ANALYSIS}}** (np. Time Impact Analysis / Collapsed As-Built / Windows Analysis).

4. **Concurrent delay** (opóźnienia współbieżne): w przypadku, gdy zwłoka jest spowodowana zarówno przez Zamawiającego, jak i GW, kara umowna z tytułu opóźnienia nie jest naliczana, ale Zamawiający nie jest zobowiązany do rekompensaty kosztów ogólnych GW za ten okres.

5. **Punkt odniesienia dla kar**: wyznaczone są dwa poziomy kar — kara **z tytułu opóźnienia danego milestone'u** (§ 10 ust. 3) oraz kara **z tytułu opóźnienia odbioru końcowego** (§ 10 ust. 1). Kary te są niezależne i mogą być naliczane łącznie.

---

## § 3. WYNAGRODZENIE I WALORYZACJA

1. Wynagrodzenie GW wynosi: **{{KWOTA_NETTO}} netto** + VAT {{STAWKA_VAT}}%, tj. **{{KWOTA_BRUTTO}} brutto** (słownie: {{KWOTA_BRUTTO_SLOWNIE_TEKST}}).

2. **Charakter wynagrodzenia**: wynagrodzenie jest **{{TYP_WYNAGRODZENIA}}** (ryczałtowe / kosztorysowe / mieszane w proporcji {{PROPORCJA_RYCZALT_KOSZTORYS}}).

3. **Formuła waloryzacji** (Price Fluctuation): w przypadku wzrostu wskaźnika cen produkcji budowlanej (CPI-budownictwo wg GUS) o więcej niż **{{PROCENT_CPI_PROG}}%** względem miesiąca zawarcia Umowy, wynagrodzenie **pozostałych do wykonania robót** podlega waloryzacji wg wzoru:

   `W_nowe = W_bazowe × (1 + (CPI_bieżące - CPI_bazowe) / CPI_bazowe × k)`

   gdzie `k = {{WSPOLCZYNNIK_WALORYZACJI}}` (współczynnik wrażliwości, zwykle 0.5-0.8).

4. **Limit waloryzacji**: łączna kwota waloryzacji nie może przekroczyć **{{PROCENT_MAX_WALORYZACJI}}% wynagrodzenia pierwotnego**.

5. **Waloryzacja asymetryczna**: formuła z ust. 3 stosowana jest **wyłącznie przy wzroście CPI** — nie przewiduje się obniżenia wynagrodzenia w przypadku spadku indeksu.

6. **Fluktuacje kursów walutowych**: wynagrodzenie jest wyrażone w PLN i nie podlega korekcie z tytułu zmian kursów walut, chyba że projekt przewiduje istotny import materiałów (powyżej {{PROCENT_IMPORTU}}% wartości kontraktu) — wówczas Strony renegocjują w razie zmiany kursu EUR/PLN o więcej niż {{PROCENT_FLUKTUACJI_EUR}}%.

---

## § 4. PŁATNOŚCI I WYCENY OKRESOWE

1. **Wyceny okresowe (Interim Valuations)**: GW przedkłada Inwestorowi wycenę okresową co **{{OKRES_WYCEN}} dni** (zwykle miesięcznie). Wycena zawiera:
   - szczegółowe zestawienie wykonanych robót,
   - fotografie potwierdzające postęp,
   - zestawienie materiałów składowanych na placu budowy (z fakturami).

2. **Zatwierdzenie wyceny**: Inwestor zatwierdza wycenę w terminie **{{DNI_ZATWIERDZENIA_WYCENY}} dni** od jej otrzymania. Brak odpowiedzi w terminie **{{DNI_MILCZACEGO_ZATWIERDZENIA}} dni** oznacza milczące zatwierdzenie — z wyjątkiem wyceny końcowej (odbiór ostateczny).

3. **Faktura częściowa**: po zatwierdzeniu wyceny, GW wystawia fakturę, płatną w terminie **{{TERMIN_PLATNOSCI}} dni**.

4. **Retencja (Retention)**: Inwestor potrąca retencję w wysokości **{{PROCENT_RETENCJI}}%** z każdej faktury częściowej. Retencja zwalnia się:
   - 50% retencji — po odbiorze końcowym,
   - 50% retencji — po upływie okresu gwarancji.

5. **Advance Payment (zaliczka)**: Inwestor wypłaca zaliczkę w wysokości **{{PROCENT_ZALICZKI}}%** wynagrodzenia brutto w terminie 14 dni od zawarcia Umowy, po przedłożeniu przez GW gwarancji zwrotu zaliczki (§ 5). Zaliczka rozliczana jest proporcjonalnie z każdej faktury częściowej.

6. **Łańcuch płatności podwykonawcom**: GW zobowiązuje się do terminowej zapłaty swoim podwykonawcom. W przypadku stwierdzenia braku zapłaty, Inwestor uprawniony jest do wstrzymania płatności GW do wysokości zaległości wobec podwykonawców (prawo joint-check / direct payment).

---

## § 5. GWARANCJE (3 rodzaje)

1. **Performance Bond** (gwarancja należytego wykonania) — **{{PROCENT_PB}}%** wynagrodzenia brutto, obowiązuje do odbioru końcowego + {{MIESIACE_PB_PO_ODBIORZE}} miesięcy.

2. **Advance Payment Guarantee** (gwarancja zwrotu zaliczki) — równa kwocie wypłaconej zaliczki, obniżana proporcjonalnie wraz z rozliczeniem zaliczki.

3. **Retention Bond** (gwarancja wartości retencji) — alternatywa dla potrącania retencji z faktur; na wniosek GW, Inwestor zwalnia pełną kwotę faktury, a w zamian GW wystawia gwarancję na kwotę retencji.

4. **Forma gwarancji**: dopuszczalne są wyłącznie gwarancje bankowe lub ubezpieczeniowe wystawione przez instytucje z listy akceptowanych banków/ubezpieczycieli (Załącznik nr 6).

5. **Wygaśnięcie gwarancji — automatyczna konwersja**: w przypadku, gdy gwarancja wygaśnie bez przedłużenia co najmniej **{{DNI_PRZED_WYGASNIECIEM_GWARANCJI}} dni przed terminem**, Inwestor **uprawniony jest do:**
   - jednostronnego pobrania pełnej kwoty gwarancji,
   - konwersji na gotówkową formę zabezpieczenia potrącaną z najbliższych faktur.

---

## § 6. ZMIANY ZAKRESU (Variation Orders)

1. **Prawo do zmian**: Inwestor zastrzega sobie prawo do wprowadzania zmian zakresu robót (variations) w zakresie do **{{PROCENT_VARIATIONS}}%** wartości kontraktu, bez prawa GW do odstąpienia od Umowy.

2. **Procedura zmiany**:
   - Inwestor doręcza GW pisemne **Variation Order (VO)**,
   - GW w terminie **{{DNI_WYCENA_VO}} dni** przedstawia wycenę i wpływ na harmonogram,
   - Strony negocjują wycenę przez max **{{DNI_NEGOCJACJE_VO}} dni**,
   - **Instrukcja wykonania**: jeśli nie ma porozumienia, Inwestor może wydać polecenie wykonania zmiany, a kwestia ceny jest rozstrzygana przez Dispute Adjudication Board (§ 12).

3. **Zmiana na niekorzyść GW**: zmiany zmniejszające zakres nie uprawniają GW do rekompensaty utraconego zysku, z wyjątkiem redukcji przekraczającej **{{PROCENT_REDUKCJI_BEZ_REKOMPENSATY}}%** wartości pierwotnej.

4. **Wyłączenie prawa Inwestora**: Inwestor nie może wprowadzać zmian, które:
   - zmieniają charakter lub przeznaczenie obiektu,
   - przekraczają łącznie {{PROCENT_MAX_VARIATIONS}}% wartości kontraktu.

---

## § 7. ROSZCZENIA (Claims)

1. **Procedura roszczeniowa (FIDIC-style)**:

   a) **Powiadomienie o roszczeniu (Notice of Claim)**: GW zobowiązany jest powiadomić Inwestora o okoliczności dającej podstawę do roszczenia w terminie **{{DNI_NOTICE_CLAIM}} dni** od jej wystąpienia lub od dnia, w którym powinien był ją rozpoznać, pod **rygorem utraty prawa do roszczenia**.

   b) **Pełne zgłoszenie roszczenia**: w terminie **{{DNI_PELNE_ROSZCZENIE}} dni** od Notice, GW przedkłada pełną dokumentację roszczenia zawierającą: podstawę prawną, dowody, wyliczenie kwoty, wpływ na harmonogram.

   c) **Decyzja Inwestora**: Inwestor w terminie **{{DNI_DECYZJA_INWESTORA}} dni** od otrzymania pełnego zgłoszenia podejmuje decyzję. Brak decyzji w tym terminie oznacza **odmowę**.

   d) **Odwołanie**: GW ma prawo do skierowania sprawy do Dispute Adjudication Board (§ 12) w terminie **{{DNI_ODWOLANIE_DAB}} dni** od decyzji odmownej lub od upływu terminu na decyzję.

2. **Typowe podstawy roszczeń**:
   - różniące się warunki geotechniczne (§ 1 ust. 4),
   - opóźnienia Inwestora w przekazaniu placu lub dokumentacji,
   - zmiany prawa po dacie zawarcia Umowy (Change in Law),
   - siła wyższa,
   - działania innych wykonawców na placu budowy wpływające na GW.

3. **Roszczenia o kompensację kosztów ogólnych**: w przypadku opóźnienia nie z winy GW, Inwestor rekompensuje GW koszty ogólne w stawce **{{STAWKA_DZIENNA_KOSZTOW}} zł/dzień** opóźnienia.

---

## § 8. ODBIORY

1. **Odbiór techniczny (Taking Over)**: dokonywany po zgłoszeniu GW. Inwestor wyznacza komisję odbiorową, która w terminie **{{DNI_ODBIORU_TECHNICZNEGO}} dni** dokonuje odbioru.

2. **Lista usterek (Snagging List)**: przy odbiorze technicznym sporządzana jest lista usterek. Wyróżnia się:
   - **usterki istotne** — blokujące odbiór,
   - **usterki drobne** — nie blokują odbioru, podlegają usunięciu w ciągu {{DNI_USUNIECIA_USTEREK}} dni.

3. **Odbiór końcowy (Final Completion)**: następuje po usunięciu wszystkich usterek z listy snagging oraz po uzyskaniu pozwolenia na użytkowanie.

4. **Warunkowy odbiór techniczny**: w przypadku usterek drobnych, odbiór techniczny może być dokonany warunkowo — z zastrzeżeniem usunięcia usterek i prawem Inwestora do potrącenia kosztów usunięcia zastępczego.

---

## § 9. GWARANCJA JAKOŚCI

1. **Okres gwarancji (Defects Notification Period)**: **{{OKRES_GWARANCJI}} miesięcy** od daty odbioru końcowego.

2. **Okres rękojmi**: **{{OKRES_REKOJMI}} miesięcy** od daty odbioru końcowego.

3. **Odpowiedzialność za konstrukcję**: za wady konstrukcyjne (nośność, stateczność) GW odpowiada przez **{{OKRES_WAD_KONSTRUKCJI}} lat** od odbioru.

4. **Okres gwarancji szczególnej**:

   | Element | Okres |
   |---|---|
   | Hydroizolacje | {{OKRES_HYDROIZOLACJE}} miesięcy |
   | Pokrycia dachowe | {{OKRES_POKRYCIA}} miesięcy |
   | Elewacje wentylowane | {{OKRES_ELEWACJE}} miesięcy |
   | Powłoki malarskie | {{OKRES_MALARSKIE}} miesięcy |
   | Instalacje — prace | {{OKRES_INSTALACJE_PRACE}} miesięcy |
   | Instalacje — materiały | gwarancja producenta |

5. **Czas reakcji na wadę**: GW przystąpi do usunięcia wady w terminie **{{GODZINY_REAKCJI}}h** od zgłoszenia dla wad awaryjnych i **{{DNI_REAKCJI_NORMALNE}} dni** dla wad pozostałych.

6. **Wykonanie zastępcze**: jeśli GW nie usunie wady w terminie, Inwestor może zlecić usunięcie podmiotowi trzeciemu na koszt GW, potrącając kwoty z retencji lub dochodząc z Performance Bond.

---

## § 10. KARY UMOWNE

1. **Opóźnienie odbioru końcowego**: **{{PROCENT_KARY_OPOZNIENIE}}%** wynagrodzenia brutto za każdy dzień, max **{{MAX_PROCENT_KARY}}%** wynagrodzenia brutto.

2. **Opóźnienie usunięcia usterek po odbiorze**: **{{KWOTA_KARA_USTERKA}} zł** za każdy dzień i każdą nieusunięta usterkę (nie podlega limitowi łącznemu kar z ust. 1).

3. **Opóźnienie kamieni milowych**: **{{KWOTA_KARA_MILESTONE}} zł** za każdy dzień dla każdego z milestones M1-M6 (M7 objęty jest karą z ust. 1). **Kary za milestones nie są rekompensowane przy milestones następnych** — czyli opóźnienie M2 nie znika nawet jeśli M3 zakończono w terminie.

4. **Niewłaściwa jakość (np. negatywny odbiór prób szczelności)**: **{{KWOTA_KARA_JAKOSC}} zł** za każdy przypadek.

5. **Naruszenie klauzuli anti-corruption lub sanctions**: **{{PROCENT_KARY_ANTI}}%** wynagrodzenia brutto (do § 17).

6. **Łączny limit kar**: łączna suma kar z ust. 1-4 nie może przekroczyć **{{MAX_PROCENT_KARY_LACZNY}}%** wynagrodzenia brutto. Osiągnięcie limitu uprawnia Inwestora do odstąpienia od Umowy.

---

## § 11. SIŁA WYŻSZA

1. Za siłę wyższą uznaje się zdarzenia zewnętrzne, nieprzewidywalne i niemożliwe do zapobieżenia, obejmujące w szczególności:
   - klęski żywiołowe (powodzie, trzęsienia ziemi, huragany),
   - wojnę, zamieszki, strajki powszechne,
   - pandemie klasyfikowane przez WHO jako PHEIC,
   - akty terroryzmu,
   - decyzje władz publicznych wprowadzające ograniczenia uniemożliwiające realizację.

2. **Wyłączenie z siły wyższej**:
   - strajki w przedsiębiorstwie jednej ze Stron,
   - niewypłacalność jednej ze Stron,
   - normalne warunki atmosferyczne (sezonowe opady, mrozy w okresie zimowym),
   - brak dostępności materiałów z przyczyn ekonomicznych.

3. **Procedura**: Strona dotknięta siłą wyższą zawiadamia drugą Stronę w terminie **{{DNI_NOTICE_FM}} dni** z dokumentacją potwierdzającą.

4. **Skutki**: siła wyższa trwająca ponad **{{DNI_FM_DO_ODSTAPIENIA}} dni** uprawnia każdą ze Stron do odstąpienia od Umowy z rozliczeniem wykonanego zakresu.

---

## § 12. DISPUTE ADJUDICATION BOARD (DAB)

1. **Powołanie**: Strony powołują niezależny **Dispute Adjudication Board (Rada Rozjemcza)** składający się z **{{LICZBA_CZLONKOW_DAB}} członków** (1 lub 3).

2. **Procedura**:
   - skierowanie sprawy do DAB w terminie **{{DNI_DO_DAB}} dni** od zaistnienia sporu,
   - DAB wydaje decyzję w terminie **{{DNI_DECYZJA_DAB}} dni** od otrzymania sprawy,
   - decyzja DAB jest **wiążąca** dla Stron do czasu ewentualnego rozstrzygnięcia sądu.

3. **Skutki**: Strony zobowiązane są do wykonania decyzji DAB w terminie **{{DNI_WYKONANIA_DAB}} dni**, nawet jeśli nie zgadzają się z nią.

4. **Odwołanie**: niezadowolona Strona ma **{{DNI_ODWOLANIE_SAD}} dni** na skierowanie sprawy do sądu powszechnego lub arbitrażu (§ 18).

---

## § 13. ODSTĄPIENIE OD UMOWY

1. Inwestor może odstąpić w przypadku:
   - osiągnięcia limitu łącznego kar (§ 10 ust. 6),
   - rażącego naruszenia obowiązków BHP,
   - upadłości / likwidacji GW,
   - utraty przez GW uprawnień do wykonywania działalności,
   - **Material Adverse Change**: istotnej negatywnej zmiany sytuacji finansowej GW (obniżenie ratingu, utrata kluczowych aktywów, obniżenie wskaźnika płynności poniżej {{WSKAZNIK_PLYNNOSCI}}).

2. GW może odstąpić w przypadku:
   - opóźnienia Inwestora w płatnościach przekraczającego **{{DNI_OPOZNIENIA_PLATNOSCI}} dni** dla co najmniej **3 kolejnych faktur**,
   - zawieszenia robót przez Inwestora na okres powyżej **{{DNI_ZAWIESZENIA_DO_ODSTAPIENIA}} dni**,
   - istotnej zmiany prawa czyniącej realizację ekonomicznie niemożliwą.

3. **Procedura "dwustopniowa"**: przed odstąpieniem Strona zobowiązana jest do pisemnego wezwania do usunięcia naruszeń w terminie **{{DNI_NA_USUNIECIE_NARUSZEN}} dni**.

---

## § 14. UBEZPIECZENIA (CAR/EAR/ALOP)

1. **CAR (Contractors All Risks)** — ryzyka wszystkie na placu budowy; suma gwarancyjna: **{{SUMA_CAR}}**.

2. **EAR (Erection All Risks)** — dla robót montażowych; suma: **{{SUMA_EAR}}**.

3. **ALOP (Advance Loss of Profits)** — ubezpieczenie utraconego zysku Inwestora wskutek opóźnienia; suma: **{{SUMA_ALOP}}**.

4. **OC Inwestora**: GW ubezpieczy odpowiedzialność cywilną z sumą gwarancyjną **{{SUMA_OC}}**.

5. **Franszyza**: max **{{KWOTA_FRANSZYZY_GW}}** zł na szkodę.

6. **Beneficjent**: Inwestor jest beneficjentem polis na zasadzie wspólnego beneficjenta.

---

## § 15. ODPOWIEDZIALNOŚĆ PROJEKTOWA

1. **Zakres odpowiedzialności GW**: GW odpowiada za zgodność wykonania z dokumentacją projektową oraz za rozwiązania projektu wykonawczego (jeśli projektuje — § 1 ust. 3).

2. **Zakres odpowiedzialności Inwestora**: Inwestor odpowiada za projekt budowlany i uzyskanie pozwolenia na budowę.

3. **Odpowiedzialność projektanta Inwestora**: w przypadku stwierdzenia błędów projektowych, Inwestor przekazuje GW instrukcje naprawcze i pokrywa koszty poprawek, pod warunkiem zgłoszenia przez GW w ramach procedury claim (§ 7).

4. **GW jako projektant wykonawczy**: jeśli GW projektuje — GW przejmuje odpowiedzialność projektanta za rozwiązania wykonawcze (w tym Odpowiedzialność Zawodową Architekta z ubezpieczeniem).

---

## § 16. ESG / ZRÓWNOWAŻONY ROZWÓJ

1. **Cel emisyjny**: GW zobowiązuje się do utrzymania śladu węglowego projektu poniżej **{{EMISJE_CO2_LIMIT}} kg CO2/m² powierzchni użytkowej** (raport na odbiorze końcowym).

2. **Recykling odpadów**: minimum **{{PROCENT_RECYKLINGU}}%** odpadów budowlanych podlega recyklingowi (dokumenty karty odpadów).

3. **Materiały z certyfikatami**: minimum **{{PROCENT_MATERIALOW_FSC}}%** wartości materiałów drewnianych posiada certyfikaty FSC lub równoważne.

4. **Kary ESG**: niewywiązanie się z celów ESG = kara **{{KWOTA_KARA_ESG}} zł** za każdy % odchylenia od celu.

---

## § 17. ANTI-CORRUPTION / SANCTIONS

1. GW oświadcza, że nie jest objęty sankcjami (UE, USA, ONZ) i będzie przestrzegał zasad przeciwdziałania korupcji (zgodnie z Konwencją OECD, UKBA, FCPA).

2. Zakaz subcontractingu podmiotom z listy sankcyjnej lub bez due diligence.

3. **Prawo audytu**: Inwestor ma prawo audytu procedur anti-corruption u GW z 14-dniowym wyprzedzeniem.

4. Naruszenie klauzul anti-corruption = odstąpienie natychmiastowe + kara 10% wynagrodzenia (§ 10 ust. 5).

---

## § 18. PRAWO WŁAŚCIWE I SPORY

1. Prawem właściwym jest prawo polskie.

2. Spory nierozstrzygnięte w DAB (§ 12) rozpatrywane są przez **{{WLASCIWOSC_SPOROW}}** (sąd powszechny właściwy dla siedziby Inwestora / arbitraż SAKIG / arbitraż Lewiatan).

---

### PODPISY STRON

**INWESTOR:**

......................................
{{OSOBA_INWESTORA_1}} — {{STANOWISKO_INWESTORA_1}}

......................................
{{OSOBA_INWESTORA_2}} — {{STANOWISKO_INWESTORA_2}}

[Pieczęć {{NAZWA_INWESTORA}}]

---

**GENERALNY WYKONAWCA:**

......................................
{{OSOBA_GW_1}} — {{STANOWISKO_GW_1}}

[Pieczęć {{NAZWA_GW}}]

---

<sub>Umowa zawarta w {{MIASTO_ZAWARCIA}}, dnia {{DATA_ZAWARCIA}}. Egzemplarz nr {{NUMER_EGZEMPLARZA}}/{{LICZBA_EGZEMPLARZY}}.</sub>

---

## 🎯 Lista pułapek w tym wzorcu

Pułapek łącznie: **15**. Umowa Inwestor ↔ GW jest wzorowana na FIDIC — pułapki to głównie klauzule które w oryginalnym FIDIC są neutralne, ale tutaj przerzucone asymetrycznie na stronę Wykonawcy.

### Pułapka 1 — Różniące się warunki geotechniczne pod rygorem utraty
- **Lokalizacja:** § 1 ust. 4
- **Kategoria:** 🟢 TERMINOWE
- **Opis:** GW ma prawo zgłosić roszczenie z tytułu różniących się warunków geotechnicznych wyłącznie po zgłoszeniu w terminie X dni od wykrycia. Brak zgłoszenia w tym krótkim terminie oznacza pełną utratę roszczenia, niezależnie od rzeczywistej skali problemu.
- **Konsekwencja:** W praktyce — GW odkrywa odmienne warstwy gruntu podczas wykopów, ale nie zdąży z sformalizowanym Notice of Claim i ponosi pełen koszt dodatkowych robót ziemnych i konstrukcyjnych.
- **Podstawa prawna oceny:** KC art. 119 (zakaz skracania terminów przedawnienia czynnością prawną) / FIDIC Red Book sub-clause 4.12 (Unforeseeable Physical Conditions)

### Pułapka 2 — Concurrent delay bez rekompensaty kosztów ogólnych
- **Lokalizacja:** § 2 ust. 4
- **Kategoria:** 🟠 RYZYKOWNE ASYMETRYCZNE
- **Opis:** Przy opóźnieniu współbieżnym (wina Zamawiającego i GW jednocześnie) kara umowna nie jest naliczana, ale Zamawiający nie jest zobowiązany do rekompensaty kosztów ogólnych GW za ten okres. Asymetria: Zamawiający nie płaci kary, ale też nie zwraca GW rzeczywistych kosztów utrzymania placu.
- **Konsekwencja:** GW ponosi koszty ogólne (dyrekcja budowy, zaplecze, sprzęt, nadzory) przez okres opóźnienia — często setki tysięcy zł — i nie ma prawa regresu, mimo że część winy leży po stronie Inwestora.
- **Podstawa prawna oceny:** KC art. 471 (odpowiedzialność za szkodę) / FIDIC Red Book sub-clause 8.5 (apportionable delays)

### Pułapka 3 — Dwa poziomy kar naliczane łącznie (kumulacja)
- **Lokalizacja:** § 2 ust. 5 (w połączeniu z § 10 ust. 1 i ust. 3)
- **Kategoria:** 🟠 RYZYKOWNE ASYMETRYCZNE
- **Opis:** Wyznaczone są dwa niezależne poziomy kar — za opóźnienie każdego z milestones M1-M6 oraz za opóźnienie odbioru końcowego M7. Umowa wprost stanowi, że kary te mogą być naliczane łącznie, bez wzajemnego rozliczenia.
- **Konsekwencja:** GW spóźnia się o 20 dni z M2, ale nadrabia na późniejszych etapach i oddaje projekt w terminie — nadal płaci karę za M2 plus pełne kary za każdy inny spóźniony milestone, co może dać wielokrotność kary końcowej.
- **Podstawa prawna oceny:** KC art. 484 § 2 (miarkowanie kary umownej) / FIDIC Red Book sub-clause 8.7

### Pułapka 4 — Waloryzacja asymetryczna (tylko w górę)
- **Lokalizacja:** § 3 ust. 5
- **Kategoria:** 🟠 RYZYKOWNE ASYMETRYCZNE
- **Opis:** Formuła waloryzacji CPI działa wyłącznie przy wzroście indeksu — brak przewidzianego obniżenia wynagrodzenia w przypadku spadku CPI. Jednokierunkowa klauzula rebus sic stantibus przerzucająca całe ryzyko deflacji/stabilizacji na Inwestora, ale tylko pozornie.
- **Konsekwencja:** W kontekście FIDIC klauzula wygląda na korzystną dla GW, ale w rzeczywistości GW płaci za nią ukrytą składkę w cenie bazowej (ryzyko inflacji już wliczone w ryczałt), więc Inwestor podwójnie się zabezpiecza.
- **Podstawa prawna oceny:** KC art. 353¹ (zasada swobody umów i jej granice — nierównowaga) / KC art. 357¹ (rebus sic stantibus)

### Pułapka 5 — Fluktuacje kursów tylko przy progu importu
- **Lokalizacja:** § 3 ust. 6
- **Kategoria:** 🟠 RYZYKOWNE ASYMETRYCZNE
- **Opis:** Renegocjacja z tytułu zmian kursu EUR/PLN możliwa wyłącznie jeśli import materiałów przekracza X% wartości kontraktu. Poniżej tego progu ryzyko kursowe w pełni ponosi GW.
- **Konsekwencja:** Przy standardowej inwestycji z importem na poziomie 15-20% (stal, instalacje) i progu ustawionym np. na 25% — ryzyko kursowe spada w całości na GW mimo realnej ekspozycji walutowej.
- **Podstawa prawna oceny:** KC art. 357¹ (rebus sic stantibus) / FIDIC Red Book sub-clause 13.8 (Adjustments for Changes in Cost)

### Pułapka 6 — Milczące zatwierdzenie wyceny okresowej
- **Lokalizacja:** § 4 ust. 2
- **Kategoria:** 🟢 TERMINOWE
- **Opis:** Brak odpowiedzi Inwestora w terminie na wycenę okresową GW oznacza milczące zatwierdzenie — poza wyceną końcową, która wymaga aktywnej akceptacji. Klauzula pozornie korzystna dla GW (szybka ścieżka płatności), ale w praktyce skraca termin reakcji na błędy własne.
- **Konsekwencja:** Jeśli GW w pośpiechu wystawi wycenę z błędem obliczeniowym na własną niekorzyść (zaniżenie), a Inwestor milczy — wycena staje się ostateczna i GW traci dochodzenie różnicy.
- **Podstawa prawna oceny:** KC art. 6 (ciężar dowodu) / FIDIC Red Book sub-clause 14.6 (Issue of Interim Payment Certificate)

### Pułapka 7 — Joint-check / direct payment podwykonawcom
- **Lokalizacja:** § 4 ust. 6
- **Kategoria:** 🟠 RYZYKOWNE ASYMETRYCZNE
- **Opis:** Inwestor ma prawo wstrzymać płatność GW do wysokości zaległości wobec podwykonawców lub zapłacić podwykonawcom bezpośrednio z pominięciem GW. Prawo to działa na jednostronną ocenę Inwestora, bez wymogu wyroku sądu.
- **Konsekwencja:** Jeden podwykonawca w sporze z GW (kwestionowana jakość, zatrzymana faktura) może zablokować cały miesięczny przepływ GW. Inwestor staje się jednocześnie dłużnikiem i sędzią.
- **Podstawa prawna oceny:** KC art. 647¹ (solidarna odpowiedzialność inwestora za podwykonawców) / FIDIC Red Book sub-clause 4.5

### Pułapka 8 — Jednostronne pobranie gwarancji przy braku przedłużenia
- **Lokalizacja:** § 5 ust. 5
- **Kategoria:** 🟡 UKRYTE
- **Opis:** Jeśli gwarancja (Performance Bond, Advance Payment Guarantee, Retention Bond) wygaśnie bez przedłużenia co najmniej X dni przed terminem, Inwestor może jednostronnie pobrać pełną kwotę gwarancji oraz dokonać konwersji na zabezpieczenie gotówkowe potrącane z faktur. Pułapka uruchamia się tylko w konkretnym scenariuszu — przeoczonego terminu przedłużenia — ale wtedy kaskada jest natychmiastowa.
- **Konsekwencja:** Bank nie przedłuża gwarancji (rutynowy wymóg nowego aneksu), GW nie reaguje w porę — Inwestor pobiera 5-10% wartości kontraktu w gotówce, bez żadnego naruszenia umowy przez GW.
- **Podstawa prawna oceny:** KC art. 353¹ (nadmierna asymetria) / FIDIC Red Book sub-clause 4.2 (Performance Security)

### Pułapka 9 — Variation Order wymuszony przez DAB
- **Lokalizacja:** § 6 ust. 2 lit. d
- **Kategoria:** 🟠 RYZYKOWNE ASYMETRYCZNE
- **Opis:** Przy braku porozumienia co do wyceny Variation Order Inwestor może wydać polecenie wykonania zmiany, a kwestia ceny trafia dopiero potem do Dispute Adjudication Board. GW musi wykonywać roboty bez uzgodnionej ceny.
- **Konsekwencja:** GW finansuje z własnej kieszeni zmiany o wartości nawet kilku milionów zł, czekając na rozstrzygnięcie DAB (trwające miesiące). W tym czasie DAB może zasądzić stawkę niższą niż oferta GW — ryzyko w pełni po stronie Wykonawcy.
- **Podstawa prawna oceny:** FIDIC Red Book sub-clause 13.3 (Variation Procedure) + sub-clause 20 (Claims, Disputes and Arbitration)

### Pułapka 10 — Redukcja zakresu bez rekompensaty utraconego zysku
- **Lokalizacja:** § 6 ust. 3
- **Kategoria:** 🟠 RYZYKOWNE ASYMETRYCZNE
- **Opis:** Zmiany zmniejszające zakres nie uprawniają GW do rekompensaty utraconego zysku, z wyjątkiem redukcji przekraczającej określony próg procentowy wartości pierwotnej. Poniżej progu — Inwestor może swobodnie "ciąć" zakres bez konsekwencji.
- **Konsekwencja:** Inwestor usuwa z zakresu prace wysokomarżowe (wykończenia, instalacje) o wartości 15% kontraktu i GW traci realny zysk, mimo że poniósł już koszty organizacji budowy, ofertowania i rezerwacji podwykonawców.
- **Podstawa prawna oceny:** KC art. 471 (odpowiedzialność za nienależyte wykonanie) / FIDIC Red Book sub-clause 13.1 (Right to Vary)

### Pułapka 11 — Notice of Claim pod rygorem utraty
- **Lokalizacja:** § 7 ust. 1 lit. a
- **Kategoria:** 🟢 TERMINOWE
- **Opis:** GW zobowiązany jest powiadomić Inwestora o okolicznościach dających podstawę do roszczenia w terminie X dni od ich wystąpienia lub od dnia, w którym powinien je rozpoznać — pod rygorem całkowitej utraty prawa do roszczenia. Termin zawity, bez prolongaty, bez trybu "siły wyższej".
- **Konsekwencja:** Najczęściej egzekwowana pułapka FIDIC w praktyce. GW, który nie prowadzi formalnego rejestru Notices w rytmie tygodniowym, traci roszczenia o setki tysięcy zł rocznie.
- **Podstawa prawna oceny:** KC art. 119 (zakaz skracania terminów przedawnienia czynnością prawną) / FIDIC Red Book sub-clause 20.1 (Contractor's Claims) — w praktyce egzekwowane mimo polskiego art. 119

### Pułapka 12 — Milczenie Inwestora = odmowa (odwrotność standardu)
- **Lokalizacja:** § 7 ust. 1 lit. c
- **Kategoria:** 🟢 TERMINOWE
- **Opis:** Jeśli Inwestor nie wyda decyzji w sprawie roszczenia GW w umówionym terminie — milczenie oznacza odmowę. Odwrotność standardu polskiego prawa cywilnego, gdzie milczenie nie wywołuje skutków prawnych, a także odwrotność § 4 ust. 2 tej samej umowy (gdzie milczenie = zatwierdzenie).
- **Konsekwencja:** Inwestor może "zamrozić" każde roszczenie GW — wystarczy nie odpisać. GW musi inicjować procedurę DAB (kosztowną, długotrwałą) dla każdego nawet drobnego claim.
- **Podstawa prawna oceny:** FIDIC Red Book sub-clause 20.1 (odwrotność) / brak odpowiednika w KC

### Pułapka 13 — Sticky penalty za milestones
- **Lokalizacja:** § 10 ust. 3
- **Kategoria:** 🟠 RYZYKOWNE ASYMETRYCZNE
- **Opis:** Kary za opóźnienie milestones M1-M6 nie są rekompensowane ani wyzerowane w przypadku wyrobienia opóźnienia na następnych etapach. Opóźnienie M2 pozostaje karą nawet jeśli projekt zakończy się w terminie dzięki przyspieszeniu na M5-M6.
- **Konsekwencja:** GW, który optymalizuje harmonogram pod kątem terminu końcowego (jedyna rozsądna strategia), i tak płaci za przesunięcia wewnątrz. Odwraca logikę PERT/CPM, gdzie liczy się ścieżka krytyczna, nie poszczególne węzły.
- **Podstawa prawna oceny:** KC art. 484 § 2 (miarkowanie kary umownej) / FIDIC Red Book sub-clause 8.7 (Delay Damages)

### Pułapka 14 — Material Adverse Change jako podstawa odstąpienia
- **Lokalizacja:** § 13 ust. 1 lit. e
- **Kategoria:** 🟠 RYZYKOWNE ASYMETRYCZNE
- **Opis:** Inwestor może odstąpić od Umowy przy obniżeniu wskaźnika płynności GW poniżej umownego progu, obniżeniu ratingu, utracie kluczowych aktywów lub "istotnej negatywnej zmianie sytuacji finansowej". Katalog otwarty, ocena jednostronna Inwestora.
- **Konsekwencja:** GW z chwilową dziurą w cashflow (np. duża inwestycja w sprzęt, opóźniona płatność od innego klienta) może stracić kontrakt mimo pełnej zdolności technicznej do realizacji. MAC to typowa klauzula bankowo-fuzjopochodna, nie powinna w ogóle być w umowie budowlanej.
- **Podstawa prawna oceny:** KC art. 353¹ (nierównowaga, jednostronność kryteriów) / brak bezpośredniego odpowiednika FIDIC

### Pułapka 15 — Franszyza z własnej kieszeni GW
- **Lokalizacja:** § 14 ust. 5
- **Kategoria:** 🟠 RYZYKOWNE ASYMETRYCZNE
- **Opis:** Przy każdej szkodzie objętej polisami CAR/EAR/ALOP/OC franszyza do określonej kwoty (często 50-100 tys. zł na szkodę) płatna jest z własnej kieszeni GW, niezależnie od winy. Ubezpieczyciel pokrywa tylko nadwyżkę ponad franszyzę.
- **Konsekwencja:** Na dużej inwestycji przez okres realizacji zdarza się 5-10 drobnych szkód (uszkodzenia sprzętu, wandalizm, drobne zalania) — GW płaci 250-1000 tys. zł z zysku, mimo że polisa formalnie "pokrywa" szkody.
- **Podstawa prawna oceny:** KC art. 353¹ (dopuszczalne, ale praktycznie asymetryczne) / FIDIC Red Book sub-clause 18 (Insurance)

---

<sub>Fikcyjny wzorzec demonstracyjny — materiał do systemu RAG. Nie reprezentuje istniejących firm, osób ani lokalizacji. Nie służy jako podstawa do zawierania rzeczywistych umów.</sub>
