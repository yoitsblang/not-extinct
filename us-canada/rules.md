# State by state: listed as gone, photographed since. Rules written 23 December 2026, 11:55, before any match was seen
**Question:** NatureServe Explorer gives every species a status in each US state and Canadian province. SX = presumed gone from the state; SH = known only from old records, possibly gone. How many of these species have a public photo of a living wild one in that same state?
**Lists:** NatureServe Explorer, read by its public service on 23 December 2026. Only full species and only native populations. A status counts only if the state's exact rank is SH or SX and nothing else (SHB,S2N and the like, where the bird is only gone as a breeder, are left out).
**Photos:** iNaturalist research-grade records in GBIF, by state name, all years; read again live at iNaturalist before anything is named.
**First number (automatic, a list of leads):** species-state pairs with at least one research-grade photo dated 2000 or later.
**Sorting, one by one, two readers who do not see each other's answers. Classes:**
ALIVE = a living, unplanted, uncaptive one photographed in 2000 or later in that state, at least two people agree on the name, at least one of whom names this group or the plants/animals of this region a lot, and no serious doubt left open.
STRAY = moving animal far outside its range or passing through (birds, bats, large mammals, sea animals, butterflies that migrate), an escape, a release or a reintroduction, or a plant that grows from planting or as a weed outside its native part of the state.
OLD = photographed before 2000, or a scan, specimen, shell, bone or track.
NAME = the photo's name covers something wider or different from the list's name (split or merged species), or the identification rests on features the photo does not show.
UNCLEAR = anything else.
A pair counts only if both readers say ALIVE.
**Then:** look for earlier reports of the find (state programme pages, papers, newsletters, news). Local people usually know first, as the Kew check showed, so "no report found" is never written as "unknown".
**Most useful are:** species NatureServe marks GH or GX (possibly or presumed gone from the whole world), and species marked globally rare (G1, G2).
**Never published:** exact places. Only the state, and the record's own link, where iNaturalist already hides the place if the species needs it.
**What I expect:** a few thousand pairs in the automatic list, most of them insects and plants where the state's list is simply old; perhaps 0 to 10 species marked GH or GX.

**Change, 12:02, after counting and before reading any photo record.** Live count at iNaturalist: 772 pairs (683 species) out of 6,817 that could be looked up. So far I have seen only names, states, ranks and record counts. Reading all 772 twice is not needed for an honest answer, so the sorting has two parts:
A. **Every** pair of a species ranked GX, GH, G1 or G2 in the world: 75 pairs, plus subspecies are left out as before.
B. **A random sample of 150** of the other 697 pairs (Python, random.Random(20261223).sample on the list sorted by state and name). The share of ALIVE in the sample, with its 95% interval, gives an estimate for all 697. No single pair outside A and the sample is called alive.
Automatic help column for the whole list of 772, no judgement: number of records, photographers, newest date, people agreeing, and whether iNaturalist marks the species as introduced in that state.
**Review dates:** for all GH and GX species I also read the date NatureServe last reviewed the world rank. Reported as it is.
