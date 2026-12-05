"""Scripted gate semantics, not an LLM accuracy benchmark."""
import argparse,json,pathlib,sys
p=argparse.ArgumentParser();p.add_argument('--repo',required=True);a=p.parse_args();sys.path.insert(0,str(pathlib.Path(a.repo).resolve()))
from skillopt_sleep.backend import Backend
from skillopt_sleep.consolidate import consolidate
from skillopt_sleep.types import TaskRecord,EditRecord
from skillopt_sleep.memory import apply_edits_detailed
plain='# Manual policy\nKeep the human-written section.'
new,applied,unmatched=apply_edits_detailed(plain,[EditRecord(target='skill',op='replace',anchor='Keep the human-written section.',content='replacement')])
print(json.dumps({'protected_region_probe':True,'applied':len(applied),'unmatched':len(unmatched),'handwritten_survived':'Keep the human-written section.' in new}))
class Fixed(Backend):
    name='scripted-gate-only'
    def attempt(self,t,skill,memory,sample_id=0):
        candidate='candidate-rule' in skill
        return str(int((not candidate) if t.id=='val-B' else candidate))
    def judge(self,t,response):return float(response),float(response),'scripted control score'
    def reflect(self,*args,**kwargs):return [EditRecord(target='skill',op='add',content='candidate-rule')]
tasks=[TaskRecord(id='train',project='fixture',intent='train',split='train')]+[TaskRecord(id='val-'+c,project='fixture',intent='different '+c,split='val') for c in 'ABC']
for flag in [False,True]:
    r=consolidate(Fixed(),tasks,'# Fixture','',evolve_memory=False,gate_metric='hard',gate_no_regression=flag)
    print(json.dumps({'gate_no_regression':flag,'baseline':r.baseline_score,'final_candidate':r.candidate_score,'accepted':r.accepted,'action':r.gate_action,'trials':r.gate_trials},indent=2))
