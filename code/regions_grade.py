import json,re,unicodedata
from collections import Counter,defaultdict
from ds_cls import cls
G=json.load(open('grade2.json')); ab=set(json.load(open('absent.json'))); n=lambda s:re.sub('[^a-z]','',unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower())
SUB={'US','CA','BR','AU','MX','RU','CN','IN','ZA','AR','CL','ID','NZ'}; cc=defaultdict(Counter)
R=json.load(open('match.json'))
for v in R.values():
    for r in v['rec']:
        if r['deep'] and r['cc']: cc[v['code']][r['cc']]+=1
def sea(v,r):
    if r['ins'] or r['deep']: return True
    c=cc[v['code']].most_common(1)
    if r['cc'] and c and r['cc']!=c[0][0]: return False
    if r['cc'] in SUB and r['st']: 
        a,b=n(v['area']),n(r['st']); return a in b or b in a or v['code'] in('XMS','MXI')
    return True
drop=Counter(); O={}
for k,v in G.items():
    P=[r for r in v['photos'] if r['gbif'] not in ab and sea(v,r)]; S=[r for r in v['other'] if r['gbif'] not in ab and sea(v,r)]
    drop['p']+=len(v['photos'])-len(P); drop['o']+=len(v['other'])-len(S)
    if len(P)<len(v['photos']): print('photo drop',v['name'],v['area'],len(v['photos']),'->',len(P),Counter(r['st'] for r in v['photos'] if r not in P).most_common(2))
    F=[r for r in S if cls(r['ds'])=='official']; off=len(F)>=3 and len({r['y'] for r in F})>=2
    c='STRONG' if len(P)>=3 and len({r['who'] for r in P})>=2 and len({r['y'] for r in P})>=2 else 'SOME' if P else 'NOPHOTO'
    if not P and not S: drop['gone']+=1; continue
    ys=lambda L:[min(r['y'] for r in L),max(r['y'] for r in L)] if L else None
    O[k]=dict(v,cls=c,off=off,nph=len(P),nobs=len({r['who'] for r in P}),yrs=ys(P),sites=len({(round(r['lat'],1),round(r['lon'],1)) for r in P}),nO=len(F),yO=ys(F),nS=len(S),yS=ys(S),photos=P,other=S)
json.dump(O,open('grade3.json','w')); print(drop,len(G),'->',len(O)); print(Counter((v['cls'],v['off']) for v in O.values()))
C=json.load(open('cases.json')); print('cases that fell out:'); 
for c in C:
    v=O.get(c['mark']); 
    if not v or not(v['cls']=='STRONG' or v['off']): print('  ',c['name'],c['area'],c['photo'],c['official'],'->',(v['cls'],v['off'],v['nph'],v['nO']) if v else None)
