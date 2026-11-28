import {createClient} from 'genlayer-js';
import {studionet} from 'genlayer-js/chains';
import fs from 'node:fs';
const c=createClient({chain:studionet});
for(const hash of process.argv.slice(2)){const tx=await c.getTransaction({hash});fs.writeFileSync('docs/tx-'+hash+'.json',JSON.stringify(tx,(_,v)=>typeof v==='bigint'?v.toString():v,2)+'\n');console.log(hash,tx.statusName,tx.txExecutionResultName);}
