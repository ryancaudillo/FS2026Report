import re, sys, copy
sys.path.insert(0,'/home/claude/work')
from gantt_part import gantt
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
md=open('Semester_Report_Fall2026.md').read().split('\n')
doc=Document('template.docx')
body=doc.element.body
for el in list(body):
    if not el.tag.endswith('sectPr'): body.remove(el)
names={s.name for s in doc.styles}
BUL='List Bullet' if 'List Bullet' in names else 'List Paragraph'
NUM='List Number' if 'List Number' in names else 'List Paragraph'
TBL='Table Grid' if 'Table Grid' in names else None
def runs(p,text,size=None,bold_all=False):
    for i,part in enumerate(re.split(r'\*\*(.+?)\*\*',text)):
        if not part: continue
        r=p.add_run(part.replace('\\*','*')); r.bold = bold_all or (i%2==1)
        if size: r.font.size=Pt(size)
def para(text,style=None,size=None,bold=False,align=None):
    p=doc.add_paragraph(style=style) if style else doc.add_paragraph()
    hl='[HIGHLIGHT' in text
    runs(p,text,size,bold)
    if hl:
        from docx.enum.text import WD_COLOR_INDEX
        for r in p.runs: r.font.highlight_color=WD_COLOR_INDEX.YELLOW
    if align: p.alignment=align
    return p
i=0; tbl=[]
def flush():
    global tbl
    if not tbl: return
    rows=[[c.strip() for c in r.strip().strip('|').split('|')] for r in tbl if not re.match(r'^\|\s*-',r)]
    t=doc.add_table(rows=len(rows),cols=len(rows[0]))
    if TBL: t.style=TBL
    from docx.oxml import OxmlElement; from docx.oxml.ns import qn
    b=OxmlElement('w:tblBorders')
    for e in ('top','left','bottom','right','insideH','insideV'):
        x=OxmlElement('w:'+e); x.set(qn('w:val'),'single'); x.set(qn('w:sz'),'4'); x.set(qn('w:color'),'999999'); b.append(x)
    t._tbl.tblPr.append(b)
    for ri,r in enumerate(rows):
        for ci,c in enumerate(r):
            cell=t.cell(ri,ci); cell.paragraphs[0].text=''
            runs(cell.paragraphs[0],c,9,ri==0)
    doc.add_paragraph(); tbl=[]
for line in md:
    s=line.rstrip()
    if s.startswith('|'): tbl.append(s); continue
    flush()
    if not s or s=='---': continue
    if s=='[GANTT]': gantt(doc); continue
    mf=re.match(r'^\[FIG (\w+)\]$',s)
    if mf:
        doc.add_picture('figures_fall2026/fig_'+mf.group(1)+'.png',width=Inches(6.3)); doc.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER; continue
    if s.startswith('# '): para(s[2:],size=20,bold=True); continue
    if s.startswith('## '): p=para(s[3:],size=14,bold=True); p.paragraph_format.keep_with_next=True; continue
    if re.match(r'^\s*- \[ \] ',s): para('\u2610 '+s.split('] ',1)[1],style='List Paragraph'); continue
    if re.match(r'^\s*- ',s):
        p=para('\u2022\t'+re.sub(r'^\s*- ','',s),style=BUL); p.paragraph_format.left_indent=Inches(0.35); p.paragraph_format.first_line_indent=Inches(-0.2); continue
    if re.match(r'^\d+\. ',s): para(s,style='List Paragraph'); continue
    para(s)
flush()
# MARK_TODO: highlight everything Ryan still has to do himself
from docx.enum.text import WD_COLOR_INDEX
def _mark(p):
    t=p.text
    if re.search(r'\[[^\]]+\]',t) or t.startswith('\u2610') or 'Updated 11/20/2025' in t:
        for r in p.runs: r.font.highlight_color=WD_COLOR_INDEX.YELLOW
for p in doc.paragraphs: _mark(p)
for t in doc.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs: _mark(p)
for sec in doc.sections:
    for p in sec.footer.paragraphs: _mark(p)
doc.save('Semester_Report_Fall2026_Ryan_Caudillo.docx'); print(sorted(n for n in names if 'List' in n or 'Table' in n or 'Heading' in n))
