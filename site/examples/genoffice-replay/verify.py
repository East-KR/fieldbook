import hashlib,json,pathlib,zipfile,xml.etree.ElementTree as ET
r=pathlib.Path(__file__).resolve().parent
d=json.loads((r/'result.json').read_text())
c={x['case']:x for x in json.loads((r/'commands.json').read_text())}
for n in ['create_docx','create_xlsx','create_pptx','docx_edit','docx_reopen','pptx_edit','pptx_reopen']:
    assert c[n]['exit']==0,n
assert c['xlsx_read']['exit']==c['xlsx_edit']['exit']==3
assert c['render_docx_unavailable']['exit']==4
assert all(x['unchanged'] for x in d['atomic'].values())
assert d['docx']['tables']==1 and 'ROOM_BETA' in d['docx']['text']
assert d['docx']['diff']['changed_parts']==['docProps/core.xml','word/document.xml']
assert d['pptx']['diff']['changed_parts']==['ppt/slides/slide1.xml']
assert sum(s['native_shapes'] for s in d['pptx']['slides'])==6
assert sum(s['pictures'] for s in d['pptx']['slides'])==0
cell=next(x for x in d['xlsx']['cells'] if x['address']=='B4')
assert cell['formula']=='SUM(B2:B3)' and cell['cached'] is None
for x in d['outputs']:
    f=r/x['file']
    assert hashlib.sha256(f.read_bytes()).hexdigest()==x['sha256']
    with zipfile.ZipFile(f) as z:
        assert z.testzip() is None
        for n in z.namelist():
            if n.endswith('.xml'):ET.fromstring(z.read(n))
other=json.loads((r/'anydoc/comparison.json').read_text())
assert other['python_socket_events']==[]
assert next(x for x in other['runs'] if x['file']=='plan.xlsx')['total_lines']==['| Total |  |']
cross=json.loads((r/'cross/cross-result.json').read_text())
assert cross['slides_before']==cross['slides_after']==5 and cross['native_shapes_after']==65
assert cross['edited_marker_found'] and cross['changed_payload_parts']==['ppt/slides/slide1.xml']
assert hashlib.sha256((r/'cross/open-slide-genoffice-edited.pptx').read_bytes()).hexdigest()==cross['output_sha256']
print('PASS: 5 real OOXML files, DOCX/PPTX edits, unchanged failed transactions, native shapes and formula-without-cache')
print('PASS: prior Open Slide PPTX imported, edited, reopened;5 slides/65 native shapes preserved structurally')
print('PASS: exact-byte AnyDoc comparison; native xlsx engine and isolated app renderer remain unavailable')
print('Scope: structural reopens and CLI audit; no Word/Excel/PowerPoint GUI or rendered layout certification')
