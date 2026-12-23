import json,re,time,urllib.request,html,sys,os; sys.stdout.reconfigure(encoding='utf8')
from concurrent.futures import ThreadPoolExecutor as T
S=json.load(open('check/sets.json',encoding='utf8')); SM=json.load(open('check/spec_mine.json',encoding='utf8')); N=json.load(open('kew_ext.json',encoding='utf8')); H='https://recentlyextinctspecies.com'
W=S['photo']+[n for n in SM if SM[n]=='WILD']
def get(x):
    q=urllib.request.Request(x,headers={'User-Agent':'Mozilla/5.0 (research script)'}); er=''
    for t in range(3):
        try: time.sleep(.7); return urllib.request.urlopen(q,timeout=60).read().decode('utf8','replace')
        except Exception as e: er=repr(e); time.sleep(5)
    return 'ERR '+er
ip='repad/index.json'
if os.path.exists(ip): U=json.load(open(ip))
else:
    t=open('repad/database_recently-extinct-plants.html',encoding='utf8').read(); D=sorted(set(re.findall(r'href="(/databases/[^"]+)"',t))); U=[]
    with T(2) as ex:
        for d,p in zip(D,ex.map(lambda d:get(H+d),D)): u=set(re.findall(r'href="(/[a-z0-9-]+/[a-z0-9-]+)"',p)); U+=u; print(d,len(u),p[:40] if p[:3]=='ERR' else '',flush=True)
    U=sorted(set(U)); json.dump(U,open(ip,'w'))
def one(n):
    s=n.lower().replace(' ','-'); c=[x for x in U if x.split('/')[-1].startswith(s)]
    if not c: return n,dict(url=None)
    t=re.sub(r'<(script|style).*?</\1>',' ',get(H+c[0]),flags=re.S); t=html.unescape(re.sub('<[^>]+>','\n',t)); t=re.sub(r'[ \xa0\t]+',' ',t); t=re.sub(r'\s*\n\s*','\n',t); i=t.find('Conservation Status'); return n,dict(url=H+c[0],text=t[i:i+3500])
with T(2) as ex: R=dict(ex.map(one,W))
json.dump(R,open('repad/res.json','w',encoding='utf8'),ensure_ascii=False)
for n in W:
    t=R[n].get('text') or ''; g=lambda p:(re.search(p,t) or [''])[0].replace('\n',' ')[:200]
    print(('A ' if n in S['photo'] else 'S ')+n,'|',R[n]['url'] and 'yes','|',g(r'Last record[^\n]*(\n[^\n]*)?'),'|',g(r'Rediscover[^\n]*\n?[^\n]*(\n[^\n]*)?'))
print('DONE')
