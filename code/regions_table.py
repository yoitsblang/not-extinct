"""grade3.json + the hand check -> release/regions/{checked.csv,leads.csv} and the numbers for the page"""
import json,csv
from collections import Counter
J=lambda p:json.load(open('F:/LostSpecies/reg/'+p,encoding='utf8'))
G=J('grade3.json'); C={(c['name'],c['area']):c for c in J('cases.json')}; Nt={tuple(l.split('|')[:2]):l.rstrip('\n').split('|',2)[2] for l in open('notes.txt',encoding='utf8') if '|' in l}
FOUND='''Bupleurum tenuissimum|Belgium;Scirpoides holoschoenus|Belgium;Cephalanthera longifolia|Netherlands;Moenchia erecta|Netherlands;Spirobassia hirsuta|Sweden;Pedicularis sceptrum-carolinum|Austria;Luronium natans|Czechia-Slovakia;Carpesium cernuum|Germany;Crassula tillaea|Germany;Marsilea quadrifolia|Germany;Sabulina stricta|Germany;Spiraea crenata|Hungary;Cyperus michelianus|Switzerland;Schwalbea americana|Alabama;Schwalbea americana|Massachusetts;Stachys hydrophila|Algeria;Spermolepis lateriflora|California;Lysimachia minima|Minnesota;Amaranthus pumilus|New Jersey;Caladenia brachyscapa|Tasmania'''.split(';')
REC='''Asplenium septentrionale|Netherlands;Pulsatilla vulgaris|Finland;Ophrys × pietzschii|Great Britain;Salix myrsinifolia|Italy;Cyperus laevigatus|Portugal;Festuca maritima|Portugal;Sporobolus pungens|Portugal;Vallisneria spiralis|Spain;Condylocarpon glabrum|Brazil Southeast;Megadenia pygmaea|Buryatiya;Paramachaerium gruberi|Costa Rica;Tricalysia micrantha|Gabon;Ottelia cordata|Hainan;Crataegus submollis|Minnesota;Leiocarpa websteri|Northern Territory;Senna italica|Socotra;Cullen microcephalum|South Australia;Actaea × ludovicii|Vermont'''.split(';')
W={'WILD':'living wild plants','MIXED':'living wild plants, and planted ones','BACK':'planted back after it was lost','ESCAPE':'garden, sown or stray plants','NAME':'probably another species, or a matter of naming','GONE':'the mark looks right','OPEN':'not settled'}
URL={('Condylocarpon glabrum','Brazil Southeast'):'https://www.gbif.org/species/7874053'}
R=[]
for f in 'ABC':
    for x in J(f'hand/out_{f}.json'):
        k=(x['name'],x['area']); c=C[k]; v=G.get(c['mark']); v=v if v and v['name']==x['name'] else v; kk='|'.join(k)
        grp='' if x['class'] not in('WILD','MIXED') else 'found again' if kk in FOUND else 'records only' if kk in REC else 'listed as living'
        R.append(dict(species=x['name'],author=c['auth'],family=c['fam'],region=x['area'],region_code=c['code'],verdict=W[x['class']],group=grp,how_sure=x['sure'],note=Nt[k],source=x['source'],link=URL.get(k,x['url']),found_again=x['first_after'] or '',photo_records=v['nph'] if v else 0,photographers=v['nobs'] if v else 0,photo_years=f"{v['yrs'][0]}-{v['yrs'][1]}" if v and v['yrs'] else '',official_records=v['nO'] if v else 0,official_years=f"{v['yO'][0]}-{v['yO'][1]}" if v and v['yO'] else '',meets_rule='yes' if v and(v['cls']=='STRONG' or v['off']) else 'no, after my correction',_c=x['class'],_p=v['cls'] if v else None,_o=bool(v and v['off'])))
assert sum(r['group']=='found again' for r in R)==len(FOUND)==20 and sum(r['group']=='records only' for r in R)==len(REC)
def wr(p,rows,cols):
    with open(p,'w',newline='',encoding='utf8') as h: w=csv.DictWriter(h,cols,extrasaction='ignore',lineterminator='\n'); w.writeheader(); w.writerows(rows)
R.sort(key=lambda r:(r['region'],r['species'])); wr('F:/LostSpecies/release/regions/checked.csv',R,[c for c in R[0] if c[0]!='_'])
done={(r['species'],r['region']) for r in R}
L=[dict(species=v['name'],author=v['auth'],family=v['fam'],region=v['area'],region_code=v['code'],photo_records=v['nph'],photographers=v['nobs'],photo_years=f"{v['yrs'][0]}-{v['yrs'][1]}" if v['yrs'] else '',other_records=v['nS'],other_years=f"{v['yS'][0]}-{v['yS'][1]}" if v['yS'] else '') for v in G.values() if (v['name'],v['area']) not in done]
L.sort(key=lambda r:(r['region'],r['species'])); wr('F:/LostSpecies/release/regions/leads.csv',L,list(L[0]))
if __name__=='__main__':
    print('checked',len(R),Counter(r['_c'] for r in R),Counter(r['group'] for r in R)); print('leads',len(L),'with photos',sum(r['photo_records']>0 for r in L)); A=list(G.values()); print('any',len(A),'photos',sum(v['nph']>0 for v in A),'strong',sum(v['cls']=='STRONG' for v in A),'official',sum(v['off'] for v in A),'cases',sum(v['cls']=='STRONG' or v['off'] for v in A))
    wm=lambda S:(sum(r['_c'] in('WILD','MIXED') for r in S),len(S)); print('strong photos -> wild',wm([r for r in R if r['_p']=='STRONG']),'official',wm([r for r in R if r['_o']]),'both',wm([r for r in R if r['_o'] and r['_p']=='STRONG']),'photo only',wm([r for r in R if not r['_o'] and r['_p']=='STRONG']))
    print('met rule',wm([r for r in R if r['meets_rule']=='yes'])); print('species in wild',len({r['species'] for r in R if r['group']}),'regions',len({r['region'] for r in R if r['group']}),'sure',Counter(r['how_sure'] for r in R if r['group']))
    for n in('Megadenia pygmaea','Asplenium listeri','Acorus americanus','Gentiana andrewsii','Sporobolus pungens','Actaea × ludovicii'): print([ (r['region'],r['photo_records'],r['photographers'],r['photo_years'],r['official_records'],r['official_years']) for r in R if r['species']==n])
