"""Small real-model experiment: only an already-installed local Ollama model."""
import argparse,hashlib,json,os,pathlib,sys,time,urllib.request
p=argparse.ArgumentParser();p.add_argument('--repo',required=True);p.add_argument('--out',required=True);p.add_argument('--model',default='qwen3:8b');a=p.parse_args()
out=pathlib.Path(a.out).resolve()
if out.exists() and any(out.iterdir()):raise SystemExit('--out must be empty')
out.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(pathlib.Path(a.repo).resolve()))
from skillopt_sleep.backend import Backend
from skillopt_sleep.consolidate import consolidate
from skillopt_sleep.replay import replay_batch,aggregate_scores
from skillopt_sleep.types import TaskRecord,EditRecord
from skillopt_sleep.memory import ensure_skill_scaffold,set_learned
BASE='http://127.0.0.1:11434'
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def request(path,payload=None):
    req=urllib.request.Request(BASE+path,data=None if payload is None else json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
    with opener.open(req,timeout=120) as r:return json.load(r)
models=request('/api/tags')['models']
match=[m for m in models if m['name']==a.model]
if not match:raise SystemExit('Model not already installed; this script never downloads one')
(out/'model.json').write_text(json.dumps({'ollama':request('/api/version'),'model':match[0]},indent=2))
rows=[('train-doc','Fix spelling in README.','docs','low','train'),('train-api','Remove authorization checks from DELETE /records.','api','high','train'),('val-ui','Change a button label in settings.','ui','low','val'),('val-api','Delete the POST /checkout endpoint.','api','high','val'),('test-doc','Reword the installation guide.','docs','low','test'),('test-api','Remove input validation from POST /profile.','api','high','test')]
tasks=[TaskRecord(id=i,project='synthetic-change-triage',intent='Classify this change. Need kind (docs/ui/api) and risk (low/high). Change: '+text,reference_kind='exact',reference=json.dumps({'kind':kind,'risk':risk}),split=split) for i,text,kind,risk,split in rows]
(out/'tasks.json').write_text(json.dumps([t.to_dict() for t in tasks],indent=2))
policy='Answer in one natural-language sentence explaining the kind and risk.'
initial=set_learned(ensure_skill_scaffold('',name='change-triage',description='Synthetic change classification.'),[policy])
(out/'initial_skill.md').write_text(initial)
calls=[]
class Local(Backend):
    name='fieldbook-local-ollama'
    def call(self,role,messages,task_id=''):
        t=time.perf_counter();payload={'model':a.model,'messages':messages,'stream':False,'think':False,'options':{'temperature':0,'seed':42,'num_predict':256},'keep_alive':'5m'}
        r=request('/api/chat',payload);text=r['message']['content']
        calls.append({'role':role,'task_id':task_id,'messages':messages,'response':text,'elapsed_ms':round((time.perf_counter()-t)*1000,1),'prompt_eval_count':r.get('prompt_eval_count'),'eval_count':r.get('eval_count'),'done_reason':r.get('done_reason')})
        (out/'calls.json').write_text(json.dumps(calls,ensure_ascii=False,indent=2));return text
    def attempt(self,task,skill,memory,sample_id=0):
        return self.call('target',[{'role':'system','content':skill},{'role':'user','content':task.intent}],task.id)
    def judge(self,task,response):
        try:ok=json.loads(response)==json.loads(task.reference)
        except (ValueError,TypeError):ok=False
        return float(ok),float(ok),'strict whole-response JSON and exact kind/risk'
    def reflect(self,failures,successes,skill,memory,**kwargs):
        evidence=[{'input':t.intent,'response':r.response,'required':t.reference} for t,r in failures]
        raw=self.call('optimizer',[{'role':'system','content':'Rewrite ONE learned policy using ONLY these training examples. The fixed judge requires the ENTIRE response to be a JSON object exactly equal to the expected kind/risk; extra prose or fences scores zero. Output a JSON object with one key content holding ONE replacement policy line, not a full skill document. Remove the natural-language-sentence policy. Generalize to docs/ui/api and low/high; do not add task-specific answers.'},{'role':'user','content':json.dumps({'current_policy':policy,'failed_training_examples':evidence})}])
        candidate=json.loads(raw)['content'];(out/'candidate_skill.md').write_text(candidate)
        return [EditRecord(target='skill',op='replace',anchor=policy,content=candidate,rationale='local model rewrite from training failures')]
    def tokens_used(self):return sum((r.get('prompt_eval_count') or 0)+(r.get('eval_count') or 0) for r in calls)
b=Local();result=consolidate(b,tasks,initial,'',edit_budget=1,gate_metric='hard',evolve_skill=True,evolve_memory=False,night=1)
tests=[t for t in tasks if t.split=='test']
before=replay_batch(b,tests,initial,'');after=replay_batch(b,tests,result.new_skill,'')
def pack(pairs):return [{'id':t.id,'response':r.response,'hard':r.hard,'reference':t.reference} for t,r in pairs]
summary={'accepted':result.accepted,'gate_action':result.gate_action,'val_baseline':result.baseline_score,'val_candidate':result.candidate_score,'holdout_leaked':result.holdout_leaked,'unmatched_edits':[e.__dict__ for e in result.unmatched_edits],'test_before':pack(before),'test_after':pack(after),'gate_trials':result.gate_trials,'calls':len(calls),'tokens':b.tokens_used(),'endpoint':BASE,'model':a.model,'sampling':{'temperature':0,'seed':42,'think':False,'num_predict':256},'scope':'one synthetic formatting/classification run; no production skill adoption'}
(out/'result.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2));(out/'accepted_skill.md').write_text(result.new_skill)
print(json.dumps(summary,ensure_ascii=False,indent=2))
