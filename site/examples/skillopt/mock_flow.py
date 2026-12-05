"""Reproduce mock split isolation, staging, adoption and re-run in a throwaway project."""
import argparse,hashlib,json,os,pathlib,subprocess,sys
p=argparse.ArgumentParser();p.add_argument('--repo',required=True);p.add_argument('--out',required=True);a=p.parse_args()
repo=pathlib.Path(a.repo).resolve();out=pathlib.Path(a.out).resolve()
if out.exists() and any(out.iterdir()):raise SystemExit('--out must be empty')
out.mkdir(parents=True,exist_ok=True)
for d in ['home','tmp','project','state','logs']:(out/d).mkdir()
project=out/'project';live=project/'SKILL.md';initial='---\nname: fixture-json\ndescription: Synthetic JSON formatting fixture.\n---\n\n# Synthetic skill\n';live.write_text(initial)
cfg=out/'home/.skillopt-sleep';cfg.mkdir()
(cfg/'config.json').write_text(json.dumps({'backend':'mock','evolve_memory':False,'target_task_filter':False,'gate_metric':'hard','auto_adopt':False,'state_dir':str(out/'state'),'test_fraction':0.2}))
tasks=[]
for split in ['train','val','test']:
    for i in range(2):tasks.append(dict(id=f'{split}-{i}',project=str(project),intent=f'Return {split} fixture record {i} as JSON.',reference_kind='exact',reference=json.dumps({'split':split,'fixture':i},separators=(',',':')),tags=['rule:json-only'],split=split))
def payload(ts):return dict(format='skillopt_sleep.tasks.v1',reviewed=True,project=str(project),tasks=ts)
(out/'disjoint.json').write_text(json.dumps(payload(tasks),indent=2))
overlap=json.loads(json.dumps(tasks))
for t in overlap:t['intent']='Return fixture as JSON.';t['reference']='{"fixture":true}'
(out/'overlap.json').write_text(json.dumps(payload(overlap),indent=2))
env={'PATH':os.environ.get('PATH','/usr/bin:/bin'),'HOME':str(out/'home'),'TMPDIR':str(out/'tmp'),'PYTHONPATH':str(repo)}
def run(name,command):
    r=subprocess.run([sys.executable,'-m','skillopt_sleep']+command+['--project',str(project),'--target-skill-path','SKILL.md','--backend','mock','--json'],env=env,capture_output=True,text=True,timeout=30)
    (out/'logs'/f'{name}.json').write_text(r.stdout);(out/'logs'/f'{name}.stderr.txt').write_text(r.stderr)
    if r.returncode:raise RuntimeError(r.stderr)
    return json.loads(r.stdout)
first=run('overlap',['run','--tasks-file',str(out/'overlap.json')]);second=run('disjoint',['run','--tasks-file',str(out/'disjoint.json')])
before=live.read_text();proposed=(pathlib.Path(second['staging_dir'])/'proposed_SKILL.md').read_text()
adopt=run('adopt',['adopt','--legacy','--staging',second['staging_dir']]);after=live.read_text()
third=run('after-adopt',['run','--tasks-file',str(out/'disjoint.json')])
summary={'overlap':{k:first.get(k) for k in ['baseline','candidate','gate_action','accepted','n_tasks','n_accepted_edits']},'disjoint':{k:second.get(k) for k in ['baseline','candidate','gate_action','accepted','n_tasks','n_accepted_edits','adopted']},'before_adopt_unchanged':before==initial,'proposed_has_json_rule':'output only valid JSON' in proposed,'after_adopt_matches_proposed':after==proposed,'after_adopt':{k:third.get(k) for k in ['baseline','candidate','gate_action','accepted','n_accepted_edits']},'split_ids':{s:[t['id'] for t in tasks if t['split']==s] for s in ['train','val','test']},'mock_only':True,'adopt_target':'throwaway project/SKILL.md'}
(out/'result.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
