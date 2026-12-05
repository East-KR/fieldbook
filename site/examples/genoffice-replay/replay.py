"""Local GenOffice CLI experiment; authored fixtures, no providers or user config."""
import argparse,hashlib,json,os,pathlib,shutil,subprocess,time,zipfile,xml.etree.ElementTree as ET
p=argparse.ArgumentParser()
p.add_argument('--bundle',required=True,type=pathlib.Path)
p.add_argument('--node',required=True,type=pathlib.Path)
p.add_argument('--out',required=True,type=pathlib.Path)
a=p.parse_args()
out=a.out.resolve()
if out.exists() and any(out.iterdir()):raise SystemExit('output must be new or empty')
out.mkdir(parents=True,exist_ok=True)
for n in ['home','tmp','inputs','outputs']:(out/n).mkdir()
(out/'ai-settings.json').write_text('{}')
bundle=a.bundle.resolve()
source=bundle.parents[3]
if (source/'native/xlsx-engine/target/release').is_symlink():
    raise SystemExit('Disable the upstream absolute release symlink in the analysis clone before running; never follow its target')
env={'PATH':'/usr/bin:/bin','HOME':str(out/'home'),'TMPDIR':str(out/'tmp'),
 'GENOFFICE_ALLOWED_ROOTS':str(out),'GENOFFICE_USER_DATA':str(out/'home/user-data'),
 'GENOFFICE_AI_SETTINGS':str(out/'ai-settings.json'),'GENOFFICE_AUDIT_LOG':str(out/'cli-audit.jsonl'),
 'GENOFFICE_APP_BIN':str(out/'no-packaged-renderer')}
records=[]
redact=lambda s:s.replace(str(out),'$RUN').replace(str(source),'$SOURCE')
def run(name,args):
    t=time.perf_counter()
    x=subprocess.run([str(a.node.resolve()),str(bundle),*args,'--json'],cwd=out,env=env,capture_output=True,timeout=45)
    raw=x.stdout.decode()
    try:value=json.loads(raw)
    except ValueError:value=raw
    records.append({'case':name,'args':[redact(s) for s in args]+['--json'],'exit':x.returncode,'seconds':round(time.perf_counter()-t,3),'stdout':json.loads(redact(json.dumps(value,ensure_ascii=False))),'stderr':redact(x.stderr.decode())})
    (out/'commands.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
    print(name,x.returncode,flush=True)
    return value
def write(n,v):
    f=out/'inputs'/n
    f.write_text(v if isinstance(v,str) else json.dumps(v,ensure_ascii=False,indent=2)+'\n')
    return str(f)
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
inputs={}
inputs['md']=write('plan.md','# Library Plan\n\nROOM_ALPHA opens at nine. This is a synthetic fixture.\n\n## Cards\n\n| Item | Count |\n|---|---:|\n| Green | 4 |\n| Blue | 6 |\n\nKeep the quiet room tidy.\n')
inputs['xlsx']=write('cards.json',{'sheets':[{'name':'Cards','rows':[['Item','Count'],['Green',4],['Blue',6],['Total','=SUM(B2:B3)']]}]})
inch=914400
ops=[]
for i,(title,text) in enumerate([('Library Plan','ROOM_ALPHA opens at nine.'),('Cards and Counts','Green 4; Blue 6; Total 10.'),('Quiet Room','Keep the quiet room tidy.')]):
    if i:ops.append({'op':'addBlankSlide','target':{'slide':i-1}})
    ops.extend([
      {'op':'addElement','target':{'slide':i},'kind':'textbox','offset':{'x':inch,'y':inch,'cx':8*inch,'cy':inch},'paragraphs':[{'runs':[{'text':title,'fontSize':30,'bold':True}]}]},
      {'op':'addElement','target':{'slide':i},'kind':'rect','offset':{'x':inch,'y':3*inch,'cx':7*inch,'cy':inch},'fill':'#DDEFE5','paragraphs':[{'runs':[{'text':text,'fontSize':20}]}]},
      {'op':'setNotes','target':{'slide':i},'text':'Synthetic library fixture; slide '+str(i+1)}])
inputs['pptx']=write('deck.json',ops)
run('version',['--version'])
run('capabilities',['capabilities'])
for typ,key in [('docx','md'),('xlsx','xlsx'),('pptx','pptx')]:
    args=['create','--type',typ,'--ops' if typ=='pptx' else '--from',inputs[key],'--out',str(out/'outputs'/('plan.'+typ))]
    run('create_'+typ,args)
doc=out/'outputs/plan.docx'
edited=out/'outputs/plan-edited.docx'
run('docx_read',['docs','read',str(doc)])
docops=write('doc-edit.json',[{'op':'findReplace','find':'ROOM_ALPHA','replace':'ROOM_BETA'}])
run('docx_edit',['docs','apply',str(doc),'--ops',docops,'--out',str(edited)])
run('docx_reopen',['docs','read',str(edited)])
bad=write('doc-bad.json',[{'op':'findReplace','find':'ROOM_BETA','replace':'BROKEN'},{'op':'this_op_does_not_exist'}])
before=sha(edited)
run('docx_bad_atomic',['docs','apply',str(edited),'--ops',bad])
doc_atomic={'before':before,'after':sha(edited),'unchanged':before==sha(edited)}
book=out/'outputs/plan.xlsx'
run('xlsx_read',['sheet','read',str(book),'--sheet','Cards','--range','A1:B4'])
cells=write('cells.json',[{'sheet':'Cards','cell':'B2','value':7}])
before=sha(book)
run('xlsx_edit',['sheet','apply',str(book),'--cells',cells,'--out',str(out/'outputs/plan-edited.xlsx')])
xlsx_source_unchanged=before==sha(book)
deck=out/'outputs/plan.pptx'
deckedited=out/'outputs/plan-edited.pptx'
read=run('pptx_read',['slides','read',str(deck),'--full'])
el=next(x['id'] for x in read['detail']['pages'][0]['elements'] if 'ROOM_ALPHA' in x.get('text',''))
edit=write('deck-edit.json',[{'op':'setText','target':{'slide':0,'el':el},'paragraphs':[{'runs':[{'text':'ROOM_BETA opens at ten.','fontSize':20}]}]}])
run('pptx_edit',['slides','apply',str(deck),'--ops',edit,'--out',str(deckedited)])
run('pptx_reopen',['slides','read',str(deckedited),'--full'])
bad=write('deck-bad.json',[{'op':'setText','target':{'slide':999,'el':el},'paragraphs':[]}])
before=sha(deckedited)
run('pptx_bad_atomic',['slides','apply',str(deckedited),'--ops',bad])
pptx_atomic={'before':before,'after':sha(deckedited),'unchanged':before==sha(deckedited)}
run('pptx_audit',['slides','audit',str(deckedited)])
run('render_docx_unavailable',['render',str(edited),'--out',str(out/'preview')])
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main','s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def zipdiff(f,g):
    with zipfile.ZipFile(f) as x,zipfile.ZipFile(g) as y:
        common=set(x.namelist())&set(y.namelist())
        return {'common_parts':len(common),'unchanged_payload_parts':sum(x.read(n)==y.read(n) for n in common),'changed_parts':sorted(n for n in common if x.read(n)!=y.read(n)),'added_parts':sorted(set(y.namelist())-set(x.namelist()))}
with zipfile.ZipFile(edited) as z:
    docxml=ET.fromstring(z.read('word/document.xml'))
    docx={'text':' '.join(docxml.itertext()),'tables':len(docxml.findall('.//w:tbl',ns)),'diff':zipdiff(doc,edited)}
with zipfile.ZipFile(book) as z:
    sheet=ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
    cells=[{'address':c.attrib.get('r'),'formula':c.findtext('s:f',None,ns),'cached':c.findtext('s:v',None,ns)} for c in sheet.findall('.//s:c',ns)]
    xlsx={'cells':cells,'source_unchanged_after_edit_attempt':xlsx_source_unchanged}
with zipfile.ZipFile(deckedited) as z:
    slides=[]
    for n in sorted(n for n in z.namelist() if n.startswith('ppt/slides/slide') and n.endswith('.xml')):
        x=ET.fromstring(z.read(n))
        slides.append({'part':n,'text':[t.text for t in x.findall('.//a:t',ns)],'native_shapes':len(x.findall('.//p:sp',ns)),'pictures':len(x.findall('.//p:pic',ns))})
    pptx={'slides':slides,'diff':zipdiff(deck,deckedited)}
result={'source_sha':'0917fd540c77a4f1dada5820fa9a6136db5ecbf2','node_version':subprocess.check_output([str(a.node.resolve()),'--version']).decode().strip(),
        'docx':docx,'xlsx':xlsx,'pptx':pptx,'atomic':{'docx':doc_atomic,'pptx':pptx_atomic},
        'model_calls':0,'provider_config':'empty isolated JSON','renderer':'not installed in isolated checkout; explicit nonexisting task path prevents launching user app',
        'outputs':[{'file':str(f.relative_to(out)),'bytes':f.stat().st_size,'sha256':sha(f)} for f in (out/'outputs').iterdir() if f.is_file()]}
(out/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
