import json,urllib.request,urllib.parse,time,sys,os,concurrent.futures as cf; sys.stdout.reconfigure(encoding='utf8')
K=json.load(open('keys.json',encoding='utf8')); N=json.load(open('kew_ext.json',encoding='utf8')); f='specs.json'; R=json.load(open(f,encoding='utf8')) if os.path.exists(f) else {}; ck='7ddf754f-d193-4cc9-b351-99906754a03b'
F=['key','year','eventDate','country','countryCode','stateProvince','locality','habitat','occurrenceRemarks','fieldNotes','establishmentMeans','degreeOfEstablishment','institutionCode','collectionCode','catalogNumber','scientificName','recordedBy','identifiedBy','dateIdentified','issues']
def one(n):
    r=K.get(n) or [None]*7
    if not r[3] or r[5]!='SPECIES': return n,dict(skip=r)
    u='https://api.gbif.org/v1/occurrence/search?'+urllib.parse.urlencode(dict(taxonKey=r[3],checklistKey=ck,basisOfRecord='PRESERVED_SPECIMEN',year='1990,2026',limit=60))
    for t in range(7):
        try: d=json.load(urllib.request.urlopen(u,timeout=60)); time.sleep(.8); return n,dict(match=r,count=d['count'],rec=[{k:q.get(k) for k in F if q.get(k)} for q in d['results']])
        except Exception as e: time.sleep(8*(t+1)); er=repr(e)[:90]
    return n,dict(err=er)
W=[n for n in N if n not in R or 'err' in R[n]]; print(len(W),flush=True)
with cf.ThreadPoolExecutor(2) as ex:
    for i,(n,r) in enumerate(ex.map(one,W)):
        R[n]=r
        if i%50==0: json.dump(R,open(f,'w',encoding='utf8'),ensure_ascii=False); print(i,flush=True)
json.dump(R,open(f,'w',encoding='utf8'),ensure_ascii=False); print('DONE',len(R),sum('err' in r for r in R.values()),sum('skip' in r for r in R.values()),sum(bool(r.get('count')) for r in R.values()))
