"""Synthetic hook/CLI/MCP experiment. Never installs hooks or starts a collector.

Only pass freshly extracted Beacon1.3.68 binaries and a NEW empty run directory.
The actual Claude/Codex model apps are not run; inputs emulate their hook payloads.
"""
from pathlib import Path
import argparse,os,json,subprocess,sqlite3,stat,time

def replay(binary_dir,root):
    binary_dir=binary_dir.resolve();root=root.resolve()
    if root.exists() and any(root.iterdir()):raise SystemExit('Refusing nonempty run directory')
    root.mkdir(parents=True,exist_ok=True)
    for name in ['home','tmp','endpoint/logs','project-a/.git','project-a/src','project-b/.git','project-c/.git']:(root/name).mkdir(parents=True,exist_ok=True)
    for name,remote in [('project-a','library'),('project-b','garden'),('project-c','library')]:
        (root/name/'.git/HEAD').write_text('ref: refs/heads/main\n')
        (root/name/'.git/config').write_text('[remote "origin"]\n  url = https://example.invalid/fieldbook/'+remote+'.git\n')
    log=root/'endpoint/logs/runtime.jsonl';config=root/'config.json';config.write_text('{}')
    env={'PATH':os.environ['PATH'],'HOME':str(root/'home'),'TMPDIR':str(root/'tmp'),'BEACON_TELEMETRY':'0','DO_NOT_TRACK':'1'}
    transcript=[];observations={};start=time.monotonic()
    def clean(x):
        if isinstance(x,str):return x.replace(str(root),'$RUN').replace(str(binary_dir),'$BIN')
        if isinstance(x,list):return [clean(v) for v in x]
        if isinstance(x,dict):return {k:({**clean(v),'hostname':'synthetic-host'} if k=='endpoint' and isinstance(v,dict) else {'name':'synthetic-user','uid':'test-uid'} if k=='user' else clean(v)) for k,v in x.items()}
        return x
    def command(args,payload=None,hooks=False,cwd='project-a',expect=0):
        p=subprocess.run([str(binary_dir/('beacon-hooks' if hooks else 'beacon')),*args],input=json.dumps(payload) if payload is not None else None,env=env,cwd=root/cwd,capture_output=True,text=True,timeout=20)
        transcript.append({'program':'beacon-hooks' if hooks else 'beacon','args':args,'input':payload,'code':p.returncode,'stdout':p.stdout,'stderr':p.stderr})
        if expect==0:assert p.returncode==0,(args,p.stderr)
        elif expect=='fail':assert p.returncode!=0,(args,p.stdout)
        try:return json.loads(p.stdout)
        except ValueError:return {'code':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    def memory(args,**kw):return command(['memory',*args,'--log-path',str(log),'--json'],**kw)
    sessions=[('claude','fb-claude','project-a','Run offline fixtures for UI snapshots.','The fixture command is npm run check -- --offline.'),('codex','fb-codex','project-a','Keep an accessible name on icon buttons.','Use aria-label for icon-only buttons in the synthetic UI.'),('codex','fb-other','project-b','Use garden fixture data for the other project.','The other project uses garden fixtures.')]
    for platform,sid,project,prompt,reply in sessions:
        common={'session_id':sid,'cwd':str(root/project)}
        command(['--platform',platform,'--log',str(log),'--config',str(config),'prompt-submit'],{**common,'prompt':prompt},hooks=True,cwd=project)
        command(['--platform',platform,'--log',str(log),'--config',str(config),'stop' if platform=='claude' else 'codex-assistant-response'],{**common,'last_assistant_message':reply},hooks=True,cwd=project)
    events=[json.loads(l) for l in log.read_text().splitlines()]
    observations['hook_events']=[{'harness':e['harness']['name'],'action':e['event']['action'],'trace':e.get('trace',{}).get('id'),'has_content':e.get('content',{}).get('included',False)} for e in events]
    (root/'runtime-redacted.jsonl').write_text(''.join(json.dumps(clean(e),ensure_ascii=False)+'\n' for e in events))
    ta='session:claude_code:fb-claude';tb='session:codex_cli:fb-codex';tc='session:codex_cli:fb-other'
    def candidate(trace,title,body,kind='workflow'):
        return memory(['candidates','create','--trace',trace,'--kind',kind,'--title',title,'--body',body])
    c1=candidate(ta,'Offline snapshot workflow','Draft: use offline fixtures.')
    observations['before_approval']=memory(['list'])
    approved=memory(['candidates','approve',c1['id'],'--body','Run npm run check -- --offline for synthetic UI snapshots.','--reason','Synthetic reviewed fixture'])
    m1=approved['memory'];observations['review_edit']={'draft':c1['body'],'approved':m1['body']}
    c2=candidate(tb,'Accessible icon buttons','Keep aria-label on icon-only buttons.','convention');m2=memory(['candidates','approve',c2['id']])['memory']
    cb=candidate(tc,'Garden fixture scope','Use garden fixtures only.');mb=memory(['candidates','approve',cb['id']])['memory']
    observations['cli_scope']={name:memory(['list','--project',str(root/name)]) for name in ['project-a','project-b','project-c']}
    def mcp(label,cwd,calls):
        requests=[{'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2024-11-05','capabilities':{},'clientInfo':{'name':label,'version':'fixture-1'}}}]
        requests += [{'jsonrpc':'2.0','id':i+2,'method':'tools/list' if name=='tools/list' else 'tools/call','params':{} if name=='tools/list' else {'name':name,'arguments':args}} for i,(name,args) in enumerate(calls)]
        p=subprocess.run([str(binary_dir/'beacon'),'mcp','serve','--transport','stdio','--log-path',str(log)],input=''.join(json.dumps(x)+'\n' for x in requests),env=env,cwd=root/cwd,capture_output=True,text=True,timeout=20)
        assert p.returncode==0,p.stderr
        responses=[json.loads(l) for l in p.stdout.splitlines()]
        transcript.append({'program':'beacon mcp serve','client':label,'cwd':cwd,'requests':requests,'responses':responses,'stderr':p.stderr})
        return responses
    def data(response):
        result=response.get('result',{})
        if result.get('isError'):return {'error':result['content'][0]['text']}
        return json.loads(result['content'][0]['text'])
    observations['client_claude']=mcp('fixture-claude-client','project-a',[('tools/list',{}),('search_memory',{'q':'offline'}),('get_memory',{'id':m2['id']})])
    observations['client_codex']=mcp('fixture-codex-client','project-a',[('search_memory',{'q':'offline'}),('get_memory_context',{'task':'aria-label'})])
    observations['project_b_mcp']=mcp('fixture-other-project','project-b',[('search_memory',{'q':'offline'}),('search_memory',{'project':str(root/'project-a'),'q':'offline'}),('get_memory',{'id':m1['id']}),('search_memory',{'project':str(root/'project-a/src'),'q':'offline'}),('search_memory',{'project':str(root/'project-c'),'q':'offline'})])
    assert data(observations['client_claude'][2])['returned']==1
    assert data(observations['client_codex'][1])['returned']==1
    b=observations['project_b_mcp'];assert data(b[1])['returned']==0 and data(b[2])['returned']==1 and data(b[3])['id']==m1['id']
    assert data(b[4])['returned']==1
    observations['failures']={
        'wrong_trace':memory(['candidates','create','--trace','session:claude:fb-claude','--kind','workflow','--title','Missing','--body','No evidence'],expect='fail'),
        'approve_again':memory(['candidates','approve',c1['id'],'--body','Post-approval edit'],expect='fail'),
        'delete_command':command(['memory','delete',m1['id']]),
    }
    observations['after_delete_attempt']=memory(['show',m1['id']])
    assert observations['after_delete_attempt']['id']==m1['id']
    dry=memory(['evaluations','run','--dry-run','--trace',ta]);observations['evaluator_dry_run']=dry
    rejected=candidate(tb,'Reject this draft','Deliberately rejected synthetic draft.');memory(['candidates','reject',rejected['id'],'--reason','Fixture rejection'])
    observations['failures']['approve_rejected']=memory(['candidates','approve',rejected['id']],expect='fail')
    replacement=candidate(ta,'Seeded offline snapshot workflow','Run npm run check -- --offline --seed 42 for synthetic UI snapshots.')
    mr=memory(['candidates','approve',replacement['id']])['memory']
    observations['superseded']=memory(['candidates','supersede',c1['id'],'--replacement',mr['id'],'--reason','Synthetic replacement'])
    observations['after_supersede']=mcp('fixture-codex-after-update','project-a',[('search_memory',{'q':'offline'}),('get_memory',{'id':m1['id']}),('get_memory',{'id':mr['id']}),('delete_memory',{'id':mr['id']})])
    assert data(observations['after_supersede'][1])['returned']==1
    assert 'error' in data(observations['after_supersede'][2])
    db=root/'endpoint/memory.db'
    with sqlite3.connect('file:'+str(db)+'?mode=ro',uri=True) as conn:
        observations['physical_store']={'memory_rows':conn.execute('SELECT count(*) FROM memories').fetchone()[0],'superseded_rows':conn.execute('SELECT count(*) FROM memories WHERE superseded_by IS NOT NULL AND superseded_by != ""').fetchone()[0],'mode':oct(stat.S_IMODE(db.stat().st_mode))}
    observations.update(version=command(['version']),elapsed_seconds=round(time.monotonic()-start,3),model_calls=0,evaluator_calls=0,source='Direct synthetic hook payload replay, real local binaries, synthetic MCP clients; no actual harness model apps/configuration',redaction='Run/binary paths tokenized; OS endpoint/user metadata replaced. Original DB/log stays local only.')
    (root/'result.json').write_text(json.dumps(clean(observations),ensure_ascii=False,indent=2)+'\n')
    (root/'commands-redacted.json').write_text(json.dumps(clean(transcript),ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'version':observations['version'],'hook_events':observations['hook_events'],'cli_scope_counts':{k:len(v) for k,v in observations['cli_scope'].items()},'physical_store':observations['physical_store'],'elapsed_seconds':observations['elapsed_seconds'],'model_calls':0,'evaluator_calls':0},ensure_ascii=False,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--binaries',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();replay(a.binaries,a.out)
