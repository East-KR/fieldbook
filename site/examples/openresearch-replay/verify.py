import json,pathlib
r=pathlib.Path(__file__).resolve().parent
d=json.loads((r/'inspection.json').read_text())
assert all(d['checks'].values())
f={x['case']:x['exit'] for x in d['failures']}
assert f=={'bad_limit':2,'bad_pubmed':1,'missing_paper':1}
assert d['agent_model_calls']==d['agent_launches']==d['paid_api_cost_usd']==0
rows={x['case']:x for x in d['discovery']}
assert rows['keyword_attention']['target_rank']==3
assert rows['embedding_attention']['target_rank'] is None
assert rows['keyword_rag']['target_rank']==1
assert rows['embedding_rag']['target_rank'] is None
assert rows['embedding_rag_historical']['target_rank']==1
print('PASS: observed ranking, source/version checks and failure codes match the saved experiment')
print('PASS: no agent launch or paid model API; server-side embedding inference was not measured')
print('Scope: lexical checks plus manual source reading; not an automated entailment or answer-quality score')
