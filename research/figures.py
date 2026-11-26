from pathlib import Path
import json, html
p=Path('.')
fig=p/'figures';fig.mkdir(exist_ok=True)
def esc(x): return html.escape(str(x))
def txt(x,y,s,size=30,color='#eae7f5',weight=400,anchor='start'):
 return f'<text x="{x}" y="{y}" fill="{color}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{esc(s)}</text>'
def rect(x,y,w,h,fill='#211d32',stroke='#635b7d',r=15):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
def draw(name,title,sub,body,foot):
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="840" viewBox="0 0 1440 840"><rect width="1440" height="840" fill="#14121e"/><path d="M0 0H1440" stroke="#d4e943" stroke-width="12"/>'+txt(60,90,title,45,'#f7f6fc',700)+txt(60,137,sub,25,'#b9b4ca')+body+txt(60,802,foot,22,'#b9b4ca')+'</svg>'
 (fig/(name+'.svg')).write_text(svg)
body=''
for x,title,lines,accent in [(60,'Public chains',['Base and Ethereum','JPM Coin','Approved counterparties'],'#b5a5fa'),(510,'Bank-operated chain',['Citi Token Services','Private permissioned','Citi owns and operates'],'#b5a5fa'),(960,'Institution-led ledger',['Rayls Sovereign','Local balances and rules','Optional network links'],'#d4e943')]:
 body+=rect(x,215,420,360)+txt(x+26,275,title,30,accent,700)
 for i,line in enumerate(lines):body+=txt(x+26,345+62*i,line,27)
body+=txt(60,680,'Canton: HSBC / Uber delivery-versus-payment pilot (30 Oct 2026).',30,'#eae7f5')
draw('01-architectures','How banks record digital deposits','Different infrastructure choices; different asset rules.',body,'Sources: issuer announcements, Rayls documentation • 26 Nov 2026')
rows=[('J.P. Morgan','Base / Ethereum','Live institutional offering'),('Citi','Citi private blockchain','Commercial service'),('HSBC','Canton','Specific settlement pilot'),('Rayls','Sovereign','Documented; Drex pilot evaluated')]
body=rect(60,185,1320,520)
for x,label in [(86,'Institution'),(480,'Network'),(910,'Status')]:body+=txt(x,245,label,28,'#d4e943',700)
for i,row in enumerate(rows):
 y=320+i*98
 body+=f'<path d="M85 {y-48}H1355" stroke="#635b7d" opacity=".6"/>'
 for x,label in zip([86,480,910],row):body+=txt(x,y,label,22 if x==910 else 25)
draw('02-adoption','Institutional deposit examples','Selected documented cases, not a market-share ranking.',body,'Status as of 26 Nov 2026 • Source links in the research repository')
body=''
for x,title,block,addr in [(60,'Base','62,610,342','0x7e0a…6b82'),(735,'Ethereum','26,500,733','0xb290…73A3')]:
 body+=rect(x,200,645,445)+txt(x+30,260,title,40,'#d4e943',700)+txt(x+30,332,'Finalized block: '+block,30)+txt(x+30,400,'JPMD / JPMD • 2 decimals',30)+txt(x+30,466,addr,30)+txt(x+30,540,'2 independent RPC endpoints',28)+txt(x+30,600,'Pinned-block recheck: PASS',27,'#d4e943',700)
draw('03-public-check','Checking issuer-linked contracts','Read-only queries on two public networks.',body,'26 Nov 2026 • Contract state, not customer activity or bank liabilities')
rows=[('Mint',1,1000,1000,0),('Transfer',1,1000,750,250),('Unauthorized mint',0,1000,750,250),('Unauthorized burn',0,1000,750,250),('Insufficient balance',0,1000,750,250),('Mock frozen status',0,1000,750,250),('Burn',1,900,750,150)]
body=rect(60,175,1320,530)
for x,label in [(86,'Operation'),(620,'Receipt'),(850,'Supply'),(1060,'A'),(1220,'B')]:body+=txt(x,230,label,26,'#d4e943',700)
for i,(name,ok,s,a,b) in enumerate(rows):
 y=290+58*i
 body+=f'<path d="M85 {y-38}H1355" stroke="#635b7d" opacity=".55"/>'
 for x,v in [(86,name),(620,'Success' if ok else 'Rejected'),(850,s),(1060,a),(1220,b)]:body+=txt(x,y,v,24,'#d4e943' if x==620 else '#eae7f5',700 if x==620 else 400)
body+=txt(60,754,'Final reconciliation: 750 + 150 = 900 simulated units.',32,'#d4e943',700)
draw('04-lifecycle','Native Rayls contract-level test','Seven operations • Three successful • Four rejected as expected',body,'Ganache + upstream mock endpoint / registry • Not a full Sovereign network')

