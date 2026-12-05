"""Ordinary deterministic file-formatting plugins; no model/provider or shell tasks."""
import argparse,hashlib,json,os,pathlib,shutil,subprocess,time
p=argparse.ArgumentParser()
for k in ['node','runtime','out']:p.add_argument('--'+k,required=True,type=pathlib.Path)
a=p.parse_args()
node=a.node.resolve();runtime=a.runtime.resolve();out=a.out.resolve();here=pathlib.Path(__file__).resolve().parent
if out.exists() and any(out.iterdir()):raise SystemExit('output must be new or empty')
os.umask(0o077);out.mkdir(parents=True,exist_ok=True)
for n in ['home','tmp','cli-project']:(out/n).mkdir()
env={'PATH':str(node.parent)+':/usr/bin:/bin','HOME':str(out/'home'),'TMPDIR':str(out/'tmp'),'DSH_HOME':str(out/'home/dsh'),'DO_NOT_TRACK':'1'}
redact=lambda s:s.replace(str(out),'$RUN').replace(str(runtime),'$RUNTIME')
records=[]
def run(name,entry,args,cwd):
 t=time.perf_counter()
 x=subprocess.run([str(node),str(entry),*args],env=env,cwd=cwd,capture_output=True,timeout=40)
 row={'case':name,'args':args,'exit':x.returncode,'seconds':round(time.perf_counter()-t,3),'stdout':redact(x.stdout.decode()),'stderr':redact(x.stderr.decode())}
 records.append(row);(out/'commands.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
 print(name,x.returncode,flush=True)
 return row
cli=runtime/'node_modules/@deepseek-ai/dsh/lib/bin.js'
cwd=out/'cli-project'
patch1=cwd/'one.yml';patch2=cwd/'two.yml'
patch1.write_text('- id: agent-instructions\n  config:\n    maxBytes: 128\n    instructionFileCandidates: [FIXTURE.md]\n')
patch2.write_text('- id: agent-instructions\n  config:\n    maxBytes: 256\n')
for name,args in [('version',['--version']),('help',['--help']),('schema_without_profile',['--dump-config-schema']),('schema',['headless','--dump-config-schema']),('default_config',['headless','--dump-default-config']),('overlay_one',['headless','--patch','one.yml','--dump-config']),('overlay_two',['headless','--patch','one.yml','--patch','two.yml','--dump-config'])]:run(name,cli,args,cwd)
for name in ['default_config','overlay_one','overlay_two']:
 text=next(x['stdout'] for x in records if x['case']==name)
 (out/(name+'.yml')).write_text(text)
cordis=runtime/'node_modules/@deepseek-ai/cordis/bin.js'
scenarios=[]
def fixture(name,write=None,reverse=False,missing=False,badcfg=False,badjson=False,existing=None):
 folder=existing or out/name
 if existing is None:
  folder.mkdir();(folder/'node_modules').symlink_to(runtime/'node_modules',target_is_directory=True)
  for f in ['formatter.mjs','consumer.mjs','diagnose.mjs']:shutil.copy(here/f,folder/f)
  (folder/'records.json').write_text('{oops' if badjson else '{"z":2,"a":1}')
  (folder/'NOTES.md').write_bytes(b'# Fixture  \r\n\r\nKeep cards tidy.   \r\n')
 provider='- name: ./formatter.mjs\n'
 if write is not None or badcfg:
  provider+='  config:\n'+('    indent: wide\n' if badcfg else '    write: '+str(write).lower()+'\n')
 consumer='- name: ./consumer.mjs\n'
 (folder/'cordis.yml').write_text((consumer if missing else (consumer+provider if reverse else provider+consumer))+'- name: ./diagnose.mjs\n')
 hashes=lambda:{f:hashlib.sha256((folder/f).read_bytes()).hexdigest() for f in ['records.json','NOTES.md']}
 before=hashes();log=run(name,cordis,[],folder);after=hashes()
 result=json.loads((folder/'formatter-result.json').read_text()) if (folder/'formatter-result.json').exists() else None
 scenarios.append({'case':name,'exit':log['exit'],'inputs_before':before,'inputs_after':after,'result':result,'report_exists':result is not None})
 return folder
fixture('check_default')
normal=fixture('write')
# First write omitted above: now explicitly apply true, then repeat for idempotence.
fixture('write_enabled',write=True,existing=normal)
fixture('write_repeat',write=True,existing=normal)
fixture('consumer_first',write=True,reverse=True)
fixture('missing_provider',missing=True)
fixture('invalid_config',write=True,badcfg=True)
fixture('invalid_json',write=True,badjson=True)
versions={}
for n in ['dsh','cordis','schemastery','cordis-plugin-loader','cordis-plugin-include']:
 versions[n]=json.loads((runtime/'node_modules/@deepseek-ai'/n/'package.json').read_text())['version']
data={'versions':versions,'node':subprocess.check_output([str(node),'--version']).decode().strip(),'source_read_sha':'da0d9842537f4ce472691d53ad9467eaa5a0b0a8',
 'source_runtime_note':'npm metadata had no gitHead; source snapshot and npm release are separately identified, not asserted byte-identical',
 'model_calls':0,'new_keys':False,'cli_config_only':True,'plugin_scenarios':scenarios,
 'limits':['Own Cordis plugins execute deterministic code; no model chose tools or edits.','Only configuration dumps of the full harness; no headless agent run, server or existing session access.']}
(out/'result.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
