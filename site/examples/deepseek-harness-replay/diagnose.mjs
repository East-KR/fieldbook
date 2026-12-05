export const name='fixture-diagnose';
export function apply(ctx){
 setTimeout(async()=>{const states=[];for(const runtime of ctx.registry.values())for(const f of runtime.fibers){let error=null;try{await f.await();}catch(e){error=String(e.message||e);}states.push({name:f.name,state:f.state,state_name:['PENDING','LOADING','ACTIVE','FAILED','DISPOSED','UNLOADING'][f.state],error});}console.log(JSON.stringify({event:'fixture-states',states}));},50);
}
