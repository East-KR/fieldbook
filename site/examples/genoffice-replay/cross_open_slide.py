import argparse,hashlib,json,os,pathlib,shutil,subprocess,zipfile,xml.etree.ElementTree as ET
p=argparse.ArgumentParser()
for k in ['node','bundle','input','out']:p.add_argument('--'+k,required=True,type=pathlib.Path)
a=p.parse_args()
out=a.out.resolve()
if out.exists() and any(out.iterdir()):raise SystemExit('new/empty output required')
out.mkdir(parents=True,exist_ok=True)
(out/'home').mkdir()
f=out/'open-slide-original.pptx'
shutil.copy(a.input,f)
g=out/'open-slide-genoffice-edited.pptx'
env={'PATH':'/usr/bin:/bin','HOME':str(out/'home'),'GENOFFICE_ALLOWED_ROOTS':str(out),'GENOFFICE_USER_DATA':str(out/'home/data'),'GENOFFICE_AUDIT_LOG':str(out/'audit.jsonl')}
commands=[]
def run(args):
    x=subprocess.run([str(a.node.resolve()),str(a.bundle.resolve()),*args,'--json'],cwd=out,env=env,capture_output=True,timeout=30)
    value=json.loads(x.stdout)
    commands.append({'args':[s.replace(str(out),'$RUN') for s in args],'exit':x.returncode,'stdout':json.loads(json.dumps(value).replace(str(out),'$RUN'))})
    assert x.returncode==0,value
    return value['detail']
before=run(['slides','read',str(f),'--full'])
el=next(x for x in before['pages'][0]['elements'] if x.get('text'))
ops=out/'edit.json'
ops.write_text(json.dumps([{'op':'setText','target':{'slide':0,'el':el['id']},'paragraphs':[{'runs':[{'text':'GENOFFICE_IMPORTED_EDIT','fontSize':24}]}]}]))
run(['slides','apply',str(f),'--ops',str(ops),'--out',str(g)])
after=run(['slides','read',str(g),'--full'])
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main'}
with zipfile.ZipFile(f) as z,zipfile.ZipFile(g) as y:
    common=set(z.namelist())&set(y.namelist())
    changed=sorted(n for n in common if z.read(n)!=y.read(n))
    shapes=sum(len(ET.fromstring(y.read(n)).findall('.//p:sp',ns)) for n in y.namelist() if n.startswith('ppt/slides/slide') and n.endswith('.xml'))
result={'source':'previous Open Slide public synthetic5-slide output; no new export benchmark','slides_before':before['slides'],'slides_after':after['slides'],
 'original_first_text':el['text'],'edited_marker_found':any(x.get('text')=='GENOFFICE_IMPORTED_EDIT' for x in after['pages'][0]['elements']),
 'native_shapes_after':shapes,'changed_payload_parts':changed,'input_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'output_sha256':hashlib.sha256(g.read_bytes()).hexdigest(),
 'commands':commands,'limit':'Structural import/edit/reopen only; no new rendered-layout comparison.'}
(out/'cross-result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print({k:v for k,v in result.items() if k!='commands'})
