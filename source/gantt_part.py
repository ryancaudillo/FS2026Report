from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Inches
GH=["Task","10/5","10/12","10/19","10/26","11/2","11/9","11/16","11/23","11/30","12/7","12/14"]
GR=[("S","Training and Dr. Sedigh's group",""),
("Paper reading and reviews: federated learning bias, causal discovery","x x x ◆ . . . . . . .","T"),
("Group meetings: joined, presented update, final",". . . x x . ◆ . . ◆ .","T"),
("Lab ML notes (Stanford CS229, Overleaf)",". . . . . . o . o o .","T"),
("S","Project 1 - Shapley-Guided Attribution-Augmented Attention (Shap AAA)",""),
("Read the proposal, plan with Chris and Yev",". . . x . . . . . . .","G"),
("Reproduce folktexts; 16-model sweep",". . . . x . . . . . .","G"),
("Attention probe; attention per feature",". . . . . x . . . . .","G"),
("Literature review and deck; reading list to Yev",". . . . . x ◆ . x x .","G"),
("Dr. Nafea's close works (via Yev); scope widened (12/9)",". . . . . . . . . x .","G"),
("Graded scaling: first Shapley-steered runs (12/11–12/13)",". . . . . . . . . x ◇","G"),
("S","Project 2 - Self-Supervised Learning Hierarchical Attention Network for EKGs (SSL-HAN)",""),
("Survey contrastive SSL methods; proposal",". . x ◆ . . . . . . .","E"),
("HAN on MIMIC-IV-ECG; masked-beat model; first probe test",". . . . x x . . . . .","E"),
("Pretraining script, checks, first runs; class talk",". . . . . . . . ◆ . .","E"),
("Team mid-progress report",". . . . . . . . . ◆ .","E"),
("Full pretraining; 45 linear-probe runs; per-beat scores; final report",". . . . . . . . . o ◇","E")]
DARK={"T":"0E3A4F","G":"2E7D32","E":"2A8C8C"}; LIGHT={"T":"B8C7CC","G":"B9DDBB","E":"B5DDDD"}

def _tblpr_insert(tblPr, el):
    from docx.oxml.ns import qn as _qn
    after=['shd','tblLayout','tblCellMar','tblLook','tblCaption','tblDescription']
    order=['tblBorders','shd','tblLayout','tblCellMar','tblLook','tblCaption','tblDescription']
    tag=el.tag.split('}')[1]; later=order[order.index(tag)+1:]
    for child in tblPr:
        if child.tag.split('}')[1] in later:
            child.addprevious(el); return
    tblPr.append(el)
def shade(cell,hexc):
    tcPr=cell._tc.get_or_add_tcPr(); s=OxmlElement('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),hexc); tcPr.append(s)
def ctext(cell,t,bold=False,color=None,size=7,center=False):
    p=cell.paragraphs[0]; p.text=''; r=p.add_run(t); r.bold=bold; r.font.size=Pt(size)
    if color:
        from docx.shared import RGBColor; r.font.color.rgb=RGBColor.from_string(color)
    if center:
        from docx.enum.text import WD_ALIGN_PARAGRAPH; p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after=Pt(0)
def gantt(doc):
    t=doc.add_table(rows=1+len(GR),cols=12)
    b=OxmlElement('w:tblBorders')
    for e,col in (('top','BFBFBF'),('left','FFFFFF'),('bottom','BFBFBF'),('right','FFFFFF'),('insideH','BFBFBF'),('insideV','FFFFFF')):
        x=OxmlElement('w:'+e); x.set(qn('w:val'),'single'); x.set(qn('w:sz'),'4'); x.set(qn('w:color'),col); b.append(x)
    _tblpr_insert(t._tbl.tblPr,b)
    widths=[Inches(2.3)]+[Inches(0.38)]*11
    for i,h in enumerate(GH):
        c=t.cell(0,i); shade(c,'1B4332' if h not in ('11/23','12/14') else '8A8A8A'); ctext(c,h,True,"FFFFFF",6.5,i>0)
    for ri,row in enumerate(GR,1):
        if row[0]=="S":
            for ci in range(12): shade(t.cell(ri,ci),'F0F0F0')
            ctext(t.cell(ri,0),row[1],True,{'T':'0E3A4F'}.get('T') if 'Training' in row[1] else ('2E7D32' if 'Shap' in row[1] else '2A8C8C'),7.5)
            continue
        name,codes,g=row; ctext(t.cell(ri,0),name,size=7)
        for ci,cd in enumerate(codes.split(),1):
            c=t.cell(ri,ci); brk=GH[ci] in ('11/23','12/14')
            if cd=='x': shade(c,DARK[g])
            elif cd=='◆': shade(c,DARK[g]); ctext(c,'◆',color='FFFFFF',center=True)
            elif cd=='o': shade(c,LIGHT[g])
            elif cd=='◇': shade(c,LIGHT[g]); ctext(c,'◇',color=DARK[g],center=True)
            elif brk: shade(c,'EDEDED')
    t.autofit=False
    tblPr=t._tbl.tblPr
    for i,gc in enumerate(t._tbl.tblGrid.findall(qn('w:gridCol'))): gc.set(qn('w:w'),str(int(widths[i].inches*1440)))
    from docx.enum.table import WD_ROW_HEIGHT_RULE
    for r in t.rows:
        r.height=Inches(0.19); r.height_rule=WD_ROW_HEIGHT_RULE.AT_LEAST
        for i,c in enumerate(r.cells):
            c.width=widths[i]
            for p in c.paragraphs:
                pf=p.paragraph_format; pf.space_before=Pt(0); pf.space_after=Pt(0); pf.line_spacing=1.0
    p=doc.add_paragraph(); r=p.add_run("Fall 2026 by week (Monday dates), from my Fall 2026 Timeline sheet (updated 12/17). Dark = done, light = planned, ◆ = milestone done, ◇ = milestone planned, grey = Thanksgiving break and finals."); r.font.size=Pt(8); r.italic=True
