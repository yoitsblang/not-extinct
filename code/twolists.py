"""For each species on Kew's fully-extinct list: what does the IUCN Red List (July 2026 copy) say? -> check/twolists.json"""
import zipfile,io,csv,json,collections,sys; csv.field_size_limit(10**9); sys.stdout.reconfigure(encoding='utf8')
N=json.load(open('kew_ext.json',encoding='utf8')); z=zipfile.ZipFile('lists/iucn.zip'); st={}
for r in csv.reader(io.TextIOWrapper(z.open('distribution.txt'),'utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    if r[2]=='Global': st[r[0]]=(r[5],r[6])
O={}; 
for r in csv.reader(io.TextIOWrapper(z.open('taxon.txt'),'utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    nm=' '.join(r[7].split()+r[8].split()) if not r[7].endswith(r[8]) else r[7]; nm=' '.join((r[7]+' '+r[8]).split())
    if r[10]=='species' and r[2]=='PLANTAE' and nm in N:
        k=r[0] if r[12]=='accepted' else r[13]; s=st.get(k)
        if s: O.setdefault(nm,[]).append([s[0],s[1],r[12],r[15] if len(r)>15 else ''])
c=collections.Counter(v[0][0] for v in O.values()); print(len(N),'Kew extinct; in IUCN',len(O),c)
M=json.load(open('check/mine.json',encoding='utf8')); B={r['species']:r['class'] for k in (1,2) for r in json.load(open(f'check/blind_{k}.json',encoding='utf8'))}
al=[n for n in N if M.get(n,[''])[0]=='ALIVE'==B.get(n)]; print(len(al)); [print(n,'|',O.get(n,[['-','','','']])[0]) for n in sorted(al)]
json.dump(O,open('check/twolists.json','w',encoding='utf8'),ensure_ascii=False)
print([n for n,v in M.items() if v[0]=='ALIVE'==B[n] and n not in N])
