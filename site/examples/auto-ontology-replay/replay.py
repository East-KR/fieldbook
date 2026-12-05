"""Synthetic ontology definition, actual upstream in-memory parser, SQLite baseline.

No full service, model or fake DAL. Only our two tiny SQLite fixtures are written.
"""
from pathlib import Path
import argparse,os,sys,subprocess,json,datetime,copy,socket,hashlib,platform
p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--out',required=True,type=Path);p.add_argument('--inside',action='store_true');a=p.parse_args()
repo=a.repo.resolve();out=a.out.resolve();expected='d1bc33e456f7fbfee792e6e7d2d7c681fc8a6755'
if not a.inside:
 if out.exists() and any(out.iterdir()):raise SystemExit('output must be new or empty')
 os.umask(0o077);out.mkdir(parents=True,exist_ok=True)
 for n in ['home','tmp']:(out/n).mkdir()
 env={'PATH':'/usr/bin:/bin','HOME':str(out/'home'),'TMPDIR':str(out/'tmp'),'DO_NOT_TRACK':'1','PYTHONDONTWRITEBYTECODE':'1'}
 raise SystemExit(subprocess.run([sys.executable,'-I',str(Path(__file__).resolve()),'--repo',str(repo),'--out',str(out),'--inside'],env=env).returncode)
sha=subprocess.check_output(['/usr/bin/git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()
if sha!=expected:raise SystemExit('wrong source SHA: '+sha)
network=[]
def deny(*args,**kwargs):network.append(str(args[1:]));raise RuntimeError('network blocked in local replay')
socket.create_connection=deny;socket.socket.connect=deny
sys.path.insert(0,str(repo))
import pandas as pd,yaml,sqlite3,importlib.metadata as metadata
from pydantic import ValidationError
from auto_ontology.server.model_interchange.schemas import AutoOntologyModelDocument
from auto_ontology.catalog.model import Schema,CatalogNode,Query
from auto_ontology.catalog.constants import Labels
from auto_ontology.catalog.parsers.sqlglot_extractor import extract_tables_and_columns
from auto_ontology.catalog.sql_parse import parse_query_slim

rows={'customers':[[1,'North'],[2,'South']], 'orders':[[10,1,'paid',12000],[11,1,'cancelled',5000],[12,2,'paid',8000]],'refunds':[[1,10,2000],[2,10,1000],[3,12,1000]]}
cols={'customers':[['id','INTEGER'],['region','TEXT']],'orders':[['id','INTEGER'],['customer_id','INTEGER'],['status','TEXT'],['amount_cents','INTEGER']],'refunds':[['id','INTEGER'],['order_id','INTEGER'],['amount_cents','INTEGER']]}
queries={
'correct':'''WITH r AS (SELECT order_id, SUM(amount_cents) AS refund_cents FROM refunds GROUP BY order_id)
SELECT c.region, SUM(o.amount_cents - COALESCE(r.refund_cents,0)) AS net_cents
FROM orders o JOIN customers c ON o.customer_id=c.id
LEFT JOIN r ON r.order_id=o.id WHERE o.status='paid'
GROUP BY c.region ORDER BY c.region''',
'naive_all':'SELECT SUM(amount_cents) AS gross_cents FROM orders',
'paid_only':"SELECT SUM(amount_cents) AS gross_cents FROM orders WHERE status='paid'",
'fanout':'''SELECT c.region, SUM(o.amount_cents-COALESCE(r.amount_cents,0)) AS net_cents
FROM orders o JOIN customers c ON o.customer_id=c.id
LEFT JOIN refunds r ON r.order_id=o.id WHERE o.status='paid'
GROUP BY c.region ORDER BY c.region''',
'unknown_column':'SELECT SUM(o.gross_minor) FROM orders o',
'unknown_table':'SELECT SUM(amount_cents) FROM ad_spend',
'syntax_error':'SELECT ( FROM orders'
}
rename={'orders':'transactions','customer_id':'buyer_id','status':'state','amount_cents':'gross_minor'}
# Refund amounts have a different v2 name; replacements are explicit, not inferred.
cols2={'customers':cols['customers'],'transactions':[['id','INTEGER'],['buyer_id','INTEGER'],['state','TEXT'],['gross_minor','INTEGER']],'refunds':[['id','INTEGER'],['order_id','INTEGER'],['refunded_minor','INTEGER']]}
queries['mapped_v2']=queries['correct'].replace('FROM refunds','FROM refunds').replace('SUM(amount_cents) AS refund_cents','SUM(refunded_minor) AS refund_cents').replace('FROM orders o','FROM transactions o').replace('o.customer_id','o.buyer_id').replace('o.amount_cents','o.gross_minor').replace('o.status','o.state')
def document(columns,sql):
 tables=[{'id':'t-'+t,'name':t,'pk':['id'],'columns':[{'id':'c-'+t+'-'+n,'name':n,'type':typ,'sample_values':[]} for n,typ in cs]} for t,cs in columns.items()]
 order='orders' if 'orders' in columns else 'transactions';buyer='customer_id' if order=='orders' else 'buyer_id'
 return {'data_layer':{'databases':[{'id':'synthetic-sales','dialect':'sqlite','schemas':[{'id':'schema-main','name':'main','tables':tables}]}],
 'foreign_keys':[{'source_column_id':'c-'+order+'-'+buyer,'target_column_id':'c-customers-id'},{'source_column_id':'c-refunds-order_id','target_column_id':'c-'+order+'-id'}],
 'joins':[{'source_table_id':'t-'+order,'target_table_id':'t-customers','join_columns':[{'source':buyer,'target':'id'}]},{'source_table_id':'t-refunds','target_table_id':'t-'+order,'join_columns':[{'source':'order_id','target':'id'}]}]},
 'semantic_layer':{'terms':[{'id':'term-order','name':'Paid Order','description':'Order status must be paid; cancelled orders excluded.','represents':['t-'+order]},{'id':'term-net','name':'Net Sales','description':'Paid order gross minus refunds aggregated per order; integer minor units.','represents':['t-'+order,'t-refunds']}],
 'sql_attributes':{'manual':[{'id':'metric-net','term_id':'term-net','name':'Net Sales by Region','description':'Synthetic rule v1, authored and manually checked. Not product certification.','sql':sql,'sql_column_is':['c-'+order+'-'+('amount_cents' if order=='orders' else 'gross_minor')]}]}}}
docs=[document(cols,queries['correct']),document(cols2,queries['mapped_v2'])]
for i,d in enumerate(docs,1):
 model=AutoOntologyModelDocument.model_validate(d)
 (out/f'ontology-v{i}.yaml').write_text(yaml.safe_dump(model.model_dump(mode='json'),sort_keys=False,allow_unicode=True))
(out/'fixture.json').write_text(json.dumps({'rows':rows,'columns_v1':cols,'columns_v2':cols2},indent=2)+'\n')
for name,sql in queries.items():(out/(name+'.sql')).write_text(sql+';\n')

def database(name,columns):
 db=sqlite3.connect(out/name)
 for t,cs in columns.items():
  db.execute('CREATE TABLE '+t+' ('+', '.join(n+' '+typ for n,typ in cs)+')')
  values=rows['orders' if t=='transactions' else t]
  db.executemany('INSERT INTO '+t+' VALUES ('+','.join('?' for _ in cs)+')',values)
 db.commit();return db
db1=database('fixture-v1.sqlite',cols);db2=database('fixture-v2.sqlite',cols2)
def catalog(columns):
 tables=pd.DataFrame([{'id':'t-'+t,'table_schema':'main','table_name':t} for t in columns])
 columns=pd.DataFrame([{'id':'c-'+t+'-'+n,'table_schema':'main','table_name':t,'column_name':n,'data_type':typ,'ordinal_position':i+1} for t,cs in columns.items() for i,(n,typ) in enumerate(cs)])
 schema=Schema(CatalogNode('synthetic-sales',Labels.DB,{},existing_id='db-fixture'),tables,columns,'main',is_creation_mode=False)
 return {'main':schema}
schemas1=catalog(cols);schemas2=catalog(cols2)
def extract(name,sql,schemas,db):
 row={'case':name,'sql':sql}
 try:
  ex=extract_tables_and_columns(sql,['sqlite'],schemas)
  row['extraction']={'tables':{k:{'schema':v.schema_name,'columns':sorted(v.columns)} for k,v in sorted(ex.tables.items())},'joins':[vars(j) for j in ex.joins]}
  q=Query(schemas,'query-'+name,sql,datetime.datetime(2000,1,1),1)
  row['recognized_table']=parse_query_slim(sql,q,schemas,['sqlite'])
  row['edges']=[{'source':x.id,'target':y.id,'props':props} for x,y,props in q.get_edges()]
 except Exception as e:row['parse_error']={'type':type(e).__name__,'message':str(e)}
 try:
  cursor=db.execute(sql);row['sqlite']={'columns':[c[0] for c in cursor.description],'rows':[list(x) for x in cursor.fetchall()]}
 except Exception as e:row['sqlite_error']={'type':type(e).__name__,'message':str(e)}
 return row
results=[extract(n,q,schemas1,db1) for n,q in queries.items() if n!='mapped_v2']
results += [extract('stale_on_v2',queries['correct'],schemas2,db2),extract('mapped_v2',queries['mapped_v2'],schemas2,db2)]

shape=[]
for case,d in [('valid',docs[0]),('missing_term_id',copy.deepcopy(docs[0])),('dangling_reference',copy.deepcopy(docs[0])),('misspelled_root',{'semanticLayer':docs[0]['semantic_layer']})]:
 if case=='missing_term_id':del d['semantic_layer']['terms'][0]['id']
 if case=='dangling_reference':d['semantic_layer']['terms'][0]['represents']=['t-not-present']
 try:
  model=AutoOntologyModelDocument.model_validate(d);shape.append({'case':case,'accepted':True,'terms':len(model.semantic_layer.terms),'first_represents':model.semantic_layer.terms[0].represents if model.semantic_layer.terms else []})
 except ValidationError as e:shape.append({'case':case,'accepted':False,'errors':e.errors(include_url=False)})

# Ordinary keyword baseline over our authored definitions, outside product retrieval.
db1.execute('CREATE TABLE authored_terms (id TEXT,name TEXT,definition TEXT)')
db1.executemany('INSERT INTO authored_terms VALUES (?,?,?)',[(t['id'],t['name'],t['description']) for t in docs[0]['semantic_layer']['terms']])
search={q:[list(x) for x in db1.execute('SELECT id,name FROM authored_terms WHERE lower(name||\' \'||definition) LIKE ? ORDER BY id',('%'+q.lower()+'%',))] for q in ['net sales','ad spend']}
db1.close();db2.close()
filehash={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in out.iterdir() if f.suffix in ['.yaml','.sql','.json']}
data={'source_sha':sha,'project_version':'1.4.0','python':platform.python_version(),'sqlite':sqlite3.sqlite_version,'platform':platform.system()+' '+platform.machine(),
 'versions':{n:metadata.version(n) for n in ['pandas','numpy','pydantic','PyYAML','SQLAlchemy','sqlglot','tqdm']},'model_calls':0,'python_socket_attempts':network,
 'scope':'Real upstream typed document + Schema + extractor + parse_query_slim in memory. Our SQLite baselines execute authored SQL; not Auto Ontology server, LLM generation, DAL import, retrieval or certification.',
 'queries':results,'document_shape':shape,'our_keyword_baseline':search,'input_sha256':filehash}
(out/'result.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
for row in results:print(row['case'],json.dumps({k:row[k] for k in ['recognized_table','sqlite','parse_error','sqlite_error'] if k in row},ensure_ascii=False))
print('document_shape',json.dumps(shape,ensure_ascii=False));print('keyword',json.dumps(search));print('network_attempts',network)
