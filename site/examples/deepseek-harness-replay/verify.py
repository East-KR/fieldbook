"""Verify saved observations, or point at a fresh replay with --run PATH."""
from pathlib import Path
import json,argparse
p=argparse.ArgumentParser();p.add_argument('--run',type=Path,default=Path(__file__).resolve().parent);a=p.parse_args();r=a.run
d=json.loads((r/'result.json').read_text());cmd={x['case']:x for x in json.loads((r/'commands.json').read_text())};s={x['case']:x for x in d['plugin_scenarios']}
assert d['versions']['dsh']=='0.2.3-alpha.4' and d['node']=='v24.22.3' and d['model_calls']==0
assert cmd['version']['stdout'].strip()=='0.2.3-alpha.4'
assert cmd['schema_without_profile']['exit']==1
schema=json.loads(cmd['schema']['stdout']);assert cmd['schema']['exit']==1 and schema['x-cordis']['complete'] is False
assert len(schema['x-cordis']['diagnostics'])==1
for n in ['check_default','write_repeat','missing_provider','invalid_config','invalid_json']:
 assert s[n]['inputs_before']==s[n]['inputs_after'],n
for n in ['write_enabled','consumer_first']:
 assert sum(s[n]['inputs_before'][k]!=v for k,v in s[n]['inputs_after'].items())==2,n
 assert s[n]['result']['files'][0]['normalized']=='{\n  "a": 1,\n  "z": 2\n}\n'
assert sum(x['would_change'] for x in s['write_repeat']['result']['files'])==0
for n in ['missing_provider','invalid_config','invalid_json']:assert s[n]['exit']==0 and not s[n]['report_exists']
def states(n):return next(json.loads(l)['states'] for l in cmd[n]['stdout'].splitlines() if l.startswith('{"event":"fixture-states"'))
assert any(x['name']=='fixture-consumer' and x['state_name']=='PENDING' for x in states('missing_provider'))
assert any(x['name']=='fixture-formatter' and x['state_name']=='FAILED' and 'expected number but got wide' in x['error'] for x in states('invalid_config'))
assert any(x['name']=='fixture-consumer' and x['state_name']=='FAILED' and 'JSON' in x['error'] for x in states('invalid_json'))
def block(n):return (r/(n+'.yml')).read_text().split('- id: agent-instructions\n')[1].split('\n- id:')[0]
assert 'maxBytes: 65536' in block('default_config')
assert 'maxBytes: 128' in block('overlay_one') and 'FIXTURE.md' in block('overlay_one')
assert 'maxBytes: 256' in block('overlay_two') and 'instructionFileCandidates' not in block('overlay_two')
print('PASS: real CLI dumps, patch replacement, file hashes, idempotence, dependency states and startup errors; no model evaluation')
