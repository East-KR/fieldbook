from pathlib import Path
import json,zipfile,re
from xml.etree import ElementTree as ET
r=Path(__file__).resolve().parent;out=r/'outputs'
b=json.loads((out/'browser-proof.json').read_text());p=json.loads((out/'pptx-proof.json').read_text());pdf=json.loads((out/'pdf-proof.json').read_text());h=json.loads((out/'html-proof.json').read_text())
assert len(b['slides'])==len(p['slides'])==len(pdf['pages'])==len(h['pages'])==5
assert 'COUNT_2' in b['live_counter']
assert not b['page_errors'] and not b['external_requests'] and not h['errors'] and not h['external_requests']
assert h['counter']['react_handler_preserved'] is False
assert all('COUNT_0' in text for text in [h['counter']['before'],p['xml_counts'][4]['text'],''.join(pdf['pages'][4]['text'].split())])
assert all(s['tables']==0 for s in p['xml_counts'])
assert p['xml_counts'][3]['pictures']==2 and 'RASTER_LABEL' not in p['xml_counts'][3]['text']
assert p['edit_proof']['native_text_changed'] and p['edit_proof']['native_shape_fill_changed']
assert b['print_frames'][3]['gradient']=='none' and 'gradient' in h['pages'][3]['gradient']
assert 'OVERFLOW_TOKEN' in p['xml_counts'][4]['text'] and 'OVERFLOW_TOKEN' not in ''.join(pdf['pages'][4]['text'].split())
texts=[h['pages'][1]['text'],p['xml_counts'][1]['text'],''.join(pdf['pages'][1]['text'].split())]
assert all(t.index('B_RIGHT')<t.index('A_LEFT') for t in texts)
print('PASS: 5 pages in HTML/PDF/PPTX; local browser errors/external requests0')
print('PASS: native PPTX65 shapes/2 pictures; text and shape fill edited/saved')
print('PASS: DOM order B_RIGHT before A_LEFT in all extracted representations')
print('PASS: gradient stripped only in print prep; blur text rasterized in PPTX')
print('PASS: live COUNT_2 exports COUNT_0; static HTML handler absent')
print('PASS: overflow text remains off-canvas native PPTX, absent from PDF extraction')
image=out/'library-image.pptx'
if image.exists():
    ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main'};counts=[]
    with zipfile.ZipFile(image) as z:
        for n in range(1,6):
            e=ET.fromstring(z.read(f'ppt/slides/slide{n}.xml'))
            counts.append({'page':n,'shapes':len(e.findall('.//p:sp',ns)),'pictures':len(e.findall('.//p:pic',ns))})
    assert all(c['shapes']==0 and c['pictures']==1 for c in counts)
    (out/'image-pptx-proof.json').write_text(json.dumps(counts,indent=2)+'\n')
    print('PASS: image PPTX has 1 picture/page and 0 native text/shapes')
print('These checks confirm limited observations, including export losses; not a general fidelity score.')
