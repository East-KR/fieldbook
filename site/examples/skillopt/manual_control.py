"""Human-authored policy control; not a learned skill or automatic improvement."""
import argparse,json,pathlib,urllib.request
p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();r=pathlib.Path(a.run)
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
base='http://127.0.0.1:11434'
with opener.open(base+'/api/tags',timeout=5) as f:models=json.load(f)['models']
if not any(m['name']=='qwen3:8b' for m in models):raise SystemExit('already-installed qwen3:8b required')
skill='Output ONLY a valid JSON object, no prose or markdown fences. Exactly two keys: kind and risk. kind is docs for documentation, ui for user interface, api for endpoints/backend. risk is high for removed security/validation/authorization or removed endpoints; otherwise low. Example shape: {"kind":"ui","risk":"low"}.'
rows=[]
for t in json.loads((r/'tasks.json').read_text()):
    payload={'model':'qwen3:8b','messages':[{'role':'system','content':skill},{'role':'user','content':t['intent']}],'stream':False,'think':False,'options':{'temperature':0,'seed':42,'num_predict':256},'keep_alive':'5m'}
    req=urllib.request.Request(base+'/api/chat',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
    with opener.open(req,timeout=120) as f:d=json.load(f)
    text=d['message']['content']
    try:ok=json.loads(text)==json.loads(t['reference'])
    except ValueError:ok=False
    rows.append({'id':t['id'],'split':t['split'],'response':text,'ok':ok,'prompt_eval_count':d.get('prompt_eval_count'),'eval_count':d.get('eval_count')})
result={'kind':'human-authored control, not learned','skill':skill,'rows':rows,'passed':sum(x['ok'] for x in rows),'count':len(rows)}
(r/'manual-control.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
