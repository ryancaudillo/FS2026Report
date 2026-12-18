import re, sys, copy
from gantt_part import gantt, _tblpr_insert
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
from docx.oxml import OxmlElement as _OE
from docx.oxml.ns import qn as _qn
from docx.opc.constants import RELATIONSHIP_TYPE as _RT
_LINK=re.compile(r'\[([^\]]+)\]\((https?://[^)\s]+)\)|(https?://[^\s)]+)')
def _link(p,text,url,size,bold):
    rid=p.part.relate_to(url,_RT.HYPERLINK,is_external=True)
    h=_OE('w:hyperlink'); h.set(_qn('r:id'),rid)
    r=_OE('w:r'); rpr=_OE('w:rPr')
    if bold: rpr.append(_OE('w:b'))
    c=_OE('w:color'); c.set(_qn('w:val'),'0563C1'); rpr.append(c)
    u=_OE('w:u'); u.set(_qn('w:val'),'single'); rpr.append(u)
    if size:
        sz=_OE('w:sz'); sz.set(_qn('w:val'),str(int(size*2))); rpr.append(sz)
    r.append(rpr); t=_OE('w:t'); t.text=text; t.set(_qn('xml:space'),'preserve'); r.append(t); h.append(r); p._p.append(h)
def runs(p,text,size=None,bold_all=False):
    for i,part in enumerate(re.split(r'\*\*(.+?)\*\*',text)):
        if not part: continue
        bold = bold_all or (i%2==1); pos=0
        for m in _LINK.finditer(part):
            if m.start()>pos:
                r=p.add_run(part[pos:m.start()].replace('\\*','*')); r.bold=bold
                if size: r.font.size=Pt(size)
            if m.group(3):
                url=m.group(3); trail=''
                while url[-1] in '.,;': trail=url[-1]+trail; url=url[:-1]
                _link(p,url,url,size,bold)
                if trail:
                    r=p.add_run(trail); r.bold=bold
                    if size: r.font.size=Pt(size)
            else:
                _link(p,m.group(1),m.group(2),size,bold)
            pos=m.end()
        if pos<len(part):
            r=p.add_run(part[pos:].replace('\\*','*')); r.bold=bold
            if size: r.font.size=Pt(size)
def para(text,style=None,size=None,bold=False,align=None):
    p=doc.add_paragraph(style=style) if style else doc.add_paragraph()
    hl='[HIGHLIGHT' in text
    text=text.replace(' [HIGHLIGHT]','')
    runs(p,text,size,bold)

    if align: p.alignment=align
    return p
from docx.oxml import parse_xml
from docx.enum.text import WD_COLOR_INDEX
W='xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
W14='xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml"'
_numel=doc.part.numbering_part.element
_abs=parse_xml('<w:abstractNum %s w:abstractNumId="90"><w:multiLevelType w:val="hybridMultilevel"/>'
  '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="\u00b7"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="360" w:hanging="270"/></w:pPr><w:rPr><w:rFonts w:ascii="Symbol" w:hAnsi="Symbol" w:hint="default"/></w:rPr></w:lvl>'
  '<w:lvl w:ilvl="1"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="o"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="900" w:hanging="270"/></w:pPr><w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New" w:hint="default"/></w:rPr></w:lvl>'
  '</w:abstractNum>' % W)
_first_num=_numel.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}num')
_first_num.addprevious(_abs)
_numel.append(parse_xml('<w:num %s w:numId="90"><w:abstractNumId w:val="90"/></w:num>' % W))
def bullet(text,level=0):
    p=para(text,style='List Paragraph')
    pPr=p._p.get_or_add_pPr()
    pPr.append(parse_xml('<w:numPr %s><w:ilvl w:val="%d"/><w:numId w:val="90"/></w:numPr>' % (W,level)))
    return p
_cbid=[1000]
def checkbox(text,checked):
    p=para('',style='List Paragraph')
    p.paragraph_format.left_indent=Inches(0.3); p.paragraph_format.first_line_indent=Inches(-0.3)
    _cbid[0]+=1; mark='\u2612' if checked else '\u2610'
    font='<w:rPr><w:rFonts w:ascii="MS Gothic" w:eastAsia="MS Gothic" w:hAnsi="MS Gothic" w:hint="eastAsia"/></w:rPr>'
    p._p.append(parse_xml('<w:sdt %s %s><w:sdtPr>%s<w:id w:val="%d"/><w14:checkbox><w14:checked w14:val="%d"/>'
      '<w14:checkedState w14:val="2612" w14:font="MS Gothic"/><w14:uncheckedState w14:val="2610" w14:font="MS Gothic"/></w14:checkbox></w:sdtPr>'
      '<w:sdtContent><w:r>%s<w:t>%s</w:t></w:r></w:sdtContent></w:sdt>' % (W,W14,font,_cbid[0],1 if checked else 0,font,mark)))
    runs(p,'\t'+text)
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
    _tblpr_insert(t._tbl.tblPr,b)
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
        doc.add_picture('../figures/fig_'+mf.group(1)+'.png',width=Inches(6.3)); doc.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER; continue
    if s.startswith('# '): para(s[2:],size=20,bold=True); continue
    if s.startswith('## '): p=para(s[3:],size=14,bold=True); p.paragraph_format.keep_with_next=True; continue
    mc=re.match(r'^- \[( |x)\] (.*)',s)
    if mc: checkbox(mc.group(2),mc.group(1)=='x'); continue
    if re.match(r'^\s*- ',s):
        lvl=1 if re.match(r'^\s{2,}- ',s) else 0
        bullet(re.sub(r'^\s*- ','',s),lvl); continue
    if re.match(r'^\d+\. ',s): para(s,style='List Paragraph'); continue
    para(s)
flush()
# MARK_TODO: highlight everything Ryan still has to do himself
from docx.enum.text import WD_COLOR_INDEX
def _mark(p):
    t=p.text
    if re.search(r'\[[^\]]+\]',t):
        for r in p.runs: r.font.highlight_color=WD_COLOR_INDEX.YELLOW
for sec in doc.sections:
    for f in (sec.footer, sec.first_page_footer, sec.even_page_footer):
        for p in f.paragraphs:
            if 'Updated' in p.text:
                for r in p.runs: r.text=''
doc.save('../Semester_Report_Fall2026_Ryan_Caudillo.docx'); print(sorted(n for n in names if 'List' in n or 'Table' in n or 'Heading' in n))
