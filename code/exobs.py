"""For the matched extinct species: every research-grade photo record with notes, from iNaturalist, one call every 3 s -> exobs.json"""
import json,time,urllib.request,urllib.parse,os,sys; sys.stdout.reconfigure(encoding='utf8')
X=json.load(open('extinct_use.json',encoding='utf8')); f='exobs.json'; R=json.load(open(f,encoding='utf8')) if os.path.exists(f) else {}
def get(u):
    for t in range(6):
        try: return json.load(urllib.request.urlopen(u,timeout=60))
        except Exception as e: print('wait',e,flush=True); time.sleep(20*(t+1))
for x in X:
    if x['name'] in R: continue
    o=[]; tot=0
    for nm in dict.fromkeys([x['match'][4],x['match'][1],x['name']]):
        d=get('https://api.inaturalist.org/v1/observations?'+urllib.parse.urlencode(dict(taxon_name=nm,quality_grade='research',per_page=30,order_by='observed_on',order='asc'))); time.sleep(3)
        if d and d['total_results']:
            tot=d['total_results']
            for q in d['results']:
                t=q.get('taxon') or {}
                o.append(dict(id=q['id'],taxon=t.get('name'),rank=t.get('rank'),extinct=t.get('extinct'),on=q.get('observed_on'),place=q.get('place_guess'),captive=q.get('captive'),desc=(q.get('description') or '')[:600],who=q['user']['login'],pic=((q.get('photos') or [{}])[0].get('url') or '').replace('square','medium'),ids=[(i['user']['login'],i['created_at'][:10],(i.get('taxon') or {}).get('name'),(i.get('body') or '')[:500],i.get('current'),i['user'].get('identifications_count')) for i in q.get('identifications') or []],com=[(c['user']['login'],c['created_at'][:10],c['body'][:600]) for c in q.get('comments') or []],ann=[(a.get('controlled_attribute_id'),a.get('controlled_value_id')) for a in q.get('annotations') or []]))
            break
    R[x['name']]=dict(total=tot,obs=o); json.dump(R,open(f,'w',encoding='utf8'),ensure_ascii=False)
print('DONE',len(R))
