"""Build the four-section team validation, inserting the rebuilt final case pages."""
from pathlib import Path
import hashlib
import json
import re
import tempfile
from xml.sax.saxutils import escape
import pymupdf
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, KeepTogether

ROOT=Path(__file__).resolve().parents[1]

def inline(text):
    text=escape(text).replace('’', "'").replace('“','"').replace('”','"').replace('—',' - ').replace('–','-')
    text=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:'<link href="'+m[2]+'" color="#175a89">'+m[1]+'</link>',text)
    text=re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',text)
    return re.sub(r'`([^`]+)`',r'<font name="Courier" size="8">\1</font>',text)

def render(text,path,label,base=None,allow_missing_images=False):
    styles=getSampleStyleSheet()
    styles.add(ParagraphStyle(name='Title2',fontName='Helvetica-Bold',fontSize=17,leading=21,spaceAfter=14))
    styles.add(ParagraphStyle(name='Section2',fontName='Helvetica-Bold',fontSize=14,leading=18,spaceBefore=12,spaceAfter=10,keepWithNext=True))
    styles.add(ParagraphStyle(name='Sub2',fontName='Helvetica-Bold',fontSize=11,leading=15,spaceBefore=10,spaceAfter=7,keepWithNext=True))
    styles.add(ParagraphStyle(name='Body2',fontName='Helvetica',fontSize=10,leading=14,spaceAfter=9))
    styles.add(ParagraphStyle(name='Bullet2',parent=styles['Body2'],leftIndent=12,bulletIndent=0))
    flow=[]
    for block in text.strip().split('\n\n'):
        block=block.strip()
        if not block or block.startswith('<!--'):continue
        match=re.fullmatch(r'!\[([^\]]+)\]\(([^)]+)\)',block)
        if match:
            image_path=(Path(base or ROOT)/match[2]).resolve()
            if not image_path.is_file():
                if not allow_missing_images:
                    raise FileNotFoundError(f'Live screenshot is required: {image_path}')
                flow.append(Paragraph('Preview only: '+inline(match[1]),styles['Body2']))
                continue
            picture=Image(str(image_path))
            scale=min(512/picture.imageWidth,450/picture.imageHeight)
            picture.drawWidth=picture.imageWidth*scale
            picture.drawHeight=picture.imageHeight*scale
            flow.append(KeepTogether([picture,Spacer(1,6),Paragraph(inline(match[1]),styles['Body2'])]))
        elif block.startswith('# '):
            flow.append(Paragraph(inline(block[2:]),styles['Title2']))
        elif block.startswith('## '):
            if base is None and block.startswith(('## 2.','## 4.')):flow.append(PageBreak())
            flow.append(Paragraph(inline(block[3:]),styles['Section2']))
        elif block.startswith('### '):flow.append(Paragraph(inline(block[4:]),styles['Sub2']))
        elif block.startswith('- '):
            for line in block.split('\n'):
                flow.append(Paragraph(inline(line.removeprefix('- ')),styles['Bullet2'],bulletText='•'))
        else:flow.append(Paragraph(inline(block.replace('\n',' ')),styles['Body2']))
    def footer(canvas,doc):
        canvas.setFont('Helvetica',8);canvas.setFillColor(colors.HexColor('#666666'))
        canvas.drawString(50,26,'Team T10 | '+label)
        canvas.drawRightString(562,26,str(doc.page))
    SimpleDocTemplate(str(path),pagesize=(612,792),leftMargin=50,rightMargin=50,topMargin=42,bottomMargin=44,
        title='Team T10 final product - '+label).build(flow,onFirstPage=footer,onLaterPages=footer)


def main():
    text=(ROOT/'validation.md').read_text()
    front,tail=text.split('<!-- INSERT_CASE_PDFS -->')
    manifest=json.loads((ROOT/'cases/manifest.json').read_text())
    cases=[('Elena: model pilot','elena.pdf'),('Marta: region deployment','marta.pdf'),
           ('Sophie: rollout budget','sophie.pdf'),('Amy: answer length','amy.pdf')]
    with tempfile.TemporaryDirectory(prefix='t10-validation-') as tmp:
        frontpath=Path(tmp)/'front.pdf';tailpath=Path(tmp)/'tail.pdf'
        render(front,frontpath,'Design and case guide');render(tail,tailpath,'Numbers and tests')
        result=pymupdf.open();toc=[];case_pages={}
        with pymupdf.open(frontpath) as doc:
            result.insert_pdf(doc)
            for i,p in enumerate(doc):
                t=p.get_text()
                for title in ['1. Design','2. Cases']:
                    if title in t:toc.append([1,title,i+1])
        for title,name in cases:
            path=ROOT/'cases'/name
            assert hashlib.sha256(path.read_bytes()).hexdigest()==manifest[name]['sha256']
            start=len(result)
            with pymupdf.open(path) as doc:
                result.insert_pdf(doc)
                for offset,source in enumerate(doc):
                    assert result[start+offset].get_text()==source.get_text(),name
                case_pages[name]=[start+1,len(result)]
            toc.append([2,title,start+1])
        start=len(result)
        with pymupdf.open(tailpath) as doc:
            result.insert_pdf(doc)
            for i,p in enumerate(doc):
                t=p.get_text()
                for title in ['3. Results','4. Tests and hardening']:
                    if title in t:toc.append([1,title,start+i+1])
        result.set_toc(toc)
        result.set_metadata({'title':'Team T10 - final validation','author':'Team T10','subject':'Design, Cases, Results, Tests and hardening'})
        path=ROOT/'validation.pdf'
        result.save(path,garbage=4,deflate=True)
        report={'pages':len(result),'case_pages':case_pages,'case_text_preserved_from_case_pdfs':True,
                'sophie_source_sha256':manifest['sophie.pdf']['sha256'],
                'embedded_images':sum(len(p.get_images()) for p in result),
                'links':sum(len(p.get_links()) for p in result),'outline':toc}
        result.close()
        (ROOT/'reports/pdf-check.json').write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps(report,indent=2))
        print('VALIDATION PDF BUILD: PASS')

if __name__=='__main__':main()
