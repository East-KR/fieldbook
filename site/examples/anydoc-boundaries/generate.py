"""Create only synthetic, macro-free Office fixtures; no Office app required."""
from pathlib import Path
from datetime import datetime
import argparse,zipfile,hashlib,json
from xml.etree import ElementTree as ET
from docx import Document
from pptx import Presentation
from pptx.util import Inches
from openpyxl import Workbook

FIXED=datetime(2026,12,5,0,0,0)
def normalize(path):
    with zipfile.ZipFile(path) as z:parts={n:z.read(n) for n in z.namelist()}
    # Stable ZIP timestamps and document properties make input hashes reproducible.
    core='http://schemas.openxmlformats.org/package/2006/metadata/core-properties'
    dc='http://purl.org/dc/elements/1.1/'
    dct='http://purl.org/dc/terms/'
    if 'docProps/core.xml' in parts:
        node=ET.fromstring(parts['docProps/core.xml'])
        for key in [f'{{{dc}}}creator',f'{{{core}}}lastModifiedBy']:
            e=node.find(key)
            if e is None:e=ET.SubElement(node,key)
            e.text='Fieldbook synthetic fixture'
        for e in node:
            if e.tag in [f'{{{dct}}}created',f'{{{dct}}}modified']:e.text='2026-12-05T00:00:00Z'
        parts['docProps/core.xml']=ET.tostring(node,encoding='utf-8',xml_declaration=True)
    with zipfile.ZipFile(path,'w') as z:
        for name,data in sorted(parts.items()):
            info=zipfile.ZipInfo(name,(2026,12,5,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(info,data)

def generate(out):
    out.mkdir(parents=True,exist_ok=True)
    doc=Document();doc.core_properties.author='Fieldbook synthetic fixture'
    doc.add_heading('Synthetic nested table',0);doc.add_paragraph('DOC_START')
    t=doc.add_table(rows=4,cols=3)
    for row,values in zip(t.rows,[['GROUP','DETAIL','STATUS'],['GROUP_VERTICAL','','READY'],['','','DONE'],['FULL_WIDTH','','']]):
        for cell,text in zip(row.cells,values):cell.text=text
    t.cell(1,0).merge(t.cell(2,0))
    cell=t.cell(1,1);cell.text='NEST_BEFORE'
    inner=cell.add_table(rows=2,cols=2)
    for row,values in zip(inner.rows,[['INNER_KEY','INNER_VALUE'],['CODE_A','A | B']]):
        for c,text in zip(row.cells,values):c.text=text
    cell.add_paragraph('NEST_AFTER');t.cell(2,1).text='OUTER_ROW_TWO'
    t.cell(3,0).merge(t.cell(3,2));doc.add_paragraph('DOC_END')
    doc.save(out/'nested-merge.docx')
    positions={'A_TL':(.5,1.3),'B_TR':(5,1.3),'C_BL':(.5,3),'D_BR':(5,3)}
    for name,order in [('creation-reverse',['D_BR','B_TR','C_BL','A_TL']),('creation-visual',['A_TL','B_TR','C_BL','D_BR'])]:
        prs=Presentation();prs.core_properties.author='Fieldbook synthetic fixture'
        slide=prs.slides.add_slide(prs.slide_layouts[6])
        title=slide.shapes.add_textbox(Inches(.5),Inches(.3),Inches(8),Inches(.6));title.text='Same visual grid'
        for token in order:
            x,y=positions[token];s=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(3.7),Inches(.8));s.text=token
        slide.notes_slide.notes_text_frame.text='NOTES_ONLY synthetic note'
        second=prs.slides.add_slide(prs.slide_layouts[6]);s=second.shapes.add_textbox(Inches(.5),Inches(.5),Inches(8),Inches(1));s.text='SLIDE_TWO'
        prs.save(out/(name+'.pptx'))
    wb=Workbook();wb.remove(wb.active)
    for name in ['cache_fresh','cache_stale','cache_missing']:
        ws=wb.create_sheet(name);ws.merge_cells('A1:C1');ws['A1']='MERGED_HEADER'
        ws.append(['ITEM','QTY','PRICE']);ws.append(['A',10,2]);ws.append(['B',20,3]);ws.append(['TOTAL','=SUM(B3:B4)',None]);ws['A7']='MERGED_NOTE';ws.merge_cells('A7:B7')
    wb.calculation.fullCalcOnLoad=True;wb.save(out/'formula-caches.xlsx')
    path=out/'formula-caches.xlsx'
    with zipfile.ZipFile(path) as z:parts={n:z.read(n) for n in z.namelist()}
    ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    for idx,value in [(1,'30'),(2,'999'),(3,None)]:
        name=f'xl/worksheets/sheet{idx}.xml';node=ET.fromstring(parts[name]);cell=node.find('.//s:c[@r="B5"]',ns)
        v=cell.find('s:v',ns)
        if value is None:
            if v is not None:cell.remove(v)
        else:v.text=value
        parts[name]=ET.tostring(node,encoding='utf-8',xml_declaration=True)
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
        for n,data in parts.items():z.writestr(n,data)
    manifest={}
    for p in sorted(out.iterdir()):
        if p.suffix not in ['.docx','.pptx','.xlsx']:continue
        normalize(p)
        manifest[p.name]={'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
        with zipfile.ZipFile(p) as z:
            assert not any('vbaProject' in n for n in z.namelist())
            for n in z.namelist():
                if n.endswith('.rels'):assert b'TargetMode="External"' not in z.read(n)
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps(manifest,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);generate(p.parse_args().out)
