#!/usr/bin/env python3
"""Final read-only audit; never submits a transaction or changes evidence."""
import argparse,copy,json,pathlib,urllib.request,concurrent.futures,sys
ROOT=pathlib.Path(__file__).resolve().parents[1]/'evidence'
U=10**18
FIELDS=('supply','a','b','owner','outsider')
CASES=[
 ('issuer mint','40c10f19',0,1,1000,1,1000,1000,0,None),
 ('customer transfer','a9059cbb',1,2,250,1,1000,750,250,None),
 ('unauthorized mint','40c10f19',3,3,1,0,1000,750,250,'bb34f40c'),
 ('unauthorized burn','9dc29fac',3,2,1,0,1000,750,250,'bb34f40c'),
 ('insufficient balance','a9059cbb',2,1,251,0,1000,750,250,'e450d38c'),
 ('frozen node transfer','a9059cbb',1,2,1,0,1000,750,250,'44c58c43'),
 ('issuer burn','9dc29fac',0,2,100,1,900,750,150,None)]
def req(x,msg):
 if not x:raise AssertionError(msg)
def local(d,verbose=False):
 req(d['scope']=='LOCAL_GANACHE_NATIVE_TOKEN_AND_ACCESS_MANAGER_WITH_UPSTREAM_MOCK_ENDPOINT_AND_REGISTRY_NOT_FULL_SOVEREIGN','scope')
 req(d['commit']=='ed8863885c8ed5d5d317d47a34c063907192687a','commit')
 req(len(d['steps'])==7,'case count')
 addr=[a.lower() for a in d['addresses']];prev=(0,0,0,0,0);hashes=set()
 for s,(label,sel,fr,to,amount,status,supply,a,b,error) in zip(d['steps'],CASES):
  r,t=s['receipt'],s['rawTx'];before,after=s['before'],s['after']
  inp='0x'+sel+addr[to][2:].rjust(64,'0')+format(amount*U,'064x')
  req(s['label']==label and t['input'].lower()==inp and t['from'].lower()==addr[fr],label+' calldata/sender')
  req(r['from'].lower()==addr[fr] and r['to'].lower()==t['to'].lower()==d['token'].lower(),label+' recipient')
  req(r['transactionHash']==t['hash'] and t['hash'] not in hashes and r['blockHash']==t['blockHash']==after['blockHash'] and r['blockNumber']==after['block'],label+' receipt')
  hashes.add(t['hash'])
  req(int(r['status'],16)==status and s['expected']==status,label+' status')
  req(tuple(int(before[k]) for k in FIELDS)==prev,label+' prior state')
  prev=tuple(int(after[k]) for k in FIELDS)
  req(prev==(supply*U,a*U,b*U,0,0) and prev[0]==sum(prev[1:]),label+' state')
  if error:
   req(s['callError']['data'][2:10]==error and not r['logs'] and all(before[k]==after[k] for k in FIELDS),label+' revert')
  else:
   req(s['callError'] is None,label+' unexpected revert')
   logs=[l for l in r['logs'] if l['topics'][0]=='0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef' and l['address'].lower()==d['token'].lower()]
   req(len(logs)==1 and int(logs[0]['data'],16)==amount*U,label+' event amount')
   zero='0x'+'0'*40;want=(zero,addr[1]) if label=='issuer mint' else (addr[1],addr[2]) if label=='customer transfer' else (addr[2],zero)
   req(tuple('0x'+v[-40:].lower() for v in logs[0]['topics'][1:])==want,label+' event addresses')
  if verbose:print(f'{label:25} status={status} supply={supply:4} A={a:4} B={b:3} PASS')
 req(tuple(int(d['final'][k]) for k in FIELDS)==prev,'final state')
def local_audit():
 d=json.loads((ROOT/'local.json').read_text())
 print('ARCHIVED LOCAL CONTRACT TEST | NOT LIVE CHAIN AUTHENTICATION')
 local(d,True)
 print('7/7 receipt, calldata, sender, revert and state checks passed')
 mutations=[('status',lambda x:x['steps'][2]['receipt'].__setitem__('status','0x1')),('revert',lambda x:x['steps'][2]['callError'].__setitem__('data','0x00000000')),('calldata',lambda x:x['steps'][1]['rawTx'].__setitem__('input','0x')),('balance',lambda x:x['steps'][6]['after'].__setitem__('b','0')),('event',lambda x:next(l for l in x['steps'][0]['receipt']['logs'] if l['topics'][0].startswith('0xddf252ad')).__setitem__('data','0x01')),('prior state',lambda x:x['steps'][5]['before'].__setitem__('supply','0'))]
 for n,change in mutations:
  m=copy.deepcopy(d);change(m)
  try:local(m)
  except (AssertionError,KeyError,ValueError):pass
  else:raise AssertionError('mutation not detected: '+n)
 print('6/6 synthetic evidence mutations detected (in memory only)')
 print('FINAL: 750 + 150 = 900 simulated units')
def rpc(url,m,p):
 q=urllib.request.Request(url,data=json.dumps({'jsonrpc':'2.0','id':1,'method':m,'params':p}).encode(),headers={'Content-Type':'application/json','User-Agent':'Mozilla/5.0'})
 with urllib.request.urlopen(q,timeout=12) as f:r=json.load(f)
 if 'result' not in r:raise ValueError(str(r.get('error','no result'))[:180])
 return r['result']
def abi_string(v):
 b=bytes.fromhex(v[2:]);o=int.from_bytes(b[:32],'big');n=int.from_bytes(b[o:o+32],'big');return b[o+32:o+32+n].decode()
def check_public(n,live):
 d=json.loads((ROOT/(n+'.json')).read_text());x,y=d['responses']
 eq=lambda k,v: v['hash']==x[k]['hash'] if k=='block' else v==x[k]
 for k in d['calls']:req(eq(k,y[k]),n+' saved '+k)
 req(x['code']!='0x' and abi_string(x['name'])==abi_string(x['symbol'])=='JPMD' and int(x['decimals'],16)==2,n+' metadata')
 req(int(x['chainId'],16)==(8453 if n=='base' else 1) and x['block']['number']==d['block'],n+' chain/block')
 print(f"{d['chain']} | block {int(d['block'],16):,} | JPMD | decimals 2")
 print('  SAVED_RESPONSES_MATCH (two original endpoints)')
 if not live:return True
 urls=d['urls']+({'ethereum':['https://eth-mainnet.public.blastapi.io'],'base':[]}[n])
 def run(url):
  try:
   actual={k:rpc(url,m,p) for k,(m,p) in d['calls'].items()}
  except Exception as e:return url,'UNAVAILABLE',str(e)[:100]
  bad=[k for k,v in actual.items() if not eq(k,v)]
  return url,'MISMATCH' if bad else 'MATCH',','.join(bad)
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:results=list(ex.map(run,urls))
 for url,state,detail in results:print(f'  {state} {url.removeprefix("https://")} {detail}')
 matches=sum(s=='MATCH' for _,s,_ in results)
 good=matches>=2 and not any(s=='MISMATCH' for _,s,_ in results)
 print('  '+('LIVE_PINNED_BLOCK_PASS' if good else 'LIVE_RECHECK_INCOMPLETE_OR_MISMATCH')+f' ({matches} endpoints matched)')
 return good
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('mode',choices=['local','public']);p.add_argument('--live',action='store_true');a=p.parse_args()
 if a.mode=='local':local_audit()
 else:
  outcomes=[check_public(n,a.live) for n in ('base','ethereum')]
  sys.exit(0 if all(outcomes) else 1)

