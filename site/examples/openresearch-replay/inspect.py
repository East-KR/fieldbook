"""Deterministic lexical checks, not an entailment or citation-quality evaluator.
uv run --with pymupdf==1.26.7 python -I inspect.py --run ... --controls ... --pdf-dir ... --out ...
"""
import argparse,hashlib,json,pathlib,re
import fitz
p=argparse.ArgumentParser()
for name in ['run','controls','pdf-dir','out']:p.add_argument('--'+name,required=True,type=pathlib.Path)
a=p.parse_args()
rows=json.loads((a.run/'manifest.json').read_text())['cases']+json.loads((a.controls/'manifest.json').read_text())['cases']
discovery=[]
for row in rows:
    if 'hits' not in row:continue
    target='1706.03762' if 'attention' in row['case'] else '2005.11401'
    ids=[h['id'] for h in row['hits']]
    discovery.append({'case':row['case'],'returned':len(ids),'target':target,'target_rank':ids.index(target)+1 if target in ids else None,'ids':ids})
pdfs=[]
pages={}
for name in ['attention-v1','attention-v7','rag-v4']:
    f=a.pdf_dir/(name+'.pdf')
    d=fitz.open(f)
    texts=[x.get_text() for x in d]
    pages[name]=texts
    pdfs.append({'file':f.name,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'bytes':f.stat().st_size,'pages':len(d)})
raw=lambda n:(a.run/'raw'/(n+'.stdout')).read_text()
has=lambda s,t:t in s
checks={
 'attention_v1_pdf_41_0':has(' '.join(pages['attention-v1']),'41.0'),
 'attention_v1_pdf_no_41_8':not has(' '.join(pages['attention-v1']),'41.8'),
 'attention_v1_cli_no_41_8':not has(raw('attention_v1'),'41.8'),
 'attention_v7_table_p8_28_4_and_41_8':all(has(pages['attention-v7'][7],n) for n in ['28.4','41.8']),
 'attention_v7_body_p8_41_0':has(pages['attention-v7'][7],'41.0'),
 'attention_report_preserves_discrepancy':all(has(raw('attention_report'),n) for n in ['28.4','41.8','41.0']),
 'attention_full_preserves_discrepancy':all(has(raw('attention_full'),n) for n in ['28.4','41.8','41.0']),
 'attention_v1_header_versionless':raw('attention_v1').splitlines()[0]=='alphaXiv: https://www.alphaxiv.org/abs/1706.03762',
 'rag_pdf_and_cli_formulations':all(all(t in s for t in ['RAG-Sequence','RAG-Token']) for s in [' '.join(pages['rag-v4']),raw('rag_full'),raw('rag_report')]),
 'rag_pdf_and_cli_relative_factuality':all('hallucinate less' in s for s in [' '.join(pages['rag-v4']),raw('rag_full')]),
}
result={'discovery':discovery,'paper_pdfs':pdfs,'checks':checks,'pymupdf':fitz.VersionBind,
 'retrieval':[{'case':r['case'],'bytes':r['stdout_bytes'],'sha256':r['stdout_sha256']} for r in rows if r['case'] in ['attention_report','attention_full','attention_v1','rag_report','rag_full']],
 'failures':[{'case':r['case'],'exit':r['exit'],'stderr':r['stderr']} for r in rows if r['case'] in ['bad_limit','bad_pubmed','missing_paper']],
 'agent_model_calls':0,'agent_launches':0,'paid_api_cost_usd':0,
 'manual_review':[{'claim':'Attention EN-DE big 28.4','decision':'supported within WMT2014 benchmark; PDF v7 Table2 p8'},
                  {'claim':'Attention EN-FR always 41.8, including v1','decision':'reject: v1 41.0; v7 abstract/table 41.8 vs section6.1 41.0; cite version and location'},
                  {'claim':'RAG-Sequence and RAG-Token condition on identical document granularity','decision':'reject: PDF v4 section2.1 distinguishes sequence from per-token marginalization'},
                  {'claim':'RAG eliminates all hallucinations','decision':'unsupported: PDF v4 section4.2 describes relative qualitative improvement over BART, not zero errors'}],
 'limit':'String presence supports navigation; human source reading above is not automated entailment or a generated-answer evaluation.'}
a.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
assert all(checks.values()),checks
