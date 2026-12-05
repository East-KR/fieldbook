import argparse,hashlib,importlib.metadata,json,pathlib,sys
import anydoc
p=argparse.ArgumentParser()
p.add_argument('--inputs',required=True,type=pathlib.Path)
p.add_argument('--out',required=True,type=pathlib.Path)
a=p.parse_args()
a.out.mkdir(parents=True,exist_ok=True)
events=[]
def audit(event,args):
    if event.startswith('socket.'):
        events.append(event)
        if event in ['socket.connect','socket.getaddrinfo']:raise RuntimeError('Network disabled for synthetic local comparison')
sys.addaudithook(audit)
records=[]
for f in sorted(a.inputs.iterdir()):
    if f.suffix not in ['.docx','.xlsx','.pptx']:continue
    data=f.read_bytes()
    text=anydoc.to_markdown_bytes(data,ocr='reject')
    (a.out/(f.name+'.md')).write_text(text)
    records.append({'file':f.name,'input_sha256':hashlib.sha256(data).hexdigest(),'output_chars':len(text),
       'has_room_beta':'ROOM_BETA' in text.replace('\\_','_'),'has_formula_literal':'SUM(B2:B3)' in text,
       'total_lines':[s for s in text.splitlines() if 'Total' in s],
       'has_native_geometry':any(x in text for x in ['p:sp','cx=','cy='])})
d={'versions':{'firecrawl-anydoc':importlib.metadata.version('firecrawl-anydoc')},'runs':records,'python_socket_events':events,
   'scope':'Markdown extraction of the exact GenOffice output bytes; not an editing or renderer benchmark'}
(a.out/'comparison.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(d,ensure_ascii=False,indent=2))
