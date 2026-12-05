"""Public, keyless literature primitives; no agent/model launches or user config.
Raw paper bodies remain in --out; manifest exports hashes/metadata, not full papers.
"""
import argparse,hashlib,json,os,pathlib,subprocess,time
p=argparse.ArgumentParser()
p.add_argument('--binary',required=True,type=pathlib.Path)
p.add_argument('--out',required=True,type=pathlib.Path)
p.add_argument('--discovery-controls',action='store_true')
a=p.parse_args()
binary=a.binary.resolve()
out=a.out.resolve()
if out.exists() and any(out.iterdir()):raise SystemExit('output must be new or empty')
out.mkdir(parents=True,exist_ok=True)
for n in ['home','tmp','data','cache','config','raw']: (out/n).mkdir()
env={'PATH':'/usr/bin:/bin','HOME':str(out/'home'),'TMPDIR':str(out/'tmp'),
     'ORX_DATA_DIR':str(out/'data'),'ORX_CACHE_DIR':str(out/'cache'),
     'XDG_CONFIG_HOME':str(out/'config'),'ORX_NO_UPDATE_CHECK':'1','DO_NOT_TRACK':'1'}
if os.environ.get('NODE_EXTRA_CA_CERTS'):env['NODE_EXTRA_CA_CERTS']=os.environ['NODE_EXTRA_CA_CERTS']
cases=[
 ('version',['--version']),
 ('keyword_attention',['discover','keyword','Attention Is All You Need','--limit','3']),
 ('embedding_attention',['discover','embedding','Attention Is All You Need','--limit','3']),
 ('keyword_rag',['discover','keyword','Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks','--limit','3']),
 ('embedding_rag',['discover','embedding','Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks','--limit','3']),
 ('attention_report',['paper','1706.03762']),
 ('attention_full',['paper','1706.03762','--full']),
 ('attention_v1',['paper','1706.03762v1','--full']),
 ('rag_report',['paper','2005.11401']),
 ('rag_full',['paper','2005.11401','--full']),
 ('bad_limit',['discover','keyword','Attention Is All You Need','--limit','0']),
 ('bad_pubmed',['paper','not-a-pmid','--source','pubmed']),
 ('missing_paper',['paper','0000.00000','--full']),
]
if a.discovery_controls:
    cases=[
      ('keyword_attention_historical',['discover','keyword','Attention Is All You Need','--limit','3','--prioritize','historical','--published-before','2018-01-01']),
      ('embedding_attention_historical',['discover','embedding','Attention Is All You Need','--limit','3','--prioritize','historical','--published-before','2018-01-01']),
      ('embedding_rag_historical',['discover','embedding','Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks','--limit','3','--prioritize','historical','--published-before','2021-12-31']),
    ]
results=[]
for name,args in cases:
    t=time.monotonic()
    try:
        x=subprocess.run([str(binary),'--no-telemetry',*args],env=env,cwd=out,capture_output=True,timeout=80)
        stdout,stderr,code=x.stdout,x.stderr,x.returncode
    except subprocess.TimeoutExpired as e:
        stdout,stderr,code=e.stdout or b'',e.stderr or b'',124
    (out/'raw'/f'{name}.stdout').write_bytes(stdout)
    (out/'raw'/f'{name}.stderr').write_bytes(stderr)
    row={'case':name,'args':['--no-telemetry',*args],'exit':code,'elapsed_seconds':round(time.monotonic()-t,3),
         'stdout_bytes':len(stdout),'stdout_sha256':hashlib.sha256(stdout).hexdigest(),
         'stderr':stderr.decode(errors='replace').replace(str(out),'$RUN')}
    if args[0]=='discover' and code==0:
        hits=json.loads(stdout)
        row['hits']=[{k:h.get(k) for k in ['source','id','title','publicationDate']} for h in hits]
    if name=='version':row['version']=stdout.decode().strip()
    results.append(row)
    print(name,code,len(stdout),row['elapsed_seconds'],flush=True)
manifest={'cases':results,'agent_model_calls':0,'agent_launches':0,'keys_supplied':False,
          'notes':['Public query and paper IDs go to alphaXiv services. No packet capture.',
                   'Raw paper/report outputs remain local; no complete paper redistribution.',
                   'Ranking and upstream text can change. Manifest is an observation, not a universal score.',
                   'Server-side semantic embedding inference and report generation history are not measured.']}
(out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
