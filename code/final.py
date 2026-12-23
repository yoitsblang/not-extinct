"""All evidence for the 848 plants on Kew's fully-extinct list and the IUCN Extinct animals -> release/data/*.csv and the counts used in the text"""
import json,csv,re,collections,os,sys; sys.stdout.reconfigure(encoding='utf8')
J=lambda f:json.load(open(f,encoding='utf8')); N=J('kew_ext.json'); M=J('check/mine.json'); B={r['species']:r for k in (1,2) for r in J(f'check/blind_{k}.json')}; TW=J('check/twolists.json'); ZA=J('check/sanbi.json'); SP=J('specs.json'); R=J('exobs.json'); X={x['name']:x for x in J('extinct_use.json')}; BEST=J('check/best.json'); SM=J('check/spec_mine.json'); SB={r['species']:r for r in J('check/spec_blind.json')}; RP=J('repad/res.json')
def photo(n):
    o=[x for x in R[n]['obs'] if x['taxon']==n and not x['captive'] and (x['on'] or '')[:4]>='1980']; b=[x for x in R[n]['obs'] if x['id']==BEST[n][0]][0]; y=sorted(x['on'][:4] for x in o)
    return [len(o),len({x['who'] for x in o}),y[0] if y else '',y[-1] if y else '',len({i[0] for i in b['ids'] if i[2]==n and i[4]})]
def redis(n):
    t=(RP.get(n) or {}).get('text') or ''; m=re.search(r'Rediscovered(?: in)?:?\s*([^\n]*(?:\n[^\n]*)?)',t); return ' '.join(m.group(1).split())[:160] if m else ''
US='ALA ARI ARK CAL COL DEL FLA GEO HAW ILL KTY LOU MAS MRY MSO NCA NEV NWH NWJ NWM NWY ORE PEN SCA TEN TEX UTA VRG WAS WDC WIS'.split(); st=dict(ALA='Alabama',ARI='Arizona',ARK='Arkansas',CAL='California',COL='Colorado',DEL='Delaware',FLA='Florida',GEO='Georgia',HAW='Hawai',ILL='Illinois',KTY='Kentucky',LOU='Louisiana',MAS='Massachusetts',MRY='Maryland',MSO='Missouri',NCA='North Carolina',NEV='Nevada',NWH='New Hampshire',NWJ='New Jersey',NWM='New Mexico',NWY='New York',ORE='Oregon',PEN='Pennsylvania',SCA='South Carolina',TEN='Tennessee',TEX='Texas',UTA='Utah',VRG='Virginia',WAS='Washington',WDC='District of Columbia',WIS='Wisconsin',NSW='New South Wales',QLD='Queensland',SOA='South Australia',TAS='Tasmania',VIC='Victoria',WAU='Western Australia')
C=dict(AFG='AF',AGE='AR',AGS='AR',AGW='AR',AND='IN',ASC='SH',ASS='IN',AZO='PT',BAH='BS',BAL='ES',BER='BM',BGM='BE',BOL='BO',BOR='MY ID BN',BRC='CA',BZE='BR',BZL='BR',CHC='CN',CHH='CN',CHS='CN',CLC='CL',CLM='CO',CLN='CL',CMN='CM',CNY='ES',COM='KM YT',COO='CK',COR='FR',CPP='ZA',CUB='CU',CVI='CV',DOM='DO',EAS='CL',ECU='EC',EGY='EG',EHM='IN BT CN NP',ETH='ET',FIJ='FJ',FRA='FR',GAL='EC',GER='DE',GGI='ST GQ',GRB='GB',GRC='GR',HAI='HT',IND='IN',ITA='IT',IVO='CI',JAM='JM',JAP='JP',JAW='ID',JNF='CL',KAZ='KZ',KEN='KE',KOR='KR KP',LBS='LB SY',LEE='AI AG KN MS GP MF BL SX VG VI BQ',LSI='ID TL',MAU='MU',MDG='MG',MDR='PT',MLW='MW',MLY='MY SG',MOR='MA',MRQ='PF',MXE='MX',MXG='MX',MXI='MX',MXN='MX',MXS='MX',MXT='MX',NAT='ZA',NCB='IN',NET='NL',NFK='NF',NNS='JP',NWC='NC',NWG='PG ID',NZN='NZ',NZS='NZ',OGA='JP',PAK='PK',PAL='IL PS JO',PER='PE',PHI='PH',POR='PT',PUE='PR',REU='RE',ROD='MU',SCI='PF',SEN='SN',SEY='SC',SIC='IT',SIE='SL',SIN='EG',SOC='YE',SPA='ES',SRL='LK',STH='SH',SUD='SD SS',SUM='ID',SWI='CH',SWZ='SZ',TAI='TW',TAN='TZ',TCS='GE AM AZ RU',THA='TH',TKM='TM',TUA='PF',TUB='PF',TUR='TR',TVL='ZA',TZK='TJ',UGA='UG',URU='UY',UZB='UZ',VEN='VE',VIE='VN',WHM='IN PK NP',WIN='MQ DM LC VC GD BB',ZAI='CD')
bad=re.compile(r'cultiv|garden|jardin|jard[ií]n|planted|greenhouse|glasshouse|nursery|seed ?bank|ex ?situ|arboret|hort\b|hortus|invern|vivero|conservatory|shadehouse|grown from|in culture|campus|botanic',re.I)
def spec(n):
    r=SP.get(n) or {}; out=[]
    for q in r.get('rec') or []:
        t=' '.join(str(q.get(k) or '') for k in ('locality','habitat','occurrenceRemarks','fieldNotes','establishmentMeans','degreeOfEstablishment'))
        if bad.search(t): continue
        for a in N[n]['nat']:
            c=a[4]
            if c in US or c in('NSW','QLD','SOA','TAS','VIC','WAU'):
                if q.get('countryCode')==('US' if c in US else 'AU') and st[c].lower() in str(q.get('stateProvince')).lower().replace('ʻ','').replace("'",''): out.append(q); break
            elif q.get('countryCode') in C.get(c,'').split(): out.append(q); break
    return out
os.makedirs('release/data',exist_ok=True); rows=[]; S=collections.Counter(); sets=collections.defaultdict(set)
for n,v in sorted(N.items()):
    i=TW.get(n,[[None]*4])[0]; z=ZA.get(n); q=spec(n); yr=sorted({x['year'] for x in q}); m=M.get(n,[None])[0]; b=B.get(n,{}).get('class'); al=m==b=='ALIVE' and n!='Aloe bakeri'
    if al: sets['photo'].add(n)
    if i[0]: sets['iucn_has'].add(n)
    if i[0] in('Critically Endangered','Endangered','Least Concern'): sets['iucn_not'].add(n)
    if i[0] in('Endangered','Least Concern'): sets['iucn_en_lc'].add(n)
    if i[0]=='Data Deficient': sets['iucn_dd'].add(n)
    if z and z!='none': sets['za'].add(n)
    if z and z.startswith('Data Deficient'): sets['za_dd'].add(n)
    if yr: sets['spec'].add(n)
    rows.append([n,v['auth'],v['fam'],'; '.join(x[0] for x in v['nat']),v['id'],v['ipni'],m or '',b or '','https://www.inaturalist.org/observations/%s'%BEST[n][0] if al else '',BEST[n][1][:4] if al else '',i[0] or '',i[3] or '',z if z and z!='none' else '',len(q) or '',yr[-1] if yr else '',SM.get(n,''),SB.get(n,{}).get('class',''),]+(photo(n) if al else ['']*5))
H=['species','authors','family','native_places_all_marked_extinct_by_Kew','WCVP_id','IPNI_id','photo_class_reader_1','photo_class_reader_2','photo_record','photo_year','IUCN_category_July_2026','IUCN_page','South_African_red_list_as_shown_on_iNaturalist','wild_specimens_1990_on_in_native_country_GBIF','newest_such_specimen','specimen_label_reader_1','specimen_label_reader_2','photo_records','photographers','first_photo_year','last_photo_year','people_agreeing_on_the_name_of_the_linked_record']
w=csv.writer(open('release/data/kew_extinct_848_checked.csv','w',encoding='utf-8-sig',newline='')); w.writerow(H); w.writerows(rows)
sets['lead']={n for n in SM if SM[n]==SB[n]['class']=='WILD'}; P=sets['photo']; print('lead',len(sets['lead']),'photo+lead',len(P|sets['lead']),'photo,lead or IUCN not extinct',len(P|sets['lead']|sets['iucn_not'])); print(len(N),{k:len(v) for k,v in sets.items()}); print('photo & spec',len(P&sets['spec']),'photo or spec',len(P|sets['spec']),'photo & iucn_not',len(P&sets['iucn_not']),'any of photo/iucn_not/spec',len(P|sets['iucn_not']|sets['spec']),'plus DD',len(P|sets['iucn_not']|sets['spec']|sets['za_dd']|sets['iucn_dd']))
json.dump({k:sorted(v) for k,v in sets.items()},open('check/sets.json','w',encoding='utf8'),ensure_ascii=False)
if '-v' in sys.argv:
    for n in sorted(sets['spec']): q=spec(n); print(n,'|',len(q),sorted({x['year'] for x in q})[-3:],'|',q[0].get('countryCode'),q[0].get('stateProvince'),'|',(q[0].get('locality') or '')[:70],'|',(q[0].get('identifiedBy') or '')[:25],'| photo' if n in P else '',TW.get(n,[['']])[0][0],ZA.get(n,''))
