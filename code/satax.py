"""Every South African species on Kew's fully-extinct list: what does South Africa's own red list say (as carried by iNaturalist)? -> satax.json. One call every 2.5 s"""
import json,time,urllib.request,urllib.parse,sys; sys.stdout.reconfigure(encoding='utf8')
N=json.load(open('kew_ext.json',encoding='utf8')); SA={'Cape Provinces','KwaZulu-Natal','Northern Provinces','Free State'}
W=[n for n,v in N.items() if any(x[0] in SA for x in v['nat'])]; print(len(W),flush=True); R={}; ids={}
def get(u):
    for t in range(6):
        try: return json.load(urllib.request.urlopen(u,timeout=60))
        except Exception as e: print('wait',e,flush=True); time.sleep(20*(t+1))
for n in W:
    d=get('https://api.inaturalist.org/v1/taxa?'+urllib.parse.urlencode(dict(q=n,rank='species',per_page=5,is_active='any'))); time.sleep(2.5)
    q=[r for r in d['results'] if n in (r['name'],r.get('matched_term'))]
    R[n]=dict(cand=[(r['id'],r['name'],r.get('is_active'),r.get('observations_count'),r.get('current_synonymous_taxon_ids')) for r in q]); json.dump(R,open('satax.json','w',encoding='utf8'),ensure_ascii=False)
I=sorted({c[0] for r in R.values() for c in r['cand']}); print('ids',len(I),flush=True); C={}
for i in range(0,len(I),25):
    d=get('https://api.inaturalist.org/v1/taxa/'+','.join(map(str,I[i:i+25]))); time.sleep(3)
    for r in d['results']: C[r['id']]=[(s.get('authority'),s.get('status'),s.get('status_name'),(s.get('place') or {}).get('name'),s.get('url'),s.get('description')) for s in r.get('conservation_statuses') or []]
for r in R.values(): r['cs']={str(c[0]):C.get(c[0]) for c in r['cand']}
json.dump(R,open('satax.json','w',encoding='utf8'),ensure_ascii=False); print('DONE',len(R))
