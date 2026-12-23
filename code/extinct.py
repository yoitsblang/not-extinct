"""Second list: officially extinct yet photographed -> extinct.json. Rule in RULES.md"""
import zipfile,io,csv,json,glob,os,collections,sys; import pyarrow as pa,pyarrow.parquet as pq,pyarrow.compute as pc; csv.field_size_limit(10**9); pa.set_cpu_count(2); sys.stdout.reconfigure(encoding='utf8')
T=pa.concat_tables([pq.read_table(f) for f in glob.glob('lost/*.parquet') if os.path.getsize(f)]).group_by(['sp','kind']).aggregate([('n','sum'),('y0','min'),('y1','max')]).rename_columns(['sp','kind','n','y0','y1'])
I={r['sp']:(r['n'],r['y0'],r['y1']) for r in T.filter(pc.equal(T['kind'],'inat')).to_pylist()}; print('iNat species',len(I))
o=T.filter(pc.invert(pc.is_in(T['kind'],pa.array(['inat','FOSSIL_SPECIMEN'])))).group_by('sp').aggregate([('n','sum'),('y1','max')]); O={a:(b,c) for a,b,c in zip(*[o[k].to_pylist() for k in ('sp','n_sum','y1_max')])}
z=zipfile.ZipFile('lists/iucn.zip'); st={}; c=collections.Counter()
for r in csv.reader(io.TextIOWrapper(z.open('distribution.txt'),'utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    if r[2]=='Global': st[r[0]]=(r[5],r[6]); c[(r[5],r[6])]+=1
print(c.most_common(30)); E={}; ac={}; syn=[]
for r in csv.reader(io.TextIOWrapper(z.open('taxon.txt'),'utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    nm=' '.join((r[7]+' '+r[8]).split()); 
    if r[12]=='accepted': ac[r[0]]=nm
    if r[10]!='species': continue
    s=st.get(r[13] if r[12]!='accepted' else r[0]); 
    if s and ('xtinct' in s[0] or s[1] in('Extinct','Possibly Extinct','Absent')): E.setdefault(nm,('IUCN',s[0],s[1],ac.get(r[13],nm) if r[12]!='accepted' else nm,r[15] if len(r)>15 else '',r[12],r[6],'Plantae' if r[2]=='PLANTAE' else 'Fungi' if r[2]=='FUNGI' else 'Animalia'))
print('IUCN names',len(E))
z=zipfile.ZipFile('lists/wcvp.zip'); D=collections.defaultdict(lambda:[0,0,[]])
for r in csv.DictReader(io.TextIOWrapper(z.open('wcvp_distribution.csv'),'utf8'),delimiter='|',quoting=csv.QUOTE_NONE):
    if r['introduced']!='1': d=D[r['plant_name_id']]; d[0]+=1; d[1]+=r['extinct']=='1'; d[2].append(r['area'])
X={k:v[2] for k,v in D.items() if v[0] and v[0]==v[1]}; print('WCVP all native places extinct',len(X)); W={}; nmz={}
for r in csv.DictReader(io.TextIOWrapper(z.open('wcvp_names.csv'),'utf8'),delimiter='|',quoting=csv.QUOTE_NONE):
    if r['taxon_rank']!='Species' or r['genus_hybrid'] or r['species_hybrid']: continue
    a=r['accepted_plant_name_id']
    if r['plant_name_id']==a: nmz[a]=r['taxon_name']
    if a in X: W.setdefault(r['taxon_name'],[]).append((a,r['taxon_status'],r['family'],r['lifeform_description']))
# names -> GBIF species keys (Catalogue of Life), slowly, kept in keys.json
import urllib.request,urllib.parse,time,concurrent.futures as cf
AW={}
for nm,q in W.items():
    for a,stt,fam,lf in q:
        if stt=='Accepted': AW[nm]=dict(fam=fam,life=lf,places=X[a])
Kf='keys.json'; KEY=json.load(open(Kf,encoding='utf8')) if os.path.exists(Kf) else {}
def look(a):
    nm,kg=a; u='https://api.gbif.org/v2/species/match?'+urllib.parse.urlencode(dict(scientificName=nm,kingdom=kg,strict='true',checklistKey='7ddf754f-d193-4cc9-b351-99906754a03b'))
    for t in range(6):
        try: d=json.load(urllib.request.urlopen(u,timeout=30)); time.sleep(.35); break
        except Exception as e: time.sleep(5*(t+1)); d=None
    if d is None: return nm,None
    us=d.get('usage') or {}; ac=d.get('acceptedUsage') or us; return nm,[us.get('key'),us.get('canonicalName'),us.get('status'),ac.get('key'),ac.get('canonicalName'),ac.get('rank'),(d.get('diagnostics') or {}).get('matchType')]
kg={}
for n,e in E.items(): kg[n]=e[7]
for n in AW: kg[n]='Plantae'
todo=[(n,k) for n,k in kg.items() if n not in KEY]; print('to look up',len(todo),flush=True)
with cf.ThreadPoolExecutor(2) as p:
    for i,(n,r) in enumerate(p.map(look,todo)):
        if r: KEY[n]=r
        if i%200==199: json.dump(KEY,open(Kf,'w',encoding='utf8'),ensure_ascii=False); print(i+1,flush=True)
json.dump(KEY,open(Kf,'w',encoding='utf8'),ensure_ascii=False)
out=[]
for nm in kg:
    r=KEY.get(nm)
    if not r: continue
    k=r[3] if r[3] in I else r[0]
    if k in I: out.append(dict(name=nm,key=k,match=r,inat=I[k],other=O.get(k),iucn=E.get(nm),wcvp=AW.get(nm)))
json.dump(out,open('extinct.json','w',encoding='utf8'),ensure_ascii=False,indent=0); print('looked up',len(KEY),'of',len(kg),'| photographed',len(out),'IUCN',sum(1 for x in out if x['iucn']),'Kew',sum(1 for x in out if x['wcvp']),'both',sum(1 for x in out if x['iucn'] and x['wcvp']))
