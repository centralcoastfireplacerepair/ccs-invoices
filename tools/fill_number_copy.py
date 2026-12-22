#!/usr/bin/env python3
"""Make a paper-trail copy of the CCS invoice form for a reserved invoice number
(consulting clients ICA / AAK9 and Woodstove & Sun).

Usage: python3 fill_number_copy.py 10281 2026-12-25 WSS "out/10281 12.25.26 Woodstove and Sun.pdf"
Needs: pip install --break-system-packages reportlab pypdf
"""
import sys, io, os, datetime
from reportlab.pdfgen import canvas
from reportlab.lib.colors import white, black
from pypdf import PdfReader, PdfWriter

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, 'number_copy_template.pdf')
# Boxes on the letter-landscape form (points, origin bottom-left; page 792 x 612)
H = 612
NUM = dict(x0=96, x1=156, top=80, bottom=94)
DATE = dict(x0=25, x1=150, top=143, bottom=157)
NAME = dict(x0=25, x1=150, top=170, bottom=184)

def blank(c, b):
    c.setFillColor(white); c.setStrokeColor(white)
    c.rect(b['x0'], H - b['bottom'], b['x1'] - b['x0'], b['bottom'] - b['top'], fill=1, stroke=0)

def make_template(src):
    """One-time: white out number/date/name on a rendered invoice to make the template."""
    buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(792, 612))
    for b in (NUM, DATE, NAME): blank(c, b)
    c.save(); buf.seek(0)
    base = PdfReader(src); page = base.pages[0]; page.merge_page(PdfReader(buf).pages[0])
    w = PdfWriter(); w.add_page(page)
    with open(TEMPLATE, 'wb') as f: w.write(f)

def fill(n, date_iso, name, out):
    d = datetime.date.fromisoformat(date_iso)
    buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(792, 612)); c.setFillColor(black)
    c.setFont('Helvetica-Bold', 12.5); c.drawCentredString(124.5, H - 91, str(n))
    c.setFont('Helvetica', 10); c.drawString(27, H - 153, d.strftime('%m/%d/%y'))
    c.drawString(27, H - 180, name)
    c.save(); buf.seek(0)
    base = PdfReader(TEMPLATE); page = base.pages[0]; page.merge_page(PdfReader(buf).pages[0])
    w = PdfWriter(); w.add_page(page)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, 'wb') as f: w.write(f)

if __name__ == '__main__':
    if sys.argv[1] == '--make-template': make_template(sys.argv[2])
    else: fill(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
