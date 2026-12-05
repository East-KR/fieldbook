import fs from 'node:fs';
export const name='fixture-consumer';
export const inject=['fixtureFormatter'];
export function apply(ctx){
 const result=ctx.fixtureFormatter.run();
 fs.writeFileSync('formatter-result.json',JSON.stringify(result,null,2)+'\n');
 console.log(JSON.stringify({event:'fixture-complete',...result}));
}
