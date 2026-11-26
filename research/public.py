import json, urllib.request, datetime, pathlib, re, concurrent.futures
ROOT=pathlib.Path('../evidence')
PAGE=pathlib.Path('jpm-product.html').read_text()
chains=[('Base',8453,'0x7e0aedc93d9f898be835a44bfca3842e52416b82',['https://mainnet.base.org','https://base-rpc.publicnode.com']),('Ethereum',1,'0xb2906cCED1b2c8330480414CeFA1eb52bDBd73A3',['https://ethereum-rpc.publicnode.com','https://eth.drpc.org'])]
def rpc(url,method,params):
 req=urllib.request.Request(url,data=json.dumps({'jsonrpc':'2.0','id':1,'method':method,'params':params}).encode(),headers={'Content-Type':'application/json','User-Agent':'RaylsResearch/1.0'})
 with urllib.request.urlopen(req,timeout=18) as f: r=json.load(f)
 if 'error' in r: raise ValueError(r['error'])
 return r['result']
def run(item):
 name,cid,addr,urls=item; assert addr.lower() in PAGE.lower()
 calls={'chainId':('eth_chainId',[])}
 for u in urls: assert int(rpc(u,'eth_chainId',[]),16)==cid
 block=rpc(urls[0],'eth_getBlockByNumber',['finalized',False]); tag=block['number']; calls.update({'block':('eth_getBlockByNumber',[tag,False]),'code':('eth_getCode',[addr,tag]),'name':('eth_call',[{'to':addr,'data':'0x06fdde03'},tag]),'symbol':('eth_call',[{'to':addr,'data':'0x95d89b41'},tag]),'decimals':('eth_call',[{'to':addr,'data':'0x313ce567'},tag]),'totalSupply':('eth_call',[{'to':addr,'data':'0x18160ddd'},tag]),'implementationSlot':('eth_getStorageAt',[addr,'0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc',tag])})
 def read(u): return {k:rpc(u,*v) for k,v in calls.items()}
 with concurrent.futures.ThreadPoolExecutor() as ex: vals=list(ex.map(read,urls))
 for k in calls:
  if k=='block': assert vals[0][k]['hash']==vals[1][k]['hash']
  else: assert vals[0][k]==vals[1][k],k
 assert vals[0]['code']!='0x'
 def string(v):
  b=bytes.fromhex(v[2:]); offset=int.from_bytes(b[:32],'big'); n=int.from_bytes(b[offset:offset+32],'big');return b[offset+32:offset+32+n].decode()
 meta={k:string(vals[0][k]) for k in ['name','symbol']};meta.update({k:int(vals[0][k],16) for k in ['decimals','totalSupply']})
 rec={'chain':name,'address':addr,'urls':urls,'issuer_url':'https://www.jpmorgan.com/kinexys/jpm-coin','block':tag,'timestamp':datetime.datetime.now(datetime.timezone.utc).isoformat(),'calls':calls,'responses':vals,'metadata':meta}
 (ROOT/(name.lower()+'.json')).write_text(json.dumps(rec,indent=2));print(name,tag,meta,flush=True)
with concurrent.futures.ThreadPoolExecutor() as ex: list(ex.map(run,chains))

