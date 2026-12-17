"""
convert.py — Konwerter Markdown → PDF dla umów budowlanych (RAG demo).

Czyta pliki .md z katalogu wejsciowego, generuje profesjonalnie wygladajace
PDF-y z pelnym wsparciem polskich znakow (osadzony DejaVu Sans TTF),
naglowkami, stopkami z numeracja stron, hierarchia naglowkow i tabelami.

Biblioteka: fpdf2 (pure Python, bez systemowych zaleznosci).

Uzycie:
    python convert.py
    python convert.py --input-dir ../2_umowy_wygenerowane --output-dir ../2_umowy_wygenerowane_pdf
    python convert.py --parallel 8 --verbose
    python convert.py --skip-existing
"""

from __future__ import annotations

import argparse
import logging
import re
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from fpdf import FPDF
from fpdf.enums import XPos, YPos

# -----------------------------------------------------------------------------
# KONFIGURACJA — czcionki, kolory, rozmiary
# -----------------------------------------------------------------------------

# Twarde osadzenie TTF — zgodnie z globalna regula projektu (CLAUDE.md).
# DejaVu Sans jest w zestawie Windows 11 i ma pelne wsparcie polskich znakow.
FONT_DIR = Path("C:/Windows/Fonts")
FONT_REGULAR = FONT_DIR / "DejaVuSans.ttf"
FONT_BOLD = FONT_DIR / "DejaVuSans-Bold.ttf"
FONT_ITALIC = FONT_DIR / "DejaVuSans-Oblique.ttf"
FONT_BOLDITALIC = FONT_DIR / "DejaVuSans-BoldOblique.ttf"

NAVY = (30, 58, 95)        # #1e3a5f — kolor tytulow, § naglowkow, linii
GRAY = (110, 110, 110)     # naglowek/stopka strony
BLACK = (0, 0, 0)
LIGHT_GRAY = (200, 200, 200)  # linia pod tytulem

MARGIN_MM = 20             # 2 cm marginesy
PAGE_WIDTH_MM = 210
PAGE_HEIGHT_MM = 297
CONTENT_WIDTH_MM = PAGE_WIDTH_MM - 2 * MARGIN_MM

# Fonty (pt)
FONT_SIZE_BODY = 10
FONT_SIZE_H1 = 14          # Tytul umowy
FONT_SIZE_H2 = 11          # § naglowki
FONT_SIZE_H3 = 10.5        # Podsekcje
FONT_SIZE_META = 9
FONT_SIZE_HEADER_FOOTER = 8

# Interlinia 1.15 — ~4.6 mm przy 10pt
LINE_HEIGHT_BODY = 4.6
LINE_HEIGHT_H1 = 7.5
LINE_HEIGHT_H2 = 5.5
LINE_HEIGHT_H3 = 5.0

# Emoji / filtr sekcji meta
# Sekcja "## 🎯 Lista pulapek" NIE jest drukowana w PDF.
META_SECTION_PATTERNS = [
    re.compile(r"^\s*#{1,6}\s*[^\w]*lista\s+pulapek", re.IGNORECASE),
    re.compile(r"^\s*#{1,6}\s*\N{DIRECT HIT}", re.IGNORECASE),  # 🎯
    re.compile(r"^\s*#{1,6}\s*\N{PUSHPIN}", re.IGNORECASE),     # 📌
]

# Regex do usuwania emoji (podstawowe zakresy Unicode)
EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"   # symbole/pikty
    "\U0001F600-\U0001F64F"   # emotki
    "\U0001F680-\U0001F6FF"   # transport
    "\U00002600-\U000027BF"   # roznie znaki
    "\U0001FA70-\U0001FAFF"   # symbole rozsz.
    "\u200d\ufe0f"            # ZWJ, variation selector
    "]+",
    flags=re.UNICODE,
)

log = logging.getLogger("md2pdf")


# -----------------------------------------------------------------------------
# PARSER METADANYCH — wyciaga numer umowy + nazwe firmy inwestora
# -----------------------------------------------------------------------------

@dataclass
class UmowaMeta:
    numer_umowy: str
    nazwa_firmy: str
    tytul: str


def extract_meta(md_text: str, fallback_name: str) -> UmowaMeta:
    """Wyciaga z MD numer umowy, nazwe firmy, tytul.

    - Numer umowy: pierwszy pattern "nr <COS>" w naglowkach lub pierwszych liniach.
    - Nazwa firmy: pierwszy **bold** tekst po "pomiedzy:" lub pierwszy **bold**.
    - Tytul: pierwszy `# ...` (bez "nr ...").
    """
    lines = md_text.splitlines()

    # Tytul — pierwszy '# ' bez "nr "
    tytul = "UMOWA"
    for line in lines[:10]:
        m = re.match(r"^#\s+(?!nr\b)(.+)$", line.strip(), re.IGNORECASE)
        if m:
            tytul = m.group(1).strip()
            break

    # Numer umowy — "nr XXX" w pierwszych ~20 liniach
    numer = "---"
    numer_re = re.compile(r"\bnr\s+([A-Z0-9/\-\.]+)", re.IGNORECASE)
    for line in lines[:30]:
        m = numer_re.search(line)
        if m:
            numer = m.group(1).strip()
            break

    # Nazwa firmy — pierwszy **bold** po slowie "pomiedzy" lub "pomiędzy"
    firma = fallback_name
    bold_re = re.compile(r"\*\*([^*]+)\*\*")
    text_full = "\n".join(lines)
    # Znajdz pozycje "pomiedzy"
    pomi = re.search(r"pomi[eę]dzy[\s:,]", text_full, re.IGNORECASE)
    start_idx = pomi.end() if pomi else 0
    m = bold_re.search(text_full, start_idx)
    if m:
        firma = m.group(1).strip()
        # Przytnij do rozsadnej dlugosci (nazwa firmy, nie caly akapit)
        if len(firma) > 80:
            firma = firma[:77] + "..."

    return UmowaMeta(numer_umowy=numer, nazwa_firmy=firma, tytul=tytul)


# -----------------------------------------------------------------------------
# PREPROCESSING — filtruje sekcje meta i emoji przed renderowaniem
# -----------------------------------------------------------------------------

def preprocess_markdown(md_text: str) -> str:
    """Usuwa sekcje meta (Lista pulapek) i emoji z MD przed konwersja."""
    lines = md_text.splitlines()
    out: list[str] = []
    skip_section = False
    for line in lines:
        # Wykrywa poczatek sekcji meta po emoji lub nazwie
        is_heading = re.match(r"^#{1,6}\s", line)
        if is_heading and any(p.search(line) for p in META_SECTION_PATTERNS):
            skip_section = True
            continue
        # Nowy naglowek na tym samym (lub wyzszym) poziomie konczy sekcje meta
        if skip_section and is_heading:
            # Reset dopiero jesli nowy naglowek nie jest meta
            if not any(p.search(line) for p in META_SECTION_PATTERNS):
                skip_section = False
        if skip_section:
            continue
        # Usun emoji z linii (ale nie usun samego wiersza)
        line = EMOJI_RE.sub("", line)
        out.append(line)
    return "\n".join(out)


# -----------------------------------------------------------------------------
# PDF — klasa z headerem/stopka i rendererem MD
# -----------------------------------------------------------------------------

class UmowaPDF(FPDF):
    def __init__(self, meta: UmowaMeta):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.meta = meta
        self.set_margins(MARGIN_MM, MARGIN_MM, MARGIN_MM)
        self.set_auto_page_break(auto=True, margin=MARGIN_MM)
        # Rejestracja czcionek TTF — pelne UTF-8, polskie znaki OK
        self.add_font("DejaVu", "", str(FONT_REGULAR))
        self.add_font("DejaVu", "B", str(FONT_BOLD))
        self.add_font("DejaVu", "I", str(FONT_ITALIC))
        self.add_font("DejaVu", "BI", str(FONT_BOLDITALIC))
        self.set_font("DejaVu", "", FONT_SIZE_BODY)
        # Metadane PDF
        self.set_title(f"{meta.tytul} nr {meta.numer_umowy}")
        self.set_author(meta.nazwa_firmy)
        self.set_creator("md2pdf (fpdf2)")

    # --- NAGLOWEK STRONY ---------------------------------------------------
    def header(self):
        # Pomijamy naglowek na stronie 1 (tytulowa)
        if self.page_no() == 1:
            return
        self.set_font("DejaVu", "", FONT_SIZE_HEADER_FOOTER)
        self.set_text_color(*GRAY)
        # Nazwa firmy po lewej, numer umowy po prawej
        self.set_xy(MARGIN_MM, 10)
        left_text = self._truncate(self.meta.nazwa_firmy, max_chars=60)
        right_text = f"Umowa nr {self.meta.numer_umowy}"
        half = CONTENT_WIDTH_MM / 2
        self.cell(half, 5, left_text, align="L")
        self.cell(half, 5, right_text, align="R")
        self.ln(5)
        # Linia separacyjna
        self.set_draw_color(*NAVY)
        self.set_line_width(0.3)
        y = self.get_y()
        self.line(MARGIN_MM, y, PAGE_WIDTH_MM - MARGIN_MM, y)
        self.ln(4)
        # Przywracamy kolor tekstu
        self.set_text_color(*BLACK)
        self.set_font("DejaVu", "", FONT_SIZE_BODY)

    # --- STOPKA ------------------------------------------------------------
    def footer(self):
        self.set_y(-15)
        self.set_font("DejaVu", "", FONT_SIZE_HEADER_FOOTER)
        self.set_text_color(*GRAY)
        # Format "Strona X z Y" — fpdf2 podmienia {nb} na calkowita liczbe stron
        page_text = f"Strona {self.page_no()} z {{nb}}"
        self.cell(0, 10, page_text, align="C")
        self.set_text_color(*BLACK)

    # --- UTILS -------------------------------------------------------------
    @staticmethod
    def _truncate(text: str, max_chars: int) -> str:
        if len(text) <= max_chars:
            return text
        return text[: max_chars - 3] + "..."

    # --- RENDEROWANIE BLOKOW MD -------------------------------------------
    def render_title_block(self):
        """Tytul + metryka na stronie 1."""
        meta = self.meta
        # Odstep od gory
        self.set_y(MARGIN_MM + 10)
        # Tytul
        self.set_font("DejaVu", "B", FONT_SIZE_H1)
        self.set_text_color(*NAVY)
        self.multi_cell(0, LINE_HEIGHT_H1, meta.tytul, align="C",
                        new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        # Numer umowy
        self.set_font("DejaVu", "B", FONT_SIZE_H2)
        self.multi_cell(0, LINE_HEIGHT_H2, f"nr {meta.numer_umowy}", align="C",
                        new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(3)
        # Linia pod tytulem
        self.set_draw_color(*NAVY)
        self.set_line_width(0.5)
        y = self.get_y()
        line_w = 60
        cx = PAGE_WIDTH_MM / 2
        self.line(cx - line_w / 2, y, cx + line_w / 2, y)
        self.ln(8)
        # Metryka — nazwa firmy inwestora
        self.set_font("DejaVu", "I", FONT_SIZE_META)
        self.set_text_color(*GRAY)
        self.multi_cell(0, 5, f"Inwestor: {meta.nazwa_firmy}", align="C",
                        new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(6)
        # Reset
        self.set_text_color(*BLACK)
        self.set_font("DejaVu", "", FONT_SIZE_BODY)

    def render_heading(self, level: int, text: str):
        text = text.strip()
        if level == 1:
            # Pomijamy — tytul juz na stronie 1
            return
        self.ln(2)
        if level == 2:
            self.set_font("DejaVu", "B", FONT_SIZE_H2)
            self.set_text_color(*NAVY)
            lh = LINE_HEIGHT_H2
        elif level == 3:
            self.set_font("DejaVu", "B", FONT_SIZE_H3)
            self.set_text_color(*NAVY)
            lh = LINE_HEIGHT_H3
        else:  # h4-h6
            self.set_font("DejaVu", "B", FONT_SIZE_BODY)
            self.set_text_color(*BLACK)
            lh = LINE_HEIGHT_BODY
        self.multi_cell(0, lh, text, align="L",
                        new_x=XPos.LMARGIN, new_y=YPos.NEXT, markdown=False)
        self.set_text_color(*BLACK)
        self.set_font("DejaVu", "", FONT_SIZE_BODY)
        self.ln(1)

    def render_paragraph(self, text: str, indent_mm: float = 0.0):
        text = text.strip()
        if not text:
            return
        # fpdf2 obsluguje **bold** i __bold__ oraz *italic* / _italic_ przez markdown=True
        if indent_mm:
            self.set_x(MARGIN_MM + indent_mm)
            w = CONTENT_WIDTH_MM - indent_mm
        else:
            w = 0
        self.set_font("DejaVu", "", FONT_SIZE_BODY)
        self.set_text_color(*BLACK)
        self.multi_cell(w, LINE_HEIGHT_BODY, text, align="J",
                        new_x=XPos.LMARGIN, new_y=YPos.NEXT, markdown=True)
        self.ln(1.5)

    def render_list_item(self, marker: str, text: str, indent_mm: float = 5.0):
        """Pojedyncza pozycja listy (- item lub 1. item)."""
        text = text.strip()
        if not text:
            return
        self.set_font("DejaVu", "", FONT_SIZE_BODY)
        self.set_text_color(*BLACK)
        # Marker + tekst — multi_cell dla wraapowania
        self.set_x(MARGIN_MM + indent_mm)
        marker_w = 6
        # Zapisz pozycje Y przed markerem
        y_start = self.get_y()
        x_start = self.get_x()
        self.cell(marker_w, LINE_HEIGHT_BODY, marker, align="L")
        # Tekst w pozostalej szerokosci
        text_w = CONTENT_WIDTH_MM - indent_mm - marker_w
        self.multi_cell(text_w, LINE_HEIGHT_BODY, text, align="J",
                        new_x=XPos.LMARGIN, new_y=YPos.NEXT, markdown=True)

    def render_hrule(self):
        self.ln(2)
        self.set_draw_color(*LIGHT_GRAY)
        self.set_line_width(0.2)
        y = self.get_y()
        self.line(MARGIN_MM, y, PAGE_WIDTH_MM - MARGIN_MM, y)
        self.ln(3)

    def render_table(self, rows: list[list[str]]):
        """Prosta tabela z borderami. Pierwszy wiersz = naglowek (bold)."""
        if not rows:
            return
        self.set_font("DejaVu", "", FONT_SIZE_BODY)
        self.set_text_color(*BLACK)
        self.ln(1)
        with self.table(
            borders_layout="ALL",
            cell_fill_color=(240, 240, 245),
            cell_fill_mode="ROWS",
            line_height=LINE_HEIGHT_BODY,
            text_align="LEFT",
            width=CONTENT_WIDTH_MM,
        ) as table:
            for i, row in enumerate(rows):
                table_row = table.row()
                for cell in row:
                    # Pierwszy wiersz naglowek — pogrubiony
                    if i == 0:
                        self.set_font("DejaVu", "B", FONT_SIZE_BODY)
                    else:
                        self.set_font("DejaVu", "", FONT_SIZE_BODY)
                    table_row.cell(cell.strip())
        self.set_font("DejaVu", "", FONT_SIZE_BODY)
        self.ln(2)


# -----------------------------------------------------------------------------
# PROSTY LINE-BY-LINE PARSER MARKDOWN (dla typowych umów)
# -----------------------------------------------------------------------------

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+)$")
HRULE_RE = re.compile(r"^-{3,}\s*$|^={3,}\s*$")
ULIST_RE = re.compile(r"^(\s*)-\s+(.+)$")
OLIST_RE = re.compile(r"^(\s*)(\d+)\.\s+(.+)$")
TABLE_ROW_RE = re.compile(r"^\s*\|.*\|\s*$")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)+\|?\s*$")
BLANK_RE = re.compile(r"^\s*$")


def render_markdown(pdf: UmowaPDF, md_text: str) -> None:
    """Prosty renderer MD line-by-line — obsluguje typowa umowe."""
    # Pierwsza strona: blok tytulowy
    pdf.add_page()
    pdf.render_title_block()

    lines = md_text.splitlines()
    i = 0
    n = len(lines)
    paragraph_buf: list[str] = []

    def flush_paragraph():
        if paragraph_buf:
            text = " ".join(x.strip() for x in paragraph_buf if x.strip())
            if text:
                pdf.render_paragraph(text)
            paragraph_buf.clear()

    while i < n:
        line = lines[i]

        # Pomin pierwszy tytul '# ...' i '# nr ...' (sa juz w bloku tytulowym)
        if i < 5 and HEADING_RE.match(line) and HEADING_RE.match(line).group(1) == "#":
            i += 1
            continue

        # Pusta linia -> konczy paragraf
        if BLANK_RE.match(line):
            flush_paragraph()
            i += 1
            continue

        # Pozioma linia
        if HRULE_RE.match(line):
            flush_paragraph()
            pdf.render_hrule()
            i += 1
            continue

        # Naglowek #..######
        m = HEADING_RE.match(line)
        if m:
            flush_paragraph()
            level = len(m.group(1))
            text = m.group(2).strip()
            pdf.render_heading(level, text)
            i += 1
            continue

        # Tabela — wymaga co najmniej 2 linii (naglowek + separator)
        if TABLE_ROW_RE.match(line) and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1]):
            flush_paragraph()
            rows: list[list[str]] = []
            # Naglowek
            rows.append(_parse_table_row(line))
            i += 2  # pomin separator
            while i < n and TABLE_ROW_RE.match(lines[i]):
                rows.append(_parse_table_row(lines[i]))
                i += 1
            pdf.render_table(rows)
            continue

        # Lista nieuporzadkowana
        m = ULIST_RE.match(line)
        if m:
            flush_paragraph()
            indent_chars = len(m.group(1))
            indent_mm = 5.0 + min(indent_chars // 2, 3) * 4
            pdf.render_list_item("•", m.group(2), indent_mm=indent_mm)
            i += 1
            continue

        # Lista uporzadkowana
        m = OLIST_RE.match(line)
        if m:
            flush_paragraph()
            indent_chars = len(m.group(1))
            indent_mm = 5.0 + min(indent_chars // 2, 3) * 4
            pdf.render_list_item(f"{m.group(2)}.", m.group(3), indent_mm=indent_mm)
            i += 1
            continue

        # Zwykly tekst — do bufora paragrafu
        paragraph_buf.append(line)
        i += 1

    flush_paragraph()


def _parse_table_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


# -----------------------------------------------------------------------------
# KONWERSJA POJEDYNCZEGO PLIKU
# -----------------------------------------------------------------------------

@dataclass
class Result:
    src: Path
    dst: Path
    ok: bool
    error: str | None = None
    skipped: bool = False
    elapsed_s: float = 0.0


def convert_one(src: Path, out_dir: Path, skip_existing: bool = False,
                verbose: bool = False) -> Result:
    dst = out_dir / (src.stem + ".pdf")
    t0 = time.monotonic()
    if skip_existing and dst.exists():
        return Result(src=src, dst=dst, ok=True, skipped=True,
                      elapsed_s=time.monotonic() - t0)
    try:
        md_raw = src.read_text(encoding="utf-8")
        md_filtered = preprocess_markdown(md_raw)
        meta = extract_meta(md_filtered, fallback_name=src.stem)
        pdf = UmowaPDF(meta)
        render_markdown(pdf, md_filtered)
        dst.parent.mkdir(parents=True, exist_ok=True)
        pdf.output(str(dst))
        if verbose:
            log.info("OK  %s -> %s", src.name, dst.name)
        return Result(src=src, dst=dst, ok=True,
                      elapsed_s=time.monotonic() - t0)
    except Exception as e:  # noqa: BLE001
        err = f"{type(e).__name__}: {e}"
        tb = traceback.format_exc()
        log.error("FAIL %s: %s", src.name, err)
        if verbose:
            log.debug(tb)
        return Result(src=src, dst=dst, ok=False, error=err,
                      elapsed_s=time.monotonic() - t0)


# -----------------------------------------------------------------------------
# WERYFIKACJA — czy w PDF sa polskie znaki (zgodnie z regula projektu)
# -----------------------------------------------------------------------------

POLISH_CHARS = set("ąęćłńóśźżĄĘĆŁŃÓŚŹŻ")


def verify_polish_chars(pdf_path: Path) -> tuple[bool, str]:
    """Otwiera PDF przez pdfplumber i sprawdza czy sa polskie litery.

    Zwraca (ok, msg). ok=True jesli znaleziono co najmniej 3 rozne polskie litery.
    """
    try:
        import pdfplumber  # import lokalny — nie wymagany do samej konwersji
    except ImportError:
        return True, "pdfplumber niedostepny — pominieto weryfikacje"
    try:
        with pdfplumber.open(str(pdf_path)) as pdf:
            text_parts = []
            for page in pdf.pages[:3]:  # wystarczy 3 pierwsze strony
                t = page.extract_text() or ""
                text_parts.append(t)
            text = "\n".join(text_parts)
        found = {c for c in text if c in POLISH_CHARS}
        if len(found) >= 3:
            sample = "".join(sorted(found))
            return True, f"OK — znaleziono polskie znaki: {sample}"
        return False, (
            f"BRAK polskich znakow w {pdf_path.name} "
            f"(znaleziono tylko: {''.join(sorted(found)) or 'nic'}). "
            f"Font nie osadzil sie poprawnie!"
        )
    except Exception as e:  # noqa: BLE001
        return False, f"blad weryfikacji: {e}"


# -----------------------------------------------------------------------------
# CLI
# -----------------------------------------------------------------------------

def _print_summary(results: list[Result]) -> int:
    ok = [r for r in results if r.ok and not r.skipped]
    skipped = [r for r in results if r.skipped]
    fail = [r for r in results if not r.ok]
    total_time = sum(r.elapsed_s for r in results)

    print()
    print("=" * 72)
    print(f"  PODSUMOWANIE KONWERSJI")
    print("=" * 72)
    print(f"  Pliki wejsciowe:   {len(results)}")
    print(f"  Skonwertowano OK:  {len(ok)}")
    print(f"  Pominieto (istnieje): {len(skipped)}")
    print(f"  Bledy:             {len(fail)}")
    print(f"  Laczny czas:       {total_time:.1f} s")
    print("=" * 72)
    if fail:
        print("\n  BLEDY:")
        for r in fail:
            print(f"    - {r.src.name}: {r.error}")
        print()
    return 0 if not fail else 1


def _collect_inputs(input_dir: Path) -> list[Path]:
    if not input_dir.exists():
        log.error("Katalog wejsciowy nie istnieje: %s", input_dir)
        return []
    files = sorted(input_dir.glob("*.md"))
    return files


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Konwerter Markdown -> PDF dla umow budowlanych (RAG demo).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    script_dir = Path(__file__).resolve().parent
    parser.add_argument(
        "--input-dir", type=Path,
        default=script_dir.parent / "2_umowy_wygenerowane",
        help="Katalog z plikami .md"
    )
    parser.add_argument(
        "--output-dir", type=Path,
        default=script_dir.parent / "2_umowy_wygenerowane_pdf",
        help="Katalog docelowy na .pdf"
    )
    parser.add_argument(
        "--parallel", type=int, default=4,
        help="Liczba procesow rownoleglych (1 = sekwencyjnie)"
    )
    parser.add_argument(
        "--skip-existing", action="store_true",
        help="Pomija pliki PDF ktore juz istnieja w katalogu docelowym"
    )
    parser.add_argument(
        "--verbose", "-v", action="store_true",
        help="Log kazdej konwersji"
    )
    parser.add_argument(
        "--no-verify", action="store_true",
        help="Pomin weryfikacje polskich znakow w pierwszym PDF"
    )
    args = parser.parse_args(argv)

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        datefmt="%H:%M:%S",
    )

    # Walidacja czcionek
    for f in (FONT_REGULAR, FONT_BOLD):
        if not f.exists():
            log.error("Brak pliku czcionki: %s", f)
            log.error("Zainstaluj DejaVu Sans lub popraw sciezki w convert.py")
            return 2

    input_dir: Path = args.input_dir.resolve()
    output_dir: Path = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    files = _collect_inputs(input_dir)
    if not files:
        log.warning("Brak plikow .md w %s", input_dir)
        return 0

    log.info("Znaleziono %d plikow .md w %s", len(files), input_dir)
    log.info("Zapis do %s", output_dir)
    log.info("Procesy rownolegle: %d", args.parallel)

    results: list[Result] = []
    if args.parallel <= 1:
        for src in files:
            results.append(convert_one(src, output_dir,
                                       skip_existing=args.skip_existing,
                                       verbose=args.verbose))
    else:
        with ProcessPoolExecutor(max_workers=args.parallel) as pool:
            futures = {
                pool.submit(convert_one, src, output_dir,
                            args.skip_existing, args.verbose): src
                for src in files
            }
            for fut in as_completed(futures):
                results.append(fut.result())

    # WERYFIKACJA — czy pierwszy OK PDF ma polskie znaki
    first_ok = next((r for r in sorted(results, key=lambda x: x.src.name)
                     if r.ok and not r.skipped), None)
    if first_ok and not args.no_verify:
        ok, msg = verify_polish_chars(first_ok.dst)
        if ok:
            log.info("[verify] %s: %s", first_ok.dst.name, msg)
        else:
            log.error("[verify] %s", msg)
            print()
            print("!" * 72)
            print("!! UWAGA: Polskie znaki moga byc popsute. Sprawdz PDF recznie.")
            print("!" * 72)

    return _print_summary(results)


if __name__ == "__main__":
    sys.exit(main())
