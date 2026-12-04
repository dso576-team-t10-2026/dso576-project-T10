"""Render the explicitly unfinished response letter for team review.

Usage: uv run --group docs python -m scripts.build_response_letter [output.pdf]
This is a draft: it is not the required final response-letter.pdf.
"""
from pathlib import Path
import sys
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import KeepTogether, PageBreak, Paragraph, SimpleDocTemplate
from scripts.build_validation import inline

ROOT = Path(__file__).resolve().parents[1]


def main():
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / 'response-letter-DRAFT.pdf'
    text = (ROOT / 'response-letter-draft.md').read_text(encoding='utf-8')
    sheet = getSampleStyleSheet()
    title = ParagraphStyle('LetterTitle', parent=sheet['Title'], fontName='Helvetica-Bold', fontSize=16, leading=19, spaceAfter=12)
    section = ParagraphStyle('LetterSection', parent=sheet['Heading2'], fontName='Helvetica-Bold', fontSize=12, leading=15, spaceBefore=10, spaceAfter=6, keepWithNext=True)
    heading = ParagraphStyle('LetterItem', parent=sheet['Heading3'], fontName='Helvetica-Bold', fontSize=10, leading=13, spaceBefore=8, spaceAfter=5, keepWithNext=True)
    body = ParagraphStyle('LetterBody', parent=sheet['BodyText'], fontName='Helvetica', fontSize=10, leading=14, spaceAfter=8)
    flow=[]
    for block in text.strip().split('\n\n'):
        block=block.strip()
        if not block: continue
        if block.startswith('# '): flow.append(Paragraph(inline(block[2:]),title))
        elif block.startswith('## '): flow.append(Paragraph(inline(block[3:]),section))
        elif block.startswith('### '):
            if block.startswith('### R7.'): flow.append(PageBreak())
            flow.append(Paragraph(inline(block[4:]),heading))
        else: flow.append(KeepTogether([Paragraph(inline(block.replace('\n',' ')),body)]))
    def footer(canvas, doc):
        canvas.setFillColor(colors.HexColor('#666666')); canvas.setFont('Helvetica', 8)
        canvas.drawString(50, 25, 'DRAFT - not for submission')
        canvas.drawRightString(562, 25, str(doc.page))
    SimpleDocTemplate(str(target), pagesize=(612,792), leftMargin=50, rightMargin=50,
                      topMargin=45, bottomMargin=44, title='Team T10 feedback response - draft').build(flow,onFirstPage=footer,onLaterPages=footer)
    print(f'Draft written: {target}')

if __name__ == '__main__': main()
