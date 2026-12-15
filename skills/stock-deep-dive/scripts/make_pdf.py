#!/usr/bin/env python3
"""Turn a simple Markdown report into a clean, readable PDF.

Usage:
    python make_pdf.py report.md report.pdf

Supported Markdown (keep it simple):
    # Title            (first line, becomes the big title)
    ## Section         ### Sub-section
    plain paragraphs   **bold** and *italic* inside text
    - bullet points    1. numbered points
    | tables | like | this |   (first row = header, second row = |---|---|)
    > a highlighted note box
    ---pagebreak---    (starts a new page)

Needs the "reportlab" package. If it is missing the script tries to install it.
Emojis are removed, because standard PDF fonts cannot show them.
"""
import re
import subprocess
import sys

try:
    import reportlab  # noqa: F401
except ImportError:  # try once to install it
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "reportlab"], check=False)

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    KeepTogether,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ACCENT = colors.HexColor("#1F4E79")
LIGHT = colors.HexColor("#EAF1F8")
GREY = colors.HexColor("#555555")
FOOTER = "This is information, not financial advice. I decide myself."

# Remove emojis and other symbols the built-in PDF fonts cannot draw.
EMOJI = re.compile(
    "[\U0001F000-\U0001FAFF\U00002600-\U000027BF\U0000FE0F\U0000200D\U00002B00-\U00002BFF]"
)


def clean(text):
    return EMOJI.sub("", text).strip()


def inline(text):
    """Escape XML and convert **bold**, *italic* and `code` to reportlab markup."""
    text = clean(text)
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<i>\1</i>", text)
    text = re.sub(r"`(.+?)`", r"<font face='Courier'>\1</font>", text)
    text = re.sub(r"\[(.+?)\]\((https?://[^)]+)\)", r"<link href='\2' color='#1F4E79'>\1</link>", text)
    return text


def styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle("t", parent=base["Title"], fontSize=20, leading=24,
                                textColor=ACCENT, alignment=TA_LEFT, spaceAfter=6),
        "h2": ParagraphStyle("h2", parent=base["Heading2"], fontSize=14, leading=18,
                             textColor=ACCENT, spaceBefore=10, spaceAfter=4),
        "h3": ParagraphStyle("h3", parent=base["Heading3"], fontSize=11.5, leading=15,
                             textColor=colors.black, spaceBefore=6, spaceAfter=2),
        "body": ParagraphStyle("b", parent=base["BodyText"], fontSize=9.8, leading=13.5,
                               spaceAfter=4),
        "cell": ParagraphStyle("c", parent=base["BodyText"], fontSize=8.6, leading=11),
        "cellh": ParagraphStyle("ch", parent=base["BodyText"], fontSize=8.6, leading=11,
                                textColor=colors.white, fontName="Helvetica-Bold"),
        "note": ParagraphStyle("n", parent=base["BodyText"], fontSize=9.5, leading=13,
                               backColor=LIGHT, borderPadding=6, spaceBefore=4, spaceAfter=8),
    }


def make_table(rows, st, width):
    ncols = max(len(r) for r in rows)
    rows = [r + [""] * (ncols - len(r)) for r in rows]
    header = any(c.strip() for c in rows[0])
    if not header:  # "| | |" header row = key/value table without a header
        rows = rows[1:] or rows
    # column widths follow the longest text in each column (within limits)
    longest = [max(min(len(r[i]), 60) for r in rows) + 4 for i in range(ncols)]
    # never narrower than the longest single word (so headers like "Weight" don't break mid-word)
    min_w = [max(len(w) for r in rows for w in (r[i].split() or [""])) * 5.6 + 10 for i in range(ncols)]
    widths = [max(width * n / sum(longest), m) for n, m in zip(longest, min_w)]
    if sum(widths) > width:  # shrink only the columns that are wider than their minimum
        extra = sum(widths) - width
        flex = [w - m for w, m in zip(widths, min_w)]
        widths = [w - extra * f / sum(flex) if sum(flex) > extra else w * width / sum(widths)
                  for w, f in zip(widths, flex)]
    data = [[Paragraph(inline(c), st["cellh"] if (header and i == 0) else st["cell"]) for c in r]
            for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    first = 1 if header else 0
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), ACCENT if header else colors.white),
        ("ROWBACKGROUNDS", (0, first), (-1, -1), [colors.white, LIGHT]),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#BBBBBB")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def parse(md, st, width):
    story, para, bullets, numbered, table = [], [], [], [], []
    first_heading = True

    def flush():
        nonlocal para, bullets, numbered, table
        if para:
            story.append(Paragraph(inline(" ".join(para)), st["body"]))
        for items, kind in ((bullets, "bullet"), (numbered, "1")):
            if items:
                story.append(ListFlowable(
                    [ListItem(Paragraph(inline(i), st["body"]), leftIndent=12) for i in items],
                    bulletType=kind, start="\u2022" if kind == "bullet" else 1, leftIndent=12,
                    bulletFormat=None if kind == "bullet" else "%s.", bulletFontSize=9.5))
        if table:
            body = [r for r in table if not (re.fullmatch(r"[\s:\-|]+", r) and "-" in r)]
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in body]
            if rows:
                story.append(make_table(rows, st, width))
                story.append(Spacer(1, 6))
        para, bullets, numbered, table = [], [], [], []

    for raw in md.splitlines():
        line = raw.rstrip()
        s = line.strip()
        if s.startswith("|"):
            if not table:
                flush()
            table.append(s)
            continue
        if table:
            flush()
        if not s:
            flush()
        elif s in ("---pagebreak---", "\\pagebreak", "<!-- pagebreak -->"):
            flush()
            story.append(PageBreak())
        elif s.startswith("# "):
            flush()
            style = st["title"] if first_heading else st["h2"]
            story.append(Paragraph(inline(s[2:]), style))
            first_heading = False
        elif s.startswith("## "):
            flush()
            story.append(Paragraph(inline(s[3:]), st["h2"]))
            first_heading = False
        elif s.startswith("### ") or s.startswith("#### "):
            flush()
            story.append(Paragraph(inline(s.lstrip("#").strip()), st["h3"]))
        elif re.match(r"^[-*•]\s+", s):
            if para or numbered:
                flush()
            bullets.append(re.sub(r"^[-*•]\s+", "", s))
        elif re.match(r"^\d+[.)]\s+", s):
            if para or bullets:
                flush()
            numbered.append(re.sub(r"^\d+[.)]\s+", "", s))
        elif s.startswith(">"):
            flush()
            story.append(KeepTogether(Paragraph(inline(s.lstrip("> ")), st["note"])))
        elif s in ("---", "***"):
            flush()
            story.append(Spacer(1, 6))
        else:
            if bullets or numbered:
                flush()
            para.append(s)
    flush()
    return story


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(GREY)
    canvas.drawString(18 * mm, 10 * mm, FOOTER)
    canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    src, dst = sys.argv[1], sys.argv[2]
    with open(src, encoding="utf-8") as f:
        md = f.read()
    doc = SimpleDocTemplate(dst, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=16 * mm, bottomMargin=18 * mm,
                            title=clean(md.splitlines()[0].lstrip("# ")) if md else "Report")
    st = styles()
    doc.build(parse(md, st, doc.width), onFirstPage=footer, onLaterPages=footer)
    print(f"PDF written: {dst} ({doc.page} pages)")


if __name__ == "__main__":
    main()
