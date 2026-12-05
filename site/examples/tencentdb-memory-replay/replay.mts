import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { createHash } from 'node:crypto';
const [sourceArg,outArg]=process.argv.slice(2);
if(!sourceArg||!outArg)throw Error('usage: replay.mts <MemoryCore> <new-output>');
const source=path.resolve(sourceArg),out=path.resolve(outArg);
if(fs.existsSync(out)&&fs.readdirSync(out).length)throw Error('output must be new or empty');
process.umask(0o077);fs.mkdirSync(out,{recursive:true});
process.env.HOME=path.join(out,'home');fs.mkdirSync(process.env.HOME,{recursive:true});
// Caller launches this process with a clean environment; block fetch if accidentally used.
const netCalls:string[]=[];
globalThis.fetch=(async(input:any)=>{netCalls.push(String(input));throw Error('Network disabled for local fixture');}) as any;
const {VectorStore,buildFtsQuery}=await import(pathToFileURL(path.join(source,'src/core/store/sqlite/memory-store.ts')).href);
const {assertIsolation}=await import(pathToFileURL(path.join(source,'src/core/store/isolation.ts')).href);
const logs:any[]=[];
const logger=Object.fromEntries(['info','warn','error','debug'].map(level=>[level,(s:any)=>logs.push({level,text:String(s).replaceAll(out,'$RUN').replaceAll(source,'$SOURCE')})]));
const open=(name:string)=>{const s=new VectorStore(path.join(out,name),0,logger);return {s,init:s.init({provider:'none',model:'none',dimensions:0})}};
const {s:store,init}=open('memory.db');
const now='2026-12-06T00:00:00.000Z';
const A={teamId:'project-a',userId:'fixture-user',agentId:'writer',sessionId:'a-session',taskId:'library'};
const B={...A,teamId:'project-b',sessionId:'b-session',taskId:'garden'};
const reader={...A,agentId:'reader'};
fs.writeFileSync(path.join(out,'library.md'),'# Synthetic library\nThe library opens at nine. Run checks without network using --offline.\n');
fs.writeFileSync(path.join(out,'format_id.py'),'def format_id(number):\n    return "BOOK_" + str(number).zfill(3)\n');
const l0=(id:string,message:string,scope:any,role='user')=>({id,sessionKey:scope.sessionId,...scope,role,messageText:message,recordedAt:now,timestamp:Date.parse(now)});
const l1=(id:string,content:string,scope:any)=>({id,content,type:'instruction',priority:60,scene_name:scope.taskId,source_message_ids:[],metadata:{},timestamps:[now],createdAt:now,updatedAt:now,version:1,sessionKey:scope.sessionId,...scope});
const saved={
 l0:[store.upsertL0(l0('a-user','librarygreen: Please keep the snapshot check offline.',A),undefined),store.upsertL0(l0('a-assistant','Use npm run check -- --offline for this synthetic fixture.',A,'assistant'),undefined),store.upsertL0(l0('b-user','gardengreen: Water the fern at noon.',B),undefined)],
 l1:[store.upsertL1(l1('a-doc','librarygreen: The synthetic library opens at nine; use --offline checks.',A),undefined),store.upsertL1(l1('a-code','codebook: format_id pads the BOOK_ number to three digits.',A),undefined),store.upsertL1(l1('a-reader','readeronly: Keep the reading desk quiet.',reader),undefined),store.upsertL1(l1('b-doc','gardengreen: Water the synthetic fern at noon.',B),undefined)]};
const ids=(xs:any[])=>xs.map(x=>x.record_id);
const q=(text:string,n=20,scope:any=undefined)=>ids(store.searchL1Fts(buildFtsQuery(text),n,scope));
const before={l0:store.countL0(),l1:store.countL1(),fts:q('librarygreen'),l0fts:ids(store.searchL0Fts(buildFtsQuery('librarygreen'),20,A)),recordIds_probe:ids(store.queryL1Records({recordIds:['a-doc']})),
 projectA:ids(store.queryL1Records({teamId:A.teamId})),projectB:ids(store.queryL1Records({teamId:B.teamId})),
 writer:ids(store.queryL1Records(A)),reader:ids(store.queryL1Records(reader)),unfiltered:ids(store.queryL1Records()),
 b_query_a:q('librarygreen',20,B),a_code:q('codebook',20,A),vector_in_none_mode:store.searchL1Vector(new Float32Array([1,0,0]),5)};
const invalidBefore=logs.length;
const invalidFts=store.searchL1Fts('"',10,A);
const failures:any={invalidFts:{returned:invalidFts,error_logs:logs.slice(invalidBefore)},missingTerm:q('missingfixtureword',10,A)};
for(const [name,fn] of [['missing_isolation',()=>assertIsolation({teamId:'project-a'})],['clear_without_agent',()=>store.clearMemoryContent({teamId:'project-a'})]] as any){try{failures[name]={returned:fn()}}catch(e:any){failures[name]={type:e.name,message:e.message}}}
const deleteWrong=store.deleteL1('a-doc',B);
const stillAfterWrong=ids(store.queryL1Records({recordIds:['a-doc']}));
const deleteRight=store.deleteL1('a-doc',A);
const afterSingle={wrong_filter_deleted:deleteWrong,recordIds_query_after_wrong:stillAfterWrong,right_filter_deleted:deleteRight,fts:q('librarygreen'),l0:store.countL0(),l1:store.countL1(),raw_l1_rows:store.getRawDb().prepare('SELECT COUNT(*) AS n FROM l1_records').get(),deleted_id_rows:store.getRawDb().prepare('SELECT COUNT(*) AS n FROM l1_records WHERE record_id = ?').get('a-doc')};
store.close();
const reopened=open('memory.db');
const persisted={l0:reopened.s.countL0(),l1:reopened.s.countL1(),code:qSafe(reopened.s,'codebook',A)};
function qSafe(s:any,text:string,scope:any){return ids(s.searchL1Fts(buildFtsQuery(text),20,scope))}
const cleared=reopened.s.clearMemoryContent({teamId:A.teamId,agentId:A.agentId,userId:A.userId});
const afterClear={result:cleared,l0:reopened.s.countL0(),l1:reopened.s.countL1(),remaining:ids(reopened.s.queryL1Records()),reader:qSafe(reopened.s,'readeronly',reader),b:qSafe(reopened.s,'gardengreen',B)};
reopened.s.close();
const {s:stress}=open('scope-stress.db');
stress.upsertL1(l1('a-weak','scopeprobe '+Array(80).fill('contextword').join(' '),A),undefined);
for(let i=0;i<8;i++)stress.upsertL1(l1('b-strong-'+i,Array(6).fill('scopeprobe').join(' '),B),undefined);
const stressResult={all_ranked:ids(stress.searchL1Fts(buildFtsQuery('scopeprobe'),20)),a_limit1:ids(stress.searchL1Fts(buildFtsQuery('scopeprobe'),1,A)),a_limit2:ids(stress.searchL1Fts(buildFtsQuery('scopeprobe'),2,A)),a_rows:ids(stress.queryL1Records(A))};
stress.close();
const pkg=JSON.parse(fs.readFileSync(path.join(source,'package.json'),'utf8'));
const result={source_sha:'b388ad7da4080b0edf1ea26276b0b3727b0ead49',core_version:pkg.version,node:process.version,mode:'real SQLite+FTS, dimensions0/provider none',init,degraded:reopened.s.isDegraded(),saved,before,failures,afterSingle,persisted,afterClear,stress:stressResult,
 model_calls:0,embedding_calls:0,fetch_calls:netCalls,documents:'Authored fixture facts entered as L1 manually; no Wiki/CodeGraph generation',
 file_mode:(fs.statSync(path.join(out,'memory.db')).mode&0o777).toString(8),file_mode_note:'driver umask077, not an asserted product default',logs};
fs.writeFileSync(path.join(out,'result.json'),JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify(result,null,2));
