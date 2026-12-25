"""Records inside the region where Kew marks the plant extinct. Writes match.json"""
import json,glob,numpy as np,pyarrow.parquet as pq,pyarrow as pa,sys
from collections import defaultdict,Counter
from matplotlib.path import Path
from scipy.spatial import cKDTree
INAT='50c9509d-22c7-4a22-a47d-8c48425ef4a7'
J=json.load(open('names.json')); N=J['names']; acc=J['acc']; keep=json.load(open('../regext.json')); G=json.load(open('level3.geojson'))
xyz=lambda lo,la:np.c_[np.cos(np.radians(la))*np.cos(np.radians(lo)),np.cos(np.radians(la))*np.sin(np.radians(lo)),np.sin(np.radians(la))]*6371
P={}
for f in G['features']:
    g=f['geometry']; co=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]; R=[np.array(r) for p in co for r in p]; B=[]
    for r in R:
        d=np.hypot(*np.diff(r,axis=0).T); n=np.maximum(1,np.ceil(d/.03)).astype(int); B.append(np.concatenate([np.linspace(r[i],r[i+1],n[i],endpoint=False) for i in range(len(r)-1)]))
    P[f['properties']['LEVEL3_COD']]=(R,cKDTree(xyz(*np.concatenate(B).T)),f['properties']['LEVEL3_NAM'])
def inside(R,x):
    c=np.zeros(len(x),int)
    for r in R:
        m=(x[:,0]>=r[:,0].min())&(x[:,0]<=r[:,0].max())&(x[:,1]>=r[:,1].min())&(x[:,1]<=r[:,1].max())
        if m.any(): c[m]+=Path(r).contains_points(x[m])
    return c%2==1
# only records in or near the box of a region where that plant is marked: keeps memory small
import pandas as pd
box={}
for c,(R,t,nm) in P.items():
    q=np.concatenate(R); box[c]=(q[:,0].min()-.6,q[:,0].max()+.6,q[:,1].min()-.6,q[:,1].max()+.6)
MB=defaultdict(list)
for d in keep:
    if d['area_code_l3'] in box and acc[d['plant_name_id']]['rank']=='Species': MB[d['plant_name_id']].append(d['area_code_l3'])
MK=pd.DataFrame([(s_,*box[c]) for s_,cs in MB.items() for c in set(cs)],columns=['sid','x0','x1','y0','y1']); parts=[]; total=0
for fn in sorted(glob.glob('rec/*.parquet')):
    t_=pq.read_table(fn); total+=t_.num_rows; q=t_.select(['species','verbatimscientificname','decimallatitude','decimallongitude']).to_pandas(); q['row']=np.arange(len(q)); q['sid']=q['verbatimscientificname'].map(N); q['sid']=q['sid'].fillna(q['species'].map(N)); q=q.dropna(subset=['sid','decimallatitude','decimallongitude'])
    z=q.merge(MK,on='sid'); z=z[(z.decimallongitude>=z.x0)&(z.decimallongitude<=z.x1)&(z.decimallatitude>=z.y0)&(z.decimallatitude<=z.y1)]; r=np.unique(z['row'].to_numpy())
    if len(r): parts.append(t_.take(pa.array(r)).append_column('sid',pa.array(q.set_index('row')['sid'].reindex(r).tolist())))
T=pa.concat_tables(parts,promote_options='permissive').to_pydict(); n=len(T['year']); print(total,'records,',n,'in or near a marked box')
by=defaultdict(list)
for i,s_ in enumerate(T['sid']):
    if (T['occurrencestatus'][i] or 'PRESENT').upper()!='ABSENT': by[s_].append(i)
full=Counter(d['plant_name_id'] for d in keep); marks=[d for d in keep if acc[d['plant_name_id']]['rank']=='Species']; k848=set(x.get('id') or x.get('plant_name_id') for x in json.load(open('../kew_ext.json'))) if '-x' in sys.argv else set()
land=None; out=[]; allr=[(c,)+P[c] for c in P]
def anyland(x):
    m=np.zeros(len(x),bool)
    for c,R,t,nm in allr: m|=inside(R,x)
    return m
for d in marks:
    s=d['plant_name_id']; ix=by.get(s)
    if not ix or d['area_code_l3'] not in P: continue
    R,t,nm=P[d['area_code_l3']]; x=np.array([(T['decimallongitude'][i],T['decimallatitude'][i]) for i in ix]); dist=2*6371*np.arcsin(np.minimum(1,t.query(xyz(x[:,0],x[:,1]))[0]/12742)); q=dist<30; ins=inside(R,x); near=~ins&q
    if near.any(): w=np.where(near)[0]; near[w[anyland(x[w])]]=False
    for a,i in enumerate(ix):
        if ins[a] or near[a]: out.append(dict(mark=d['plant_locality_id'],s=s,area=d['area'],code=d['area_code_l3'],i=i,ins=bool(ins[a]),deep=bool(ins[a] and dist[a]>=30),dist=round(float(dist[a]),1)))
print(len(out),'records in marked regions, of',len({o['mark'] for o in out}),'marks')
C=defaultdict(Counter); 
for o in out: C[o['code']][(T['countrycode'][o['i']],)]+=1
res={}
for o in out:
    i=o['i']; y=T['year'][i]
    if y is None: continue
    kind='photo' if T['datasetkey'][i]==INAT else ('specimen' if T['basisofrecord'][i] in('PRESERVED_SPECIMEN','MATERIAL_SAMPLE') else 'seen')
    m=res.setdefault(o['mark'],dict(s=o['s'],name=acc[o['s']]['name'],auth=acc[o['s']]['auth'],fam=acc[o['s']]['fam'],area=o['area'],code=o['code'],rec=[]))
    m['rec'].append(dict(kind=kind,y=y,m=T['month'][i],d=T['day'][i],lat=T['decimallatitude'][i],lon=T['decimallongitude'][i],unc=T['coordinateuncertaintyinmeters'][i],cc=T['countrycode'][i],st=T['stateprovince'][i],who=str(T['recordedby'][i])[:80],id=T['occurrenceid'][i],gbif=str(T['gbifid'][i]),own=T['verbatimscientificname'][i],est=T['establishmentmeans'][i],ds=T['datasetkey'][i],deep=o['deep'],ins=o['ins'],loc=(T['locality'][i] or '')[:140]))
json.dump(res,open('match.json','w')); print(len(res))
ph={k:[r for r in v['rec'] if r['kind']=='photo' and r['y']>=2000] for k,v in res.items()}
strong=[k for k,v in ph.items() if len(v)>=3 and len({r['who'] for r in v})>=2 and len({r['y'] for r in v})>=2]; some=[k for k,v in ph.items() if v and k not in strong]
print('marks with photos since 2000',len(strong)+len(some),'strong',len(strong),'some',len(some)); print(Counter(res[k]['area'] for k in strong).most_common(40))
