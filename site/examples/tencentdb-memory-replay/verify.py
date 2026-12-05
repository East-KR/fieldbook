import json,pathlib,runpy
r=pathlib.Path(__file__).resolve().parent
d=json.loads((r/'result.json').read_text())
assert not d['degraded'] and all(d['saved']['l0']) and all(d['saved']['l1'])
assert d['before']['l0']==3 and d['before']['l1']==4
assert d['before']['fts']==['a-doc'] and d['before']['b_query_a']==[]
assert len(d['before']['projectA'])==3 and len(d['before']['writer'])==2 and len(d['before']['reader'])==1
assert len(d['before']['recordIds_probe'])==4
assert d['failures']['missing_isolation']['returned']['userId']=='default'
assert d['failures']['invalidFts']['returned']==[] and d['failures']['invalidFts']['error_logs']
assert not d['afterSingle']['wrong_filter_deleted'] and d['afterSingle']['right_filter_deleted']
assert d['afterSingle']['deleted_id_rows']['n']==0 and d['afterSingle']['l0']==3
assert d['persisted']['code']==['a-code']
assert d['afterClear']['result']=={'l0Deleted':2,'l1Deleted':1,'profilesDeleted':0}
assert d['afterClear']['remaining']==['a-reader','b-doc']
assert d['stress']['a_limit1']==[] and d['stress']['a_limit2']==['a-weak']
assert d['model_calls']==d['embedding_calls']==0 and d['fetch_calls']==[]
f=runpy.run_path(str(r/'format_id.py'))['format_id']
assert [f(n) for n in [0,7,1234]]==['BOOK_000','BOOK_007','BOOK_1234']
print('PASS: real SQLite/FTS save, persist, scoped query/delete and selective clear observations')
print('PASS: observed recordIds/default-isolation/FTS candidate-limit boundaries and authored code fixture')
print('Scope: manually supplied L1, no model extraction, semantic embedding, team Hub auth or secure erase evaluation')
