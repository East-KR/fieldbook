from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from lxml import etree
import zipfile,json
r=Path(__file__).resolve().parent;out=r/'outputs';prs=Presentation(out/'library.pptx')
result={'slide_px':[prs.slide_width/6350,prs.slide_height/6350],'slides':[]}
for n,slide in enumerate(prs.slides,1):
    shapes=[]
    for s in slide.shapes:
        shapes.append({'name':s.name,'type':str(s.shape_type),'text':s.text if s.has_text_frame else None,'xywh_px':[round(v/6350,2) for v in [s.left,s.top,s.width,s.height]],'has_table':s.has_table,'has_chart':s.has_chart})
    result['slides'].append({'page':n,'shapes':shapes,'notes':slide.notes_slide.notes_text_frame.text})
changed_text=False;changed_fill=False
for s in prs.slides[0].shapes:
    if s.has_text_frame:
        for p in s.text_frame.paragraphs:
            for run in p.runs:
                if 'S1_COVER' in run.text:run.text=run.text.replace('S1_COVER','S1_EDITED');changed_text=True
    x,y,w,h=[v/6350 for v in [s.left,s.top,s.width,s.height]]
    if abs(x-110)<8 and abs(y-540)<8 and w>700:
        s.fill.solid();s.fill.fore_color.rgb=RGBColor(36,170,115);changed_fill=True
prs.save(out/'library-edited.pptx')
with zipfile.ZipFile(out/'library.pptx') as z:
    ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
    result['xml_counts']=[]
    for n in range(1,6):
        e=etree.fromstring(z.read(f'ppt/slides/slide{n}.xml'))
        result['xml_counts'].append({'page':n,'native_shapes':len(e.findall('.//p:sp',ns)),'pictures':len(e.findall('.//p:pic',ns)),'text_nodes':len(e.findall('.//a:t',ns)),'tables':len(e.findall('.//a:tbl',ns)),'gradient_fills':len(e.findall('.//a:gradFill',ns)),'text':' '.join(e.xpath('//a:t/text()',namespaces=ns))})
    result['media']=[n for n in z.namelist() if n.startswith('ppt/media/')]
with zipfile.ZipFile(out/'library-edited.pptx') as z:
    xml=z.read('ppt/slides/slide1.xml').decode()
    assert 'S1_EDITED' in xml and '24AA73' in xml
    assert 'S1_COVER' not in ' '.join(etree.fromstring(xml.encode()).xpath('//a:t/text()',namespaces=ns))
assert changed_text and changed_fill
result['edit_proof']={'native_text_changed':changed_text,'native_shape_fill_changed':changed_fill,'edited_file':'library-edited.pptx','validated_by':'python-pptx save/reopen + OOXML; no PowerPoint GUI validation'}
(out/'pptx-proof.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'slide_px':result['slide_px'],'xml_counts':[{k:v for k,v in d.items() if k!='text'} for d in result['xml_counts']],'media':result['media'],'edit_proof':result['edit_proof']},ensure_ascii=False,indent=2))
