import json, pathlib, sys, urllib.request, concurrent.futures
root=pathlib.Path(__file__).resolve().parents[1]/'evidence'
d=json.loads((root/'local.json').read_text())
assert d['scope']=='LOCAL_GANACHE_NATIVE_TOKEN_AND_ACCESS_MANAGER_WITH_UPSTREAM_MOCK_ENDPOINT_AND_REGISTRY_NOT_FULL_SOVEREIGN'
U=10**18
expected=[(1,1000,1000,0),(1,1000,750,250),(0,1000,750,250),(0,1000,750,250),(0,1000,750,250),(0,1000,750,250),(1,900,750,150)]
transfer='0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef'
assert len(d['steps'])==len(expected)
hashes=set()
for s,(status,supply,a,b) in zip(d['steps'],expected):
 r,t=s['receipt'],s['rawTx']; before,after=s['before'],s['after']
 assert int(r['status'],16)==status and r['transactionHash']==t['hash'] and r['blockHash']==t['blockHash']==after['blockHash']
 assert r['to'].lower()==d['token'].lower()==t['to'].lower()
 assert t['hash'] not in hashes; hashes.add(t['hash'])
 assert tuple(int(after[k]) for k in ['supply','a','b'])==(supply*U,a*U,b*U)
 assert sum(int(after[k]) for k in ['a','b','owner','outsider'])==int(after['supply'])
 if status==0:
  assert s['callError'] and not r['logs'] and all(before[k]==after[k] for k in ['supply','a','b','owner','outsider'])
 else:
  assert s['callError'] is None
  logs=[l for l in r['logs'] if l['topics'][0]==transfer and l['address'].lower()==d['token'].lower()]
  assert len(logs)==1
  l=logs[0]; amount=int(l['data'],16)
  assert amount==abs(int(after['a'])-int(before['a'])) or amount==abs(int(after['b'])-int(before['b']))
  addresses=[('0x'+i[-40:]).lower() for i in l['topics'][1:]]
  expected_addr={'issuer mint':('0x'+'0'*40,d['addresses'][1]),'customer transfer':(d['addresses'][1],d['addresses'][2]),'issuer burn':(d['addresses'][2],'0x'+'0'*40)}[s['label']]
  assert addresses==[i.lower() for i in expected_addr]
 print(f"{s['label']:25} receipt={status} supply={supply:4} A={a:4} B={b:4} PASS")
print('LOCAL_SAVED_RECEIPT_STATE_CONSISTENCY_PASS (not live chain authentication)')
def rpc(url,method,params):
 req=urllib.request.Request(url,data=json.dumps({'jsonrpc':'2.0','id':1,'method':method,'params':params}).encode(),headers={'Content-Type':'application/json','User-Agent':'RaylsResearch/1.0'})
 with urllib.request.urlopen(req,timeout=20) as f:r=json.load(f)
 if 'error' in r:raise ValueError(r['error'])
 return r['result']
def verify(name):
 d=json.loads((root/(name+'.json')).read_text()); x,y=d['responses']
 for k in d['calls']:
  assert (x[k]['hash']==y[k]['hash']) if k=='block' else (x[k]==y[k]),k
 assert x['code']!='0x'
 assert d['metadata']['name']==d['metadata']['symbol']=='JPMD' and d['metadata']['decimals']==2
 if '--live' in sys.argv:
  for u in d['urls']:
   for k,(m,p) in d['calls'].items():
    actual=rpc(u,m,p)
    assert (actual['hash']==x[k]['hash']) if k=='block' else (actual==x[k]),(name,k)
 print(f"{d['chain']:10} block={int(d['block'],16)} JPMD decimals=2 two providers {'LIVE_PINNED_BLOCK_PASS' if '--live' in sys.argv else 'SAVED_RESPONSES_MATCH'}")
with concurrent.futures.ThreadPoolExecutor() as ex:list(ex.map(verify,['base','ethereum']))

