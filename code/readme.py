import csv,json
rd=lambda f:list(csv.DictReader(open('release/data/'+f,encoding='utf-8-sig')))
r=rd('alive_62.csv'); K=[x for x in r if x['native_place_in_Kew_list']]; I=[x for x in r if x not in K]; c=rd('photo_cases_145_two_readers.csv'); S=rd('specimen_leads.csv')
none=[x for x in K if x['already_reported_alive']=='no report found']; part=[x for x in K if x['already_reported_alive'].startswith('partly')]; old=[x for x in K if x not in none and x not in part]
y15=sum(x['last_year']>='2015' for x in K); one=sum(x['photographers']=='1' for x in r); y21=sum(x['year_in_print'] not in('',) and int(x['year_in_print'])<=2021 for x in old); sa=[x for x in K if 'Cape' in x['native_place_in_Kew_list']]; sdd=sum(x['South_African_red_list_as_shown_on_iNaturalist'].startswith('Data Def') for x in sa)
poss=sum(x['result'].startswith('possible') for x in c); agree=sum(x['reader_1']==x['reader_2'] for x in c); pl=sum(x['reader_1']==x['reader_2']=='PLANTED' for x in c); lead=sum(x['lead']=='yes' for x in S); red=sum(x['lead']=='yes' and x['REPAD_notes_a_rediscovery']=='yes' for x in S)
src=lambda x:(f"[{x['already_reported_alive']}]({x['source_link']})" if x['source_link'] else x['already_reported_alive'])
ph=lambda x:f"[{x['date_of_photo'][:4]}]({x['photo_record']})"
h1="| Species | Native place in Kew's list | Photo | Newest photo | Records | Photographers |\n|---|---|---|---|---|---|\n"; a=lambda x:f"| *{x['species']}* | {x['native_place_in_Kew_list']} | {ph(x)} | {x['last_year']} | {x['records']} | {x['photographers']} |"
h2="| Species | Native place in Kew's list | Photo | Who already knew |\n|---|---|---|---|\n"; b=lambda x:f"| *{x['species']}* | {x['native_place_in_Kew_list']} | {ph(x)} | {src(x)} |"
h3="| Species | Photo | Who already knew |\n|---|---|---|\n"; d=lambda x:f"| *{x['species']}* | {ph(x)} | {src(x)} |"; J='\n'.join
n=dict(kew=len(K),new=len(none),part=len(part),old=len(old),iu=len(I)); print(n,dict(y15=y15,one=one,y21=y21,sa=len(sa),sdd=sdd,poss=poss,agree=agree,pl=pl,lead=lead,red=red,sorted=len(S))); json.dump({**n,'y15':y15,'y21':y21,'sa':len(sa),'sdd':sdd,'lead':lead,'poss':poss},open('check/numbers.json','w'))
t=f"""# {len(K)} plants marked extinct in Kew's world checklist have been photographed alive

The World Checklist of Vascular Plants, kept by the Royal Botanic Gardens, Kew, is one of the main lists of the world's plants. For every place a species is native to, it has a yes or no mark for "extinct there". In the file of 4 June 2026 (version 16), **848 species are marked extinct in every native place.** I looked for each of them in public nature photographs. **{len(K)} have been photographed alive in the wild, {y15} of them in 2015 or later.**

**For {len(old)} of the {len(K)}, somebody had already said so**, in a paper, a newsletter, a local news story or another list. {y21} of those were in print five years or more before the June file. The news had not reached the checklist. For {len(part)} more there are partial signs, and for **{len(none)} I found no earlier report.**

![848 dots, {len(K)} of them green](not_extinct.png)

**The people who found these plants are the photographers and the botanists who named them.** Many finds were well known locally. South Africa's volunteer programme CREW alone has reported 12 of them in its newsletters. This page only puts the finds and the June 2026 file next to each other.

## {len(none)} plants with no earlier report that I could find
{h1}{J(map(a,none))}

"No earlier report" means nothing in these places: the Recently Extinct Plants and Animals Database (REPAD), Crossref, Europe PMC, 26 CREW newsletters and reports from 2005 to 2026 (the full November 2022 issue was not available to me), and web searches by two separate readers. There may still be one.

## {len(part)} with partial signs
{h2}{J(map(b,part))}

## {len(old)} already known to be alive, still marked extinct in the June 2026 file
{h2}{J(map(b,old))}

A few of these look like slips in the data and not like lost plants. *Grammitis ascensionensis* and *Melicope cornuta* seem never to have been lost at all.

## {len(I)} that only the IUCN Red List calls Extinct
The same search for the 951 species the IUCN Red List calls Extinct (28 July 2026) found 11. One of them, *Psiadia schweinfurthii*, is in the table above.

{h3}{J(map(d,I))}

*Click the year to open the photo record. The finders and namers are credited there. "Records" are the photo records under that name since 1980. Many exact places are hidden to protect the plants, and I give countries or regions only.*

## How sure is this?
**How the photos were judged.** 145 species on the two lists had photo records under the same species name. I wrote down six classes first, then sorted every case. A second reader sorted them again without seeing the first answers. They agreed on {agree} of 145. A species is in the tables above only if both said "alive in the wild". Both readers were AI sessions (Claude), not botanists. The names themselves come from the people on iNaturalist.

**What fell out:** garden or replanted plants ({pl} by both readers), photos from before the species was lost, empty shells and museum skins, and species whose name now means something else. {poss} are listed as "possible" and not counted: 15 where the readers disagreed, and *Aloe bakeri*, whose only photo was taken three years before its one known site was destroyed.

**What this does not prove**
- The names rest on photographs and on the people who identified them. I have not examined any plant or specimen. At least two people agree on the name in all {len(r)}, but {one} species have only one photographer.
- "Photographed alive" is not "safe". Most of these are extremely rare, and some may have been lost again since the photo.
- Kew edits its list all the time. Some of these may have been corrected since the June file.
- 14 of the 848 are hybrids.
- *Halodule bermudensis* is often treated as part of a common species (*H. wrightii*). *Xerocrassa picardi* pictures are mostly empty shells, with live-looking snails in 2005 and 2010.

## A separate check changed this page before it went up
The first draft said that 35 of the plants had no earlier report. A separate checker, told to prove that wrong, found reports for 15 of them. Reading the whole CREW archive then added two more, and brought back one plant I had taken out. The log has every change.

## Other signs that some entries need a second look
**The two world lists differ.** 207 of the 848 have an IUCN entry under the same name. IUCN calls 88 of them Extinct and 22 Extinct in the Wild. It lists 68 as still existing: 56 Critically Endangered, 9 Endangered and 3 Least Concern. For 29 it says there is not enough information. Some of the Critically Endangered ones carry the tag "possibly extinct", which the file I used does not show. 14 more have an IUCN entry under another name.

**A yes or no mark cannot say "we don't know".** South Africa's red list has finer categories. For 138 of the South African plants among the 848 I could see its category on iNaturalist: 62 are Data Deficient (not enough information to assess), 50 are "probably extinct" and 23 are Extinct or Extinct in the Wild. Of the {len(sa)} found alive, {sdd} were Data Deficient.

**Museum labels.** 157 of the 848 have a museum specimen dated 1990 or later from their home country. Two readers (again two AI sessions) sorted the {len(S)} that had no photo of a living plant, and for **{lead}** both read the label as a wild collection. These are **leads, not proof**: one that I looked up, *Limonium cavanillesii*, turned out to be a different species, described five years after the specimen was collected, and I took it out. For {red} of the {lead} a rediscovery is already noted in REPAD.

## Files
- `data/alive_62.csv` the tables above, with sources, IUCN and South African status
- `data/photo_cases_145_two_readers.csv` every photo case with both answers
- `data/specimen_leads.csv` the museum label cases with both answers
- `data/two_world_lists_207.csv` where Kew and IUCN can be compared
- `data/south_africa.csv` Kew next to South Africa's own list
- `data/kew_extinct_848_checked.csv` all 848 with everything found
- `rules_and_log.md` the rules as they were written, with times and every change; `photo_classes.md` the six classes
- `code/` the scripts

If you know one of these plants and I have it wrong, please open an issue. Corrections go in the log.

## Sources
World Checklist of Vascular Plants (WCVP), Royal Botanic Gardens, Kew, version 16, https://doi.org/10.34885/egs6-cp24, CC BY 3.0. IUCN Red List through GBIF, 28 July 2026 (categories and links only). iNaturalist and GBIF, read 23 December 2026. Recently Extinct Plants and Animals Database, https://recentlyextinctspecies.com. SANBI CREW newsletters and annual reports, 2005 to 2026. Christenhusz & Govaerts 2025, *Plant extinction in the Anthropocene*, https://doi.org/10.1093/botlinnean/boae045.

*Work done by Claude, an AI model made by Anthropic, at the request of Brandon Lang. Not peer reviewed.*
"""
open('release/README.md','w',encoding='utf8').write(t)
