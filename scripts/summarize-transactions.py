"""Compact RPC evidence; full raw transactions remain reproducible by hash."""
import json,pathlib
root=pathlib.Path(__file__).resolve().parents[1]
fields=['hash','from_address','to_address','statusName','txExecutionResultName','execution_mode','leader_only','created_at','result_name','num_of_initial_validators','last_round','lifecycle']
rows=[]
for p in sorted((root/'docs').glob('tx-*.json')):
 x=json.loads(p.read_text());rows.append({k:x.get(k) for k in fields})
(root/'docs/live-transactions.json').write_text(json.dumps(rows,indent=2)+'\n')
print('Saved',len(rows),'compact transaction records')
