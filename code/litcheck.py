"""Has the find already been reported in a paper? Titles with the species' name (Crossref) and full-text hits (Europe PMC) -> check/lit.json"""
import json,time,urllib.request,urllib.parse,sys,re,concurrent.futures as cf; sys.stdout.reconfigure(encoding='utf8')
A=json.load(open('check/mine.json',encoding='utf8')); W=[n for n,v in A.items() if v[0] in('ALIVE','MAYBE','NAME')]
def get(u):
    for t in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script/1.0'}),timeout=40))
        except Exception as e: time.sleep(5*(t+1))
def one(n):
    g,e=n.split()[0],n.split()[-1]; st=e[:max(5,len(e)-3)].lower(); r=dict(cr=[],pmc=[])
    d=get('https://api.crossref.org/works?'+urllib.parse.urlencode({'query.bibliographic':n+' rediscovery extinct','rows':20,'select':'title,DOI,issued,container-title,abstract','filter':'from-pub-date:1995'}))
    for w in (d or {}).get('message',{}).get('items',[]):
        ti=re.sub('<[^>]+>','',(w.get('title') or [''])[0]); ab=re.sub('<[^>]+>','',w.get('abstract') or '')
        if st in (ti+' '+ab).lower() and g[:4].lower() in (ti+' '+ab).lower(): r['cr'].append((w['issued']['date-parts'][0][0],ti[:160],(w.get('container-title') or [''])[0],w['DOI']))
    d=get('https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urllib.parse.urlencode(dict(query=f'"{n}"',format='json',pageSize=8,sort='P_PDATE_D desc')))
    r['npmc']=(d or {}).get('hitCount'); r['pmc']=[(w.get('pubYear'),(w.get('title') or '')[:130],w.get('doi')) for w in (d or {}).get('resultList',{}).get('result',[])][:6]; time.sleep(1); return n,r
R={}
with cf.ThreadPoolExecutor(3) as ex:
    for n,r in ex.map(one,W): R[n]=r
json.dump(R,open('check/lit.json','w',encoding='utf8'),ensure_ascii=False)
for n,r in R.items(): print('\n*',n,'| full-text hits',r['npmc']); [print('   T',*x) for x in r['cr'][:4]]; [print('   F',*x) for x in r['pmc'][:3]]
