import { Service } from '@deepseek-ai/cordis';
import Schema from '@deepseek-ai/schemastery';
import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
export const name='fixture-formatter';
export const Config=Schema.object({write:Schema.boolean().default(false),indent:Schema.number().min(1).max(4).default(2)});
const sort=x=>Array.isArray(x)?x.map(sort):x&&typeof x==='object'?Object.fromEntries(Object.keys(x).sort().map(k=>[k,sort(x[k])])):x;
const hash=x=>createHash('sha256').update(x).digest('hex');
class Formatter extends Service {
 constructor(ctx,config){super(ctx,'fixtureFormatter');this.config=config;}
 run(){
  // Exactly two authored files. Build both plans before any write.
  const files=['records.json','NOTES.md'];
  const plans=files.map(name=>{
   const filename=path.join(process.cwd(),name);
   const before=fs.readFileSync(filename,'utf8');
   const after=name.endsWith('.json')?JSON.stringify(sort(JSON.parse(before)),null,this.config.indent)+'\n':before.replace(/\r\n/g,'\n').split('\n').map(s=>s.replace(/[ \t]+$/g,'')).join('\n').trimEnd()+'\n';
   return {name,filename,before,after};
  });
  if(this.config.write)for(const x of plans)fs.writeFileSync(x.filename,x.after);
  return {write:this.config.write,indent:this.config.indent,files:plans.map(x=>({file:x.name,would_change:x.before!==x.after,before_sha256:hash(x.before),after_sha256:hash(fs.readFileSync(x.filename)),normalized:x.after}))};
 }
}
export function apply(ctx,config){ctx.plugin(Formatter,config);}
