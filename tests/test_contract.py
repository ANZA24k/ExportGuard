"""Real contract logic with explicitly mocked web/consensus boundaries."""
import copy,hashlib,importlib.util,json,pathlib,sys,types,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
class Return:
 def __init__(self,v): self.calldata=v
class Map:
 def __class_getitem__(cls,k): return dict
identity=lambda f:f
gl=types.SimpleNamespace(Contract=object,public=types.SimpleNamespace(write=identity,view=identity),message=types.SimpleNamespace(sender_address='owner'),vm=types.SimpleNamespace(Return=Return))
sys.modules['genlayer']=types.SimpleNamespace(gl=gl,TreeMap=Map,u256=int)
spec=importlib.util.spec_from_file_location('contract',ROOT/'contracts/export_guard.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Tests(unittest.TestCase):
 def setUp(self):
  gl.message.sender_address='owner';self.c=m.ExportGuard();self.c.records={};self.c.receipts={};self.load('complete');self.decisions=['EQUIVALENT']*3;self.prompts=0
  gl.nondet=types.SimpleNamespace(web=types.SimpleNamespace(get=self.get),exec_prompt=self.prompt)
  gl.eq_principle=types.SimpleNamespace(strict_eq=lambda f:f())
  def run(f,v):
   a=f()
   if not v(Return(a)): raise ValueError('Disagreement')
   return a
  gl.vm.run_nondet_unsafe=run
 def load(self,k):
  self.p=json.loads((ROOT/'public'/f'{k}-policy.json').read_text());self.b=json.loads((ROOT/'public'/f'{k}-bundle.json').read_text())
 def get(self,url):return types.SimpleNamespace(status=200,body=next(v['body'].encode() for v in self.b.values() if v['url']==url))
 def prompt(self,_):
  self.prompts+=1;maps=json.loads(self.b['export']['body'])['mappings']
  return m.canonical({'cases':[{'field':f['name'],'decision':d,'reason':'Meaning assessed against locked requirement.','quote':maps[f['name']]['meaning'][:200]} for f,d in zip(self.p['fields'],self.decisions)]})
 def refresh(self,role,obj):
  e=self.b[role];e['body']=m.canonical(obj);e['bytes']=len(e['body'].encode());e['sha256']=hashlib.sha256(e['body'].encode()).hexdigest();self.p[role+'_sha256']=e['sha256']
 def submit(self):self.c.register_policy('audit',m.canonical(self.p));self.c.submit_evidence('audit',m.canonical(self.b))
 def record(self):return json.loads(self.c.get_audit('audit'))
 def review(self):self.submit();self.c.review('audit');return self.record()['result']
 def test_complete_independent_consensus(self):self.assertEqual(self.review()['status'],'COMPLETE');self.assertEqual(self.prompts,2)
 def test_missing_record(self):self.load('missing');self.assertEqual(self.review()['status'],'INCOMPLETE');self.assertEqual(self.prompts,0)
 def test_semantic_loss_same_values(self):self.load('semantic');self.decisions[1]='LOSSY';self.assertEqual(self.review()['status'],'INCOMPLETE')
 def test_optional_missing(self):self.load('conditional');self.assertEqual(self.review()['status'],'CONDITIONAL')
 def test_optional_semantic_loss(self):self.decisions[2]='LOSSY';self.assertEqual(self.review()['status'],'CONDITIONAL')
 def test_unknown(self):self.decisions[0]='UNKNOWN';self.assertEqual(self.review()['status'],'INCONCLUSIVE')
 def test_value_change(self):
  o=json.loads(self.b['export']['body']);o['records'][0]['values']['total_cents']='0';self.refresh('export',o);self.assertEqual(self.review()['status'],'INCOMPLETE')
 def test_duplicate_ids(self):
  o=json.loads(self.b['export']['body']);o['records'][1]['id']=o['records'][0]['id'];self.refresh('export',o);self.assertEqual(self.review()['status'],'INCOMPLETE')
 def test_integrity(self):
  o=json.loads(self.b['export']['body']);o['attachments'][0]['body']='tampered';self.refresh('export',o);self.assertEqual(self.review()['status'],'INCOMPLETE')
 def test_manifest_omission(self):
  o=json.loads(self.b['export']['body']);o['attachments']=[];self.refresh('export',o);self.assertEqual(self.review()['status'],'INCOMPLETE')
 def test_remote_mismatch(self):gl.nondet.web.get=lambda _:types.SimpleNamespace(status=200,body=b'bad');self.assertEqual(self.review()['status'],'INCONCLUSIVE')
 def test_remote_failure(self):gl.nondet.web.get=lambda _:types.SimpleNamespace(status=404,body=b'');self.assertEqual(self.review()['status'],'INCONCLUSIVE')
 def test_bad_model(self):gl.nondet.exec_prompt=lambda _:'bad';self.assertEqual(self.review()['status'],'INCONCLUSIVE')
 def test_fabricated_quote(self):
  orig=self.prompt
  def fake(p):
   a=json.loads(orig(p));a['cases'][0]['quote']='invented';return m.canonical(a)
  gl.nondet.exec_prompt=fake;self.assertEqual(self.review()['status'],'INCONCLUSIVE')
 def test_validator_rejects_disagreement(self):
  self.submit()
  def run(f,v):
   a=f();self.decisions[0]='LOSSY';self.assertFalse(v(Return(a)));raise ValueError('Disagreement')
  gl.vm.run_nondet_unsafe=run
  with self.assertRaises(ValueError):self.c.review('audit')
  self.assertEqual(self.record()['attempts'],0)
 def test_owner_submission(self):
  self.c.register_policy('audit',m.canonical(self.p));gl.message.sender_address='stranger'
  with self.assertRaises(AssertionError):self.c.submit_evidence('audit',m.canonical(self.b))
 def test_immutable_policy(self):
  self.submit()
  with self.assertRaises(AssertionError):self.c.register_policy('audit',m.canonical(self.p))
  with self.assertRaises(AssertionError):self.c.submit_evidence('audit',m.canonical(self.b))
 def test_commit_substitution(self):
  self.b['export']['url']=self.b['export']['url'].replace(self.p['evidence_commit'],'a'*40)
  with self.assertRaises(AssertionError):self.submit()
 def test_path_traversal(self):
  self.b['export']['url']+='/../a'
  with self.assertRaises(AssertionError):self.submit()
 def test_hash_substitution(self):
  self.b['export']['body']+=' '
  with self.assertRaises(AssertionError):self.submit()
 def test_duplicate_json_key(self):
  with self.assertRaises(AssertionError):m.parse('{"x":1,"x":2}')
 def test_nonfinite(self):
  with self.assertRaises(ValueError):m.parse('{"x":NaN}')
 def test_mapping_collision(self):
  o=json.loads(self.b['export']['body']);o['mappings']['notes']['target']='name';self.refresh('export',o)
  with self.assertRaises(AssertionError):self.submit()
 def test_challenge_finalize(self):
  self.review();gl.message.sender_address='reviewer';self.c.challenge('audit','Verify lifetime scope.');self.c.review('audit');gl.message.sender_address='owner';self.c.finalize('audit');self.assertEqual(self.record()['phase'],'FINALIZED')
  with self.assertRaises(AssertionError):self.c.review('audit')
 def test_retry_bound(self):
  self.decisions=['UNKNOWN']*3;self.review();self.c.review('audit');self.c.review('audit')
  with self.assertRaises(AssertionError):self.c.review('audit')
 def test_receipt_hashes(self):
  self.review();r=self.record();prev=m.ZERO
  for i in range(1,r['sequence']+1):
   x=json.loads(self.c.get_receipt('audit',i));h=x.pop('hash');self.assertEqual(m.digest(x),h);self.assertEqual(x['previous'],prev);prev=h
  self.assertEqual(r['head'],prev)
 def test_nonowner_finalize(self):
  self.review();gl.message.sender_address='stranger'
  with self.assertRaises(AssertionError):self.c.finalize('audit')
if __name__=='__main__':unittest.main()
