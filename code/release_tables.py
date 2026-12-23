"""builds release/data/*.csv and prints every number used in the text"""
import json,csv,re,collections,os,sys; sys.stdout.reconfigure(encoding='utf8'); sys.argv=['x']
src=open('final.py',encoding='utf8').read().split("os.makedirs('release/data'")[0]; exec(src)
def photo(n):
    b=[x for x in R[n]['obs'] if x['id']==BEST[n][0]][0]; t={n,b['taxon']}; o=[x for x in R[n]['obs'] if x['taxon'] in t and not x['captive'] and (x['on'] or '')[:4]>='1980']; y=sorted(x['on'][:4] for x in o)
    return [len(o),len({x['who'] for x in o}),y[0],y[-1],len({i[0] for i in b['ids'] if i[2] in t and i[4]})]
from known import KNOWN,PART
OUT={'Aloe bakeri':'both readers called it alive; moved out because the only photo is from 2003 and its note says the only known site was destroyed in 2006 (other populations are mentioned, and a specimen of 2022 exists)'}
SYN=J('check/iucn_syn.json'); rep=lambda n:KNOWN[n][1] if n in KNOWN else 'partly: '+PART[n][0] if n in PART else 'no report found'; lk=lambda n:KNOWN[n][2] if n in KNOWN else PART[n][1] if n in PART else ''
cl=lambda n:(M[n][0],B[n]['class']); alive=[n for n in M if cl(n)==('ALIVE','ALIVE') and n not in OUT]; plants=[n for n in alive if n in N]; print('alive',len(alive),'Kew',len(plants),'IUCN',sum(bool(X[n]['iucn']) for n in alive),'both',[n for n in alive if X[n]['iucn'] and n in N])
assert all(k in alive for k in KNOWN),[k for k in KNOWN if k not in alive]
print('already reported: Kew',sum(n in KNOWN for n in plants),'of',len(plants),'; IUCN only',[n for n in alive if n not in N and n not in KNOWN],'nothing',[n for n in plants if n not in KNOWN and n not in PART],'part',[n for n in plants if n in PART])
Y=[KNOWN[n][0] for n in plants if n in KNOWN and KNOWN[n][0]]; print('in print by 2021',sorted((KNOWN[n][0],n) for n in plants if n in KNOWN and KNOWN[n][0] and KNOWN[n][0]<=2021))
lead=[n for n in SM if n not in plants and SM[n]==SB[n]['class']=='WILD']; RK=[n for n in lead if re.search(r'Rediscovered',(RP.get(n) or {}).get('text') or '')]; print('leads',len(lead),'REPAD notes rediscovery for',len(RK),RK)
os.makedirs('release/data',exist_ok=True)
def w(f,h,rows): 
    c=csv.writer(open('release/data/'+f,'w',encoding='utf-8-sig',newline='')); c.writerow(h); c.writerows(rows); print(f,len(rows))
nat=lambda n:'; '.join(x[0] for x in N[n]['nat']) if n in N else ''
za=lambda n:'' if ZA.get(n,'none')=='none' else ZA[n]; iu=lambda n:(TW.get(n) or [[SYN[n][1]+' (as '+SYN[n][0]+')' if n in SYN else '','','','']])[0]
w('alive_62.csv',['species','family','listed_as_extinct_by','native_place_in_Kew_list','photo_record','date_of_photo','records','photographers','first_year','last_year','people_agreeing_on_the_name','IUCN_category_July_2026','South_African_red_list_as_shown_on_iNaturalist','wild_label_specimen_since_1990','already_reported_alive','source_link','year_in_print'],
 [[n,N[n]['fam'] if n in N else '','Kew and IUCN' if n in N and X[n]['iucn'] else 'Kew' if n in N else 'IUCN',nat(n),f'https://www.inaturalist.org/observations/{BEST[n][0]}',BEST[n][1],*photo(n),'Extinct' if X[n]['iucn'] else iu(n)[0] or '',za(n),(str(max(q['year'] for q in spec(n))) if n in N and spec(n) else ''),rep(n),lk(n),(KNOWN[n][0] or '') if n in KNOWN else ''] for n in sorted(alive,key=lambda n:(n not in N,n))])
w('photo_cases_145_two_readers.csv',['species','listed_by','reader_1','reader_2','reader_2_sure_1_to_5','record_reader_2','result'],
 [[n,'Kew and IUCN' if X[n]['iucn'] and X[n]['wcvp'] else 'IUCN' if X[n]['iucn'] else 'Kew',M[n][0],B[n]['class'],B[n]['sure'],f"https://www.inaturalist.org/observations/{B[n]['best']}" if B[n]['best'] else '','possible: '+OUT[n] if n in OUT else 'alive' if n in alive else 'possible' if 'ALIVE' in cl(n) else 'not shown alive'] for n in sorted(M)])
w('specimen_leads.csv',['species','family','native_place_in_Kew_list','reader_1','reader_2','newest_year_reader_2','lead','REPAD_notes_a_rediscovery','IUCN_category_July_2026','South_African_red_list_as_shown_on_iNaturalist'],
 [[n,N[n]['fam'],nat(n),SM[n],SB[n]['class'],SB[n]['best_year'] or '','yes' if n in lead else 'no','yes' if n in RK else '',iu(n)[0] or '',za(n)] for n in sorted(SM) if n not in plants])
two=[n for n in N if n in TW]; w('two_world_lists_207.csv',['species','family','native_place_in_Kew_list','Kew','IUCN_category_July_2026','IUCN_page'],[[n,N[n]['fam'],nat(n),'extinct in every native place',iu(n)[0],iu(n)[3]] for n in sorted(two,key=lambda n:(iu(n)[0],n))])
w('south_africa.csv',['species','family','Kew','South_African_red_list_as_shown_on_iNaturalist','photographed_alive'],[[n,N[n]['fam'],'extinct in every native place',za(n),'yes' if n in alive else ''] for n in sorted(ZA) if za(n)])
print('IUCN',collections.Counter(iu(n)[0] for n in two)); C=collections.Counter; print('SA all',len(ZA),C(za(n) for n in ZA)); print('SA alive',sum(n in ZA for n in plants),C(za(n) for n in plants if n in ZA)); print('IUCN of plants',C(iu(n)[0] for n in plants))
nx={n for n in two if iu(n)[0] in('Critically Endangered','Endangered','Least Concern')}; P=set(plants); print('any evidence',len(P|set(lead)|nx),'photo|lead',len(P|set(lead)))
print('possible',[n for n in M if n not in alive and 'ALIVE' in cl(n)]); print('places',C(x[0] for n in plants for x in N[n]['nat']).most_common(12)); y=[int(BEST[n][1][:4]) for n in alive]; print('years',C(v//10*10 for v in y)); print('photo>=2015',sum(photo(n)[3]>='2015' for n in alive),'>=2 photographers',sum(photo(n)[1]>1 for n in alive),'>=2 namers',sum(photo(n)[4]>1 for n in alive))
json.dump(dict(plants=plants,alive=alive,lead=lead,known={n:KNOWN[n] for n in KNOWN},part=list(PART),nx=sorted(nx)),open('check/final.json','w',encoding='utf8'),ensure_ascii=False)
