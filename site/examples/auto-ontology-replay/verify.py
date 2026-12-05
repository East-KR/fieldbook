"""Check saved observations; --run verifies a fresh replay's logical outcomes."""
import argparse,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--run',type=Path,default=Path(__file__).resolve().parent);a=p.parse_args()
d=json.loads((a.run/'result.json').read_text());q={x['case']:x for x in d['queries']};s={x['case']:x for x in d['document_shape']}
assert d['source_sha']=='d1bc33e456f7fbfee792e6e7d2d7c681fc8a6755' and d['model_calls']==0 and not d['python_socket_attempts']
assert q['correct']['sqlite']['rows']==[['North',9000],['South',7000]]
assert q['mapped_v2']['sqlite']['rows']==q['correct']['sqlite']['rows']
assert q['naive_all']['sqlite']['rows']==[[25000]] and q['paid_only']['sqlite']['rows']==[[20000]]
assert q['fanout']['sqlite']['rows']==[['North',21000],['South',7000]]
def joins(name):return {(e['source'],e['target']) for e in q[name]['edges'] if e['props'].get('join')}
assert joins('correct')==joins('fanout') and len(joins('correct'))==2
assert len(q['correct']['edges'])==len(q['fanout']['edges'])==13
assert all(e['props']['refs'][0].startswith('query-correct|') for e in q['correct']['edges'] if e['props'].get('join'))
assert q['unknown_column']['recognized_table'] is True and 'no such column' in q['unknown_column']['sqlite_error']['message']
assert q['unknown_table']['recognized_table'] is False
assert q['stale_on_v2']['recognized_table'] is True and 'no such table: orders' in q['stale_on_v2']['sqlite_error']['message']
assert q['syntax_error']['parse_error']['type']=='SQLSyntaxError'
assert s['valid']['terms']==2 and s['missing_term_id']['accepted'] is False
assert s['dangling_reference']['accepted'] is True and s['dangling_reference']['first_represents']==['t-not-present']
assert s['misspelled_root']['accepted'] is True and s['misspelled_root']['terms']==0
assert d['our_keyword_baseline']=={'net sales':[['term-net','Net Sales']],'ad spend':[]}
print('PASS: authored metric vs SQLite, actual parser edges/refs, schema drift, typed shape/errors and plain LIKE; no model or service evaluation')
