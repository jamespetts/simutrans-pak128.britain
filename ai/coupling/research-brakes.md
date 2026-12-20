---
status: draft
verified: none
---
# Research: British continuous braking systems

**Covers**: which continuous braking systems British railways used and when, which systems can work
together in one train, how freight vehicles are classified as fitted, piped or unfitted, and which
system each rail vehicle family in `New/trains/`, `New/narrowgauge/`, `New/london-underground/`,
`New/trams/` and `New/maglev/` should be assigned to. Written to support per-face braking categories
in addition to the list-based constraints in [coupling constraints](../objects/coupling-constraints.md).
Pakset facts (introduction and retirement dates, `brake_force`, file names) are taken from the
inventory `ai/temp/rail-inventory.csv` unless stated otherwise.

## Scope and method

- Every external claim below was read in the cited page or document, not taken from a search
  result. Wikipedia is used only as a pointer and is never the only source for a claim. Two
  items are marked "as reported": their source, a parliamentary paper of 1877, could not be opened
  here, and they rest on the quoted text as returned by a research subagent.
- A continuous brake is a brake that the driver or the guard can apply on every vehicle of a train
  from one control. An automatic continuous brake applies by itself on both parts of the train if
  the train divides or a hose connection parts.
- The Regulation of Railways Act 1889, section 1, empowered the Board of Trade to order a railway
  company "to provide for and use on all their trains carrying passengers continuous brakes" that
  are "instantaneous in action", "self-applying in the event of any failure in the continuity of its
  action" and "capable of being applied to every vehicle of the train, whether carrying passengers
  or not". It applied to passenger trains, not to freight trains.
  [LITERATURE:https://www.legislation.gov.uk/ukpga/Vict/52-53/57/section/1/enacted]
- A claim marked `[UNVERIFIED]` is the author's inference from the sources cited next to it.
- "Not established" means no source was found that states the fact.

## 1. The systems

| System | How it acts | British users and dates established here | Source |
|---|---|---|---|
| Automatic vacuum brake | The train pipe is held at a partial vacuum, which keeps the brake off. Admitting air to the train pipe applies the brake, because a ball valve or sliding band keeps the vacuum on the other side of the piston. "In case of a break-away the train pipe is opened to atmosphere and the brake is applied automatically with full force on both parts of the train." | Most British railways from the 1880s to the 1960s; see section 2. Standard working vacuum on British Railways 21 inches of mercury. | British Railways Board, *The Automatic Vacuum Brake* (January 1967), pp. 3-5 [LITERATURE:http://www.barrowmoremrg.co.uk/BRBDocuments/Instructions/BRB_Automatic_Vacumm_Brakes_1967_web.pdf]; *Railway Wonders of the World*, "The Vacuum Automatic Brake" [LITERATURE:https://railwaywondersoftheworld.com/vacuum-brake.html] |
| Simple (non-automatic) vacuum brake, Smith pattern | "To apply the brake, the driver opened the steam valve to an ejector and created vacuum in the train pipe, which operated the brake pistons and applied the brake blocks." Admitting air releases. "In the event of a break-loose, [it] was useless on the rear part, and only very slightly effective on the front part." | Great Northern 1875 to about 1890; Manchester, Sheffield & Lincolnshire in 1884-86; Metropolitan in 1886; London & North Western until 1890. See sections 2 and 3. | BRB (1967), p. 3 [LITERATURE:http://www.barrowmoremrg.co.uk/BRBDocuments/Instructions/BRB_Automatic_Vacumm_Brakes_1967_web.pdf]; Great Northern Railway Society, Maurice Boddy collection, part 35 [LITERATURE:https://www.gnrsociety.com/maurice-boddy-collection/part-35-vacuum-brakes/]; L. G. Warburton, *Railway Brakes*, LMS Society Monograph 7, pp. 8-9 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf]; Board of Trade, Carlisle accident report, 21 April 1890 [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_CarlisleNov1890.pdf] |
| Westinghouse automatic air brake (one train pipe, triple valve) | Compressed air in the train pipe keeps the brake off; a fall in train-pipe pressure moves the triple valve on each vehicle, which admits air from that vehicle's reservoir to its brake cylinder. A breakaway vents the train pipe and applies the brake throughout. | London, Brighton & South Coast; Great Eastern; North Eastern; London, Chatham & Dover; London, Tilbury & Southend; Mersey Railway; Stratford & Midland Junction; North British; Caledonian (part); see section 2. | *Railway Wonders of the World*, "Stopping the Train" [LITERATURE:https://railwaywondersoftheworld.com/westinghouse-brake.html]; Warburton, *Railway Brakes*, pp. 6, 10 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf] |
| British Railways two-pipe automatic air brake | The same automatic air principle with a second pipe, the main reservoir pipe. | British Railways from 1963-64 (decision); Mark 2a coaching stock from late 1967; air-braked wagons from 1964. Section 3d. | Bluebell Railway, "Air brake systems" [LITERATURE:https://www.bluebell-railway.co.uk/bluebell/cw/hra_tech/Air-brake-systems.pdf]; RCTS, *Preserved Coaching Stock of British Railways*, introduction [LITERATURE:https://features.rcts.org.uk/wp-content/uploads/CommercialBRdocintro202401.pdf]; IGG rail history pages [LITERATURE:http://igg.org.uk/rail/4-rstock/04arstock6.htm] |
| Electro-pneumatic brake | Electric train wires operate the brake valves on each vehicle; the compressed-air brake stays as the emergency or back-up system. | London Underground: "integrated into the Westinghouse system for all tube stocks built after 1929. Some of the earlier stocks were converted too so that by 1940, all tube lines had all trains with EP brakes." Southern: 4-DD units 1949, 2-EPB and 4-EPB from 1950-51. Later British Railways units from the 1970s use a three-step system with no train brake pipe. | Piers Connor, PhD thesis, University of Birmingham (2017), section 6.22, p. 111 [LITERATURE:https://etheses.bham.ac.uk/id/eprint/8415/1/Connor18PhD.pdf]; Railway Technical Website, "Electro-Pneumatic Brakes" [LITERATURE:http://www.railway-technical.com/trains/rolling-stock-index-l/train-equipment/brakes/electro-pneumatic-brakes-d.html]; Suburban Electric Railway Association history pages [LITERATURE:http://www.emus.co.uk/zone/southern/southern5.htm]; Wikipedia as pointer only [LITERATURE:https://en.wikipedia.org/wiki/Electro-pneumatic_brake_system_on_British_railway_trains] |
| Clarke & Webb chain brake | A chain runs along the train and is wound in by a friction wheel on a brake-van axle, or by a cord from the footplate for the front portion. It is not automatic. | London & North Western (into the 1880s); North London (1870s to 1891); Clark's chain brake also on the Metropolitan by 1866, the Great Northern (15 carriages in 1878), the Great Western and the Caledonian (until about 1888). | Warburton, *Railway Brakes*, pp. 3-4, 16 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf]; SteamIndex, "Braking systems" [LITERATURE:https://www.steamindex.com/locodesn/braking.htm]; *Engineering*, 1878, reprinted [LITERATURE:https://www.diagram3d.com/index.php?product_id=285&route=product%2Fproduct]; Hansard, House of Lords, 14 March 1878 [LITERATURE:https://api.parliament.uk/historic-hansard/lords/1878/mar/14/observations] |
| Systems that did not become standard | Fay & Newall screw brake (Lancashire & Yorkshire, 1856 to the 1880s); Steel & McInnes air brake (Caledonian, 1871 to the 1870s); Clark's and Barker's hydraulic brakes (trial); Eames vacuum brake (trial, 1880). No pakset vehicle needs these. | As listed. | Warburton, *Railway Brakes*, pp. 3-10 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf] |

### 1a. Simple vacuum against automatic vacuum

The two vacuum systems act in opposite directions on the same kind of pipe: the simple brake is
applied by vacuum and released by air, the automatic brake is released by vacuum and applied by air.
A vehicle of one kind cannot share a train pipe with a vehicle of the other kind and have both
brakes work. The Board of Trade stated this in 1884 for the London & North Western simple vacuum
brake and the Great Western automatic vacuum brake: "the engines of both Companies can work trains
belonging to either Company, but the engines cannot work the continuous breaks on a train made up of
carriages belonging to both Companies".
[LITERATURE:https://www.railwaysarchive.co.uk/docsummary.php?docID=6760]

### 1b. Makes of automatic vacuum brake

- The early automatic patterns were the Eames, Hardy, Sanders & Bolitho and Smith types; "the
  outcome of these different systems became the standard automatic vacuum brake", and the two
  surviving systems by 1890 were "the Westinghouse automatic air brake and the Vacuum Company's or
  Gresham's automatic vacuum brake". [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf]
- The Vacuum Brake Company "did not have manufacturing facilities itself but relied on Gresham and
  Craven as suppliers", and the two traded as associated concerns in 1931.
  [LITERATURE:https://www.gracesguide.co.uk/Vacuum_Brake_Co]
- The Great Western pattern (Armstrong and Dean, 1880) is an automatic vacuum brake with its own
  cylinder; British Railways later used "sliding band, standard on the former Great Western Railway"
  cylinders alongside its own standard cylinders on the same 21-inch train pipe.
  [LITERATURE:https://janfordsworld.blogspot.com/2019/11/origins-of-great-western-vacuum-brake.html]
  [LITERATURE:http://www.barrowmoremrg.co.uk/BRBDocuments/Instructions/BRB_Automatic_Vacumm_Brakes_1967_web.pdf]
- The Great Western worked its automatic vacuum brake at 25 inches of mercury, against 21 inches
  elsewhere. [LITERATURE:https://janfordsworld.blogspot.com/2019/11/origins-of-great-western-vacuum-brake.html]
- The Board's 1886 survey condemned the "dangerous 'Leak-off' or two minute vacuum brake" then
  returned by the Midland and the Great Western as fulfilling the conditions.
  [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf]

**Conclusion**: the Gresham & Craven and Vacuum Brake Company equipment is one family of supplier
and patentee, not two competing systems. All automatic vacuum patterns are treated as one system
here. Whether an early "leak-off" vehicle and a ball-valve vehicle gave identical application times
is not established, and the 25-inch Great Western setting is a working difference, not a different
pipe. Both affect performance, not compatibility. `[UNVERIFIED]`

### 1c. Makes of electro-pneumatic brake

- On London Underground the electro-pneumatic brake was "integrated into the Westinghouse system",
  so the vehicles kept the automatic air brake as the back-up. [LITERATURE:https://etheses.bham.ac.uk/id/eprint/8415/1/Connor18PhD.pdf]
- On 1950s Southern units "the driver used the EP system exclusively but it was not fail-safe. If
  the electrical system failed, the driver merely had to move the brake valve to a further position
  and the same valve operated the fail-safe Westinghouse system on the train." (pointer source)
  [LITERATURE:https://en.wikipedia.org/wiki/Electro-pneumatic_brake_system_on_British_railway_trains]
- On 1970s units "the need for a brake pipe and triple-valves was dispensed with. Instead a single
  air pipe, now called the main reservoir pipe runs the length of the train." (pointer source)
  [LITERATURE:https://en.wikipedia.org/wiki/Electro-pneumatic_brake_system_on_British_railway_trains]
- The general engineering description is that "the e-p brake operates as the service brake while
  the air brake is retained for emergency use". [LITERATURE:http://www.railway-technical.com/trains/rolling-stock-index-l/train-equipment/brakes/electro-pneumatic-brakes-d.html]

**Conclusion**: an electro-pneumatic vehicle needs its neighbour to carry the electric train wires. A
1970s vehicle has no train pipe, so a neighbour without the wires could not brake it at all; an
earlier vehicle would fall back on its air brake. The safest single rule is therefore that an
electro-pneumatic face requires an electro-pneumatic neighbour. `[UNVERIFIED]`

## 2. Company, system and date

| Company | Passenger stock | Freight stock | Locomotives | Source |
|---|---|---|---|---|
| London & North Western | Clarke & Webb chain brake into the 1880s; simple vacuum from 1881-84; automatic vacuum by August 1889, with the changeover still in progress in March 1890. Section 3a. | Not established. | Engines worked chain-braked trains by a cord from the footplate; a 1886 accident was attributed to "the breakage of a stalk on the ejector of the vacuum brake". | Hansard, House of Lords, 18 July 1881 [LITERATURE:https://hansard.parliament.uk/lords/1881-07-18/debates/27410941-2eaa-4792-96c3-7dfe08c249f3/Railways%E2%80%94ContinuousBrakes]; Board of Trade 1884-90 [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_LiverpoolLimeSt1884.pdf] [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_CarlisleNov1890.pdf]; Warburton, pp. 3, 8 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf] |
| North London | Clarke & Webb chain brake from 1873-74; "by order of the Board of Trade it was displaced in 1891 by the automatic vacuum". | Not established. | "It was not fitted to goods engines until 1905." | Michael Robbins, *The North London Railway*, as quoted by SteamIndex [LITERATURE:https://www.steamindex.com/locodesn/braking.htm]; Grace's Guide, citing *The Times* of 19 February 1892 [LITERATURE:https://www.gracesguide.co.uk/Clarke_and_Webb] |
| Midland | Automatic vacuum. The Sanders & Bolitho automatic pattern was "first used in 1877". | Not established. | 175 passenger engines and tenders with "an automatic steam brake working in conjunction with the vacuum brake on the train" by 1886. Westinghouse automatic air was tried at Newark in 1875 and not adopted. | Warburton, pp. 5-9, 11 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf] |
| Lancashire & Yorkshire | Fay & Newall screw brake from 1856; in December 1885 the company had "998 vehicles fitted with automatic, and 1,488 fitted with non-automatic brakes"; automatic vacuum later. Dates not established. | Not established. | Not established. | Hansard, House of Commons, 14 September 1886 [LITERATURE:https://api.parliament.uk/historic-hansard/commons/1886/sep/14/railways-accident-on-the-lancashire-and]; Warburton, pp. 3, 6, 11 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf] |
| Great Northern | Simple vacuum from 1875; automatic vacuum from 1884. Section 3b. | Not established. | Simple vacuum from 4 May 1875; by 1879 "the majority of passenger engines had been fitted"; automatic vacuum from 1884, existing engines from mid-1887 to 1895. | GNR Society, Boddy collection, parts 35 and 40 [LITERATURE:https://www.gnrsociety.com/maurice-boddy-collection/part-35-vacuum-brakes/] [LITERATURE:https://www.gnrsociety.com/maurice-boddy-collection/part-40-gnr-locomotive-history/gnr-vacuum-brakes/]; Hansard, House of Lords, 14 March 1878 [LITERATURE:https://api.parliament.uk/historic-hansard/lords/1878/mar/14/observations] |
| Great Western | Sanders vacuum tried in 1876; then an automatic vacuum brake of the company's own design from 1880-83. | Not established. | Steam brake on the engine, applied in proportion to the vacuum brake on the train; crosshead-driven vacuum pump. | Great Western Railway, *Instructions for Working the Continuous Automatic Vacuum Brake*, February 1883 [LITERATURE:https://www.gwr.org.uk/notes/Instructions-for-Working-the-Continuous-Automatic-Vacuum-Brake-Feb1883.pdf]; Jan Ford [LITERATURE:https://janfordsworld.blogspot.com/2019/11/origins-of-great-western-vacuum-brake.html] |
| London & South Western | Smith's automatic vacuum brake: 65 engines, 241 coaches and 61 vans by 1882. | Not established. | As stated. | *The Engineer*, 27 April 1883 (OCR copy) [LITERATURE:https://repozytorium.biblos.pk.edu.pl/redo/resources/35854/file/scans/OCR_rezultaty/300000015954_A_v1_200dpi_q60.pdf] |
| London, Brighton & South Coast | Westinghouse automatic air brake: in July 1881 the company was "successfully employing efficient continuous brakes—the Westinghouse—throughout their system". Section 3c. | Not established. | Not established. | Hansard, House of Lords, 18 July 1881 [LITERATURE:https://api.parliament.uk/historic-hansard/lords/1881/jul/18/observations-question]; Basilica Fields [LITERATURE:https://basilicafields.wordpress.com/2010/12/19/lbscr-carriages/] |
| London, Chatham & Dover; South Eastern; South Eastern & Chatham | London, Chatham & Dover: Westinghouse automatic air brake, with only six engines and 31 carriages fulfilling the Board's conditions at the end of 1880. South Eastern: vacuum by 1883 (type not stated); a train of five coaches and a brake van was "fitted with automatic vacuum brake" in December 1898. Whether both systems ran on the South Eastern & Chatham after 1899 is not established. | Not established. | Not established. | Hansard, House of Lords, 18 July 1881 [LITERATURE:https://api.parliament.uk/historic-hansard/lords/1881/jul/18/observations-question]; Board of Trade, Appledore, 16 January 1899 [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_Appledore1898.pdf]; *Railway Wonders of the World* [LITERATURE:https://railwaywondersoftheworld.com/westinghouse-brake.html] |
| Great Eastern | Westinghouse automatic air brake: "the Traffic Committee finally resolved in January 1882 to adopt the Westinghouse system for all its carriage stock". Some carriages were dual fitted from 1892. | Not established. | Not established. | Great Eastern Railway Society [LITERATURE:https://www.gersociety.org.uk/rolling-stock/carriages/developments] |
| North Eastern | Westinghouse automatic air brake: "The North-Eastern Company had decided on the immediate adoption of the Westinghouse brake" by March 1878. In 1875 the company had Smith's vacuum brake on an engine and tender. | Not established. | Not established. | Hansard, House of Lords, 14 March 1878 [LITERATURE:https://api.parliament.uk/historic-hansard/lords/1878/mar/14/observations]; Warburton, pp. 5-6 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf] |
| London, Tilbury & Southend | Westinghouse air brake. | Not established. | Westinghouse until 1934. | Warburton, p. 10 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf] |
| Manchester, Sheffield & Lincolnshire; Great Central | Smith's simple vacuum still in use in 1884-86. Later system and dates not established. | Not established. | Not established. | Warburton, p. 8 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf] |
| Caledonian | Steel & McInnes air brake from 1871, then Westinghouse; "some stock fitted with both vacuum and air brakes". | Not established. | 150 engines equipped with vacuum in 1925, 75 more in 1926, 35 more in 1927. | Warburton, pp. 3, 10 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf] |
| Glasgow & South Western | The company's locomotive history describes "the change from Westinghouse to vacuum brake". | Not established. | "From 1886 onwards all new locomotive stock was fitted for vacuum brake only, except ten which also had Westinghouse apparatus". | SteamIndex, Glasgow & South Western locomotives [LITERATURE:https://steamindex.com/locotype/gswrloco.htm]; Warburton, p. 11 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf] |
| Highland | Automatic vacuum; "some engines had vacuum & air brakes". On several trains "continuous automatic brakes are not provided" as late as September 1893. | Not established. | As stated. | Hansard, House of Commons, 4 September 1893 [LITERATURE:https://api.parliament.uk/historic-hansard/commons/1893/sep/04/passenger-vehicles-of-trains]; Warburton, p. 11 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf] |
| North British | Westinghouse air brake: in 1877 the company "authorised the fitting of the Westinghouse air brake to all its carriages". It had also tried Smith's vacuum in 1876. | Not established. | Not established. | North British Railway Study Group [LITERATURE:https://www.nbrstudygroup.co.uk/nbr/firsts.php] [LITERATURE:https://www.nbrstudygroup.co.uk/nbr/carriage_list_eight_wheel.php]; Grace's Guide [LITERATURE:https://www.gracesguide.co.uk/Vacuum_Brake_Co] |
| Great North of Scotland | Not established. A Great North of Scotland horse-box ran in 1892 in a North Eastern Westinghouse-fitted express among the vehicles "with through pipes". | Not established. | Not established. | Board of Trade, Manor House, 1892 [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_ManorHouse1892.pdf] |
| Metropolitan Railway | Smith's vacuum brake in 1886 (twelve overruns "through failure of the Smith's vacuum brake"); in December 1898 "The trains are fitted with the automatic vacuum brake"; Clark's chain brake was "working on NLR and Metropolitan Railway by 1866". The company's electric stock used the Westinghouse automatic air brake, with some vacuum-braked units kept for a while. | Not established. | Vacuum. | Warburton, pp. 8, 16 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf]; *The Engineer*, 9 December 1898, reprinted [LITERATURE:https://www.bluebell-railway.co.uk/bluebell/bash/engineer.html]; *Railway Wonders of the World* [LITERATURE:https://railwaywondersoftheworld.com/vacuum-brake.html]; Connor, p. 111 [LITERATURE:https://etheses.bham.ac.uk/id/eprint/8415/1/Connor18PhD.pdf] |
| District Railway | The Westinghouse brake "is still (1885) employed exclusively on the Metropolitan District Railway"; a Westinghouse electro-pneumatic trial train was documented in January 1928. | Not applicable. | Westinghouse. | *Encyclopaedia Britannica*, 9th edition, "Railway" article, part 40 [LITERATURE:https://www.1902encyclopedia.com/R/RAI/railway-40.html]; London Transport Museum, item 1997/8999 [LITERATURE:https://www.ltmuseum.co.uk/collections/collections-online/technical-documents/item/1997-8999] |
| London, Midland & Scottish | Automatic vacuum standard "throughout almost the whole of the Western and Midland Divisions except the LT&SR section" (1928). 2,598 coaching vehicles were dual fitted, of which only 65 were needed; removal of the Westinghouse brake from 2,533 was called for, and in July 1939 removal of Westinghouse through pipes from 1,711 vehicles. | Not established. | 254 coaches and 72 locomotives of the Tilbury section converted to vacuum in 1934. | Warburton, pp. 10-12 and the quoted 1928 *Railway Year Book* [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf] |
| London & North Eastern | "In 1928, the LNER decided to standardise on the vacuum brake", on inherited Westinghouse stock of the Great Eastern, North Eastern and North British sections. North British stock was "converted to vacuum only by the LNER c1930s". The LNER dual-fitted some inherited locomotives: "new stock was fitted with the vacuum brake, and some locomotives, both new and old, were dual fitted, so that they could operate with coaches of both types"; ex-GER F-4 and F-5 2-4-2Ts retained Westinghouse pumps in LNER service (1939), with five F-5s later altered to vacuum only. | Not established. | The Class A1 locomotives with Westinghouse brakes "were converted to vacuum brakes between 1933 and 1935". | Gresley Society [LITERATURE:https://gresley.org/locomotive/class-a1-pacific-2580-shotover/]; North British Railway Study Group [LITERATURE:https://www.nbrstudygroup.co.uk/nbr/carriage_list_eight_wheel.php]; Warburton, p. 10 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf]; W. Wilson, "What were the investment dilemmas of the LNER in the inter-war years..." (2020) [LITERATURE:https://rchs.org.uk/wp-content/uploads/2021/03/FINAL-Wilson-LNER_2.pdf]; Great Eastern Railway Society, M15/M15R [LITERATURE:https://gersociety.org.uk/locomotives/t-w-worsdell/m15-m15r] |
| Southern | Steam-hauled stock: automatic vacuum (the 1926 Maunsell stock has "vacuum cylinders and vacuum reservoirs"). Electric multiple units: Westinghouse air brake, electro-pneumatic from 1949-51. Section 3c. | Not established. | Not established. | SRG Phoenix coach notes [LITERATURE:https://srg.org.uk/phoenix/maunsell.html]; Wikipedia as pointer only [LITERATURE:https://en.wikipedia.org/wiki/Electro-pneumatic_brake_system_on_British_railway_trains] |
| British Railways | Inherited vacuum; air brake standard for new stock from 1964. Section 3d. | Section 5. | New locomotives dual fitted under the 1964 decision (date reported, not confirmed). | BRB (1967), p. 1 [LITERATURE:http://www.barrowmoremrg.co.uk/BRBDocuments/Instructions/BRB_Automatic_Vacumm_Brakes_1967_web.pdf] |

## 3. Specific dates

### 3a. London & North Western and North London: chain brake and vacuum

| Question | Answer | Source |
|---|---|---|
| Year the London & North Western introduced the Clarke & Webb chain brake | Not established as a year of first service fitting. The company's return to a parliamentary paper of 1877 states, as reported, that "the company purchased the right to use [Clarke's brake] on the 9th December 1870". A secondary history says chain brakes were "utilised from 1859 until the late 1880s". | LNWR return, 1877, as reported [LITERATURE:https://archive.org/details/continuousrailwa00grea]; Warburton, p. 3 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf]; SteamIndex, F. W. Webb [LITERATURE:https://steamindex.com/people/webb.htm] |
| Extent by the late 1870s | "At the end of the past year [1877] upwards of 2500 vehicles which had either been fitted with the brake, or with chains for the transmission of the brake power." | *Engineering*, 1878 [LITERATURE:https://www.diagram3d.com/index.php?product_id=285&route=product%2Fproduct] |
| Status in 1879 and 1881 | The company was "still using a brake known as Clark and Webb's chain brake" in 1879; in July 1881 it "had given up the chain brake, and, like the other Companies, were going to adopt the simple vacuum brake". | Hansard, House of Lords, 31 July 1879 [LITERATURE:https://api.parliament.uk/historic-hansard/lords/1879/jul/31/questions-observations]; Hansard, House of Lords, 18 July 1881 [LITERATURE:https://hansard.parliament.uk/lords/1881-07-18/debates/27410941-2eaa-4792-96c3-7dfe08c249f3/Railways%E2%80%94ContinuousBrakes] |
| Chain brake still in traffic in 1884 | On 3 July 1884 the 7.20 a.m. Manchester to Liverpool train had "the four last coaches and the break-van ... fitted with Clarke and Webb's patent chain break, which was controlled by the guard and from the engine". The report does not say how the three leading coaches were braked. | Board of Trade, Liverpool Lime Street, 31 July 1884 [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_LiverpoolLimeSt1884.pdf] |
| Simple vacuum brake in use | 1884: "The London and North-Western Railway Company use the simple vacuum on a few of their trains". 1889: a collision was caused by "the continuous simple vacuum-brake failing to act". 1890: "the simple vacuum-brake with automatic arrangement in the vans" was "the last brake the Company tried". | Board of Trade, Chester, 1884 [LITERATURE:https://www.railwaysarchive.co.uk/docsummary.php?docID=6760]; Board of Trade, Holyhead, 1889 [LITERATURE:https://www.railwaysarchive.co.uk/docsummary.php?docID=7015]; Board of Trade, Carlisle, 1890 [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_CarlisleNov1890.pdf] |
| Automatic vacuum brake adopted | 3 August 1889: a driver "believed that the train was fitted with the simple vacuum ... whereas the train was fitted with the automatic vacuum brake". March 1890: "They have now, and for some time past adopted the automatic vacuum-brake", with vehicles carrying a five-way cock to work either brake during the change. | Board of Trade, Llandudno Junction, 1889 [LITERATURE:https://www.railwaysarchive.co.uk/docsummary.php?docID=7042]; Board of Trade, Carlisle, 1890 [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_CarlisleNov1890.pdf] |
| Last chain-braked vehicles | Not established. The latest evidence found is the train of July 1884. | As above. |
| Conflicting secondary dates | One secondary source gives 1883 for the simple and 1887 for the automatic vacuum brake; the accident reports do not support 1887 as general adoption. | SteamIndex [LITERATURE:https://steamindex.com/locotype/lnwr2.htm] |
| North London: chain brake | Adopted 1873 ("the first railway to have continuous brakes in everyday use (1855)"); the company's 1877 return gives February 1874 as the date of decision (reported). | Robbins, as quoted by SteamIndex [LITERATURE:https://www.steamindex.com/locodesn/braking.htm]; NLR return, 1877, as reported [LITERATURE:https://archive.org/details/continuousrailwa00grea] |
| North London: vacuum | "Displaced in 1891 by the automatic vacuum"; the company had installed the vacuum brake by February 1892 and hoped it would be as reliable as the chain brake. | Robbins, as quoted by SteamIndex [LITERATURE:https://www.steamindex.com/locodesn/braking.htm]; Grace's Guide, citing *The Times* of 19 February 1892 [LITERATURE:https://www.gracesguide.co.uk/Clarke_and_Webb] |

### 3b. Great Northern: Smith's simple vacuum brake

| Question | Answer | Source |
|---|---|---|
| Introduction of the simple vacuum brake | 1875. Stirling 7 ft single No. 55 was fitted on 4 May 1875 for the Newark trials; nine suburban tank engines were fitted later in 1875; fitting continued through 1876-83. | GNR Society, Boddy collection, part 35 [LITERATURE:https://www.gnrsociety.com/maurice-boddy-collection/part-35-vacuum-brakes/] |
| How it acted | "Operated by the driver wishing to stop creating a vacuum to the train pipe which applied the engine and carriage brakes. It was a 'fail unsafe' system, because if the train became divided the brakes could not be applied." | As above. |
| Extent | March 1878: "87 engines fitted with the vacuum brake and 476 carriages, two engines and 15 carriages fitted with the Westinghouse brake, and 15 carriages fitted with Clark's chain brake". 1882: "406 engines and 1455 coaches, besides other vehicles, are fitted with the vacuum brake". | Hansard, House of Lords, 14 March 1878 [LITERATURE:https://api.parliament.uk/historic-hansard/lords/1878/mar/14/observations]; *The Engineer*, 27 April 1883 (OCR copy) [LITERATURE:https://repozytorium.biblos.pk.edu.pl/redo/resources/35854/file/scans/OCR_rezultaty/300000015954_A_v1_200dpi_q60.pdf] |
| Latest train found with the simple vacuum brake | 14 February 1887: the 9 a.m. express from King's Cross, "fitted with the simple vacuum brake". A slip carriage became detached and ran into the rear van. | Board of Trade, Werrington, 19 March 1887 [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_Werrington1887.pdf] |
| Introduction of the automatic vacuum brake | "The system was introduced on the GNR in 1884 (according to the Repairs Volumes) on 2-4-0 No. 51 (ex-works 30/8/1884) presumably for trial purposes." New passenger engines from 1885 had it; "from mid-1887 the system was fitted as soon as practical to existing passenger engines, then existing goods engines." | GNR Society, Boddy collection, part 35 [LITERATURE:https://www.gnrsociety.com/maurice-boddy-collection/part-35-vacuum-brakes/] |
| Last simple-vacuum fittings | New engines continued to be built with the simple brake until 1885-87; converted engines are recorded into 1895. | GNR Society, Boddy collection, parts 35 and 40 [LITERATURE:https://www.gnrsociety.com/maurice-boddy-collection/part-40-gnr-locomotive-history/gnr-vacuum-brakes/] |
| How the changeover was done on carriages | Not established. The sources describe locomotives only. | As above. |

### 3c. London, Brighton & South Coast and the Southern

| Question | Answer | Source |
|---|---|---|
| Adoption of the Westinghouse automatic air brake | 1875: "In 1875, Stroudley persuaded the Board to release funds to convert to the automatic Westinghouse brake." The 1875 Newark trials record the company's train as having a "Westinghouse vacuum brake", so the two accounts differ on what was fitted in 1875. | Basilica Fields (Simon Turner) [LITERATURE:https://basilicafields.wordpress.com/2010/12/19/lbscr-carriages/]; Warburton, p. 5 [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf] |
| Extent on the company's carriages | "Braking initially was only available through the guard's handbrake but later on, all coaches were fitted with Westinghouse air brakes." | Hattons, manufacturer information [LITERATURE:https://www.hattons.co.uk/directory/vehicledetails/3143102/lbscr_stroudley_4_wheel] |
| Southern Railway move to vacuum | The ex-LBSCR push-pull sets, which "retained Westinghouse air brakes", "were altered to vacuum braking between November 1929 and February 1930". The company's 1926 Maunsell carriages have vacuum cylinders and reservoirs, and the Southern is described as having steam trains "all vacuum-fitted". The end of the conversion or withdrawal of the inherited Westinghouse carriages is not established. | Blood and Custard, LBSCR carriage notes [LITERATURE:https://www.bloodandcustard.com/LBSCRCW.html]; SRG Phoenix coach notes [LITERATURE:https://srg.org.uk/phoenix/maunsell.html]; *Railway Wonders of the World* [LITERATURE:https://railwaywondersoftheworld.com/vacuum-brake.html] |
| Southern Railway conversion of inherited LBSCR locomotives | Preserved ex-LBSCR A1X No. 32636 Fenchurch: "Vacuum brakes were then fitted to the locomotive in addition to the Westinghouse system" after the Southern Railway took over the Newhaven Harbour line in 1925 and absorbed it in 1927. The 1932 *Railway Year Book* gives the Central Section's brakes as "Vacuum on steam trains. Westinghouse on Isle of Wight Section. Westinghouse on all electric trains." The class-by-class extent and dates of dual fitting are not established. | Preserved British Steam Locomotives, 32636 [LITERATURE:https://preservedbritishsteamlocomotives.com/32636-lbscr-72-fenchurch-sr-b636-sr-2636-br-32636/]; Southern Railway 1932 Railway Year Book [LITERATURE:https://www.gracesguide.co.uk/Southern_Railway:_1932_Railway_Year_Book] |
| Southern electric units before 1950 | "The fleet prior to World War II used the two-pipe Westinghouse Air Brake system" (pointer source). First electro-pneumatic units: 4-DD of 1949; the first 4-EPB, No. 5001, appeared "late in 1951". | Wikipedia as pointer only [LITERATURE:https://en.wikipedia.org/wiki/Electro-pneumatic_brake_system_on_British_railway_trains]; Suburban Electric Railway Association [LITERATURE:http://www.emus.co.uk/zone/southern/southern5.htm] |

### 3d. British Railways: vacuum to air

| Question | Answer | Source |
|---|---|---|
| Position in January 1967 | "On British Railways all passenger and coaching stock, and a large proportion of freight stock, is fitted with an automatic continuous power brake, which may be operated by air or by vacuum. A few vehicles are dual brake fitted. The air brake, in various forms, is in use or is being fitted to an increasing proportion of trains, and will be the standard brake of the future. The majority of brake fitted stock, however, will for many years be vacuum braked." | BRB *Automatic Vacuum Brake* (1967), p. 1 [LITERATURE:http://www.barrowmoremrg.co.uk/BRBDocuments/Instructions/BRB_Automatic_Vacumm_Brakes_1967_web.pdf] |
| Coaching stock as built | "The universal braking system for passenger trains inherited by British Railways was by the vacuum system", continued on all Mark 1 stock and the early Mark 2 batches, "not being replaced by the air system until the appearance of the Mark IIa in late 1967." | RCTS, *Preserved Coaching Stock*, introduction [LITERATURE:https://features.rcts.org.uk/wp-content/uploads/CommercialBRdocintro202401.pdf]; Southern Electric Group [LITERATURE:https://www.sremg.org.uk/coach/brmk2.shtml] |
| Conversion of coaching stock | "From 1963 SR started to fit air brakes and electric train heating for use with continental boat train stock and the new HA (Class 71) electric locos"; "in 1966 the Southern Region commenced the fitting of carriages used on continental boat trains with air-brakes. This was soon expanded to cover the majority of the Regions allocation by 1970"; Mark 1 brake corridor composites 21263-21275 and Mark 2 first corridor coaches 13387-13406 "all had air brakes fitted during 1966-1968"; one of the latter "subsequently converted back to vacuum". | Southern Electric Group [LITERATURE:https://sremg.org.uk/proto/BRSCarriages1_5.pdf]; RCTS, amendment sheet 12 [LITERATURE:https://rcts.org.uk/wp-content/uploads/Pcsbra12.pdf] |
| Decision to adopt the air brake | Reported as: review from 1962; Technical Committee 26 June 1963 adopts the air brake for Liner Trains and merry-go-round services; Planning Committee 19 August 1964 decides new locomotives are to be dual fitted; Board 8 October 1964 adopts the air brake as standard; first scheduled air-braked passenger train 16 August 1966. Only a forum quotation of a book was found; not confirmed. | RMweb forum, quoting *Class 47: 50 Years of Locomotive History* [LITERATURE:https://www.rmweb.co.uk/topic/140601-a4-exhaust-question/page/2/] |
| Dual-fitted coaching stock | "A few vehicles are dual brake fitted" in 1967. Which vehicles were dual fitted, and when, is not established beyond the Southern conversions above. | BRB (1967), p. 1 [LITERATURE:http://www.barrowmoremrg.co.uk/BRBDocuments/Instructions/BRB_Automatic_Vacumm_Brakes_1967_web.pdf] |
| Freight wagons | "Series production of air braked vehicles for purely British use began in 1964" (the articulated "Cartic Four" and, by the same source's account, the HAA hoppers). | IGG rail history pages [LITERATURE:http://igg.org.uk/rail/4-rstock/04arstock6.htm] |
| End of vacuum-braked passenger trains | Class 121 units on Chiltern Railways were "the final ones to operate with vacuum brakes"; withdrawn 2017. | *Rail Express* [LITERATURE:https://www.railexpress.co.uk/1064/final-bubble-cars-bow-out/] |
| End of vacuum-braked freight | Not established. | None found. |
| Dual-braked locomotives | Class 73: "All 49 were dual-braked". | *Rail Magazine* [LITERATURE:https://www.railmagazine.com/trains/current-trains/built-in-the-1960s-rebuilt-for-the-21st-century] |

## 4. Compatibility

| System of vehicle A | System of vehicle B | Can both brakes work in one train? |
|---|---|---|
| Automatic vacuum | Automatic vacuum | Yes. |
| Automatic vacuum | Simple vacuum | No. Opposite action on the same kind of pipe (section 1a). |
| Automatic vacuum | Westinghouse air or two-pipe air | No. Different medium and pipe. |
| Westinghouse air | Westinghouse air | Yes. |
| Westinghouse air (one pipe) | British Railways two-pipe air | Not established. No source states that the two can work in one train. |
| Air (either kind) | Electro-pneumatic | Only if the electro-pneumatic vehicle is worked on its plain air brake. Not assumed here (section 1c). |
| Electro-pneumatic | Electro-pneumatic of the same kind | Yes; the units must be compatible in their control wires, which is a multiple-working matter outside this document. |
| Simple vacuum | Simple vacuum | Yes. |
| Chain brake | Chain brake | Yes. |
| Any of the above | Double-fitted (vacuum and air) | Yes, if the double-fitted vehicle is in the same mode as its neighbours. |
| Any fitted system | Unfitted | No (section 7 explains what this does to partly fitted trains). |

### 4a. Double-fitted vehicles and mixed working

- **London & North Western, 1890.** "They have fitted some of their stock with a fiveway cock, to
  enable them to work their trains with either brake while the change is being effected"; the cock
  had three positions, "simple", "cut off" and "automatic". A guard described changing "the brake
  from simple vacuum to automatic" during a stop. The Carlisle accident happened because one van
  was set to the wrong mode.
  [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_CarlisleNov1890.pdf]
- **London & North Western, 1884.** On a train of eight vehicles "the four last coaches and the
  break-van were fitted with Clarke and Webb's patent chain break, which was controlled by the guard
  and from the engine". Chain-braked and vacuum-braked vehicles thus appear in one train; the
  report does not state how the leading coaches were braked.
  [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_LiverpoolLimeSt1884.pdf]
- **Great Eastern, 1892.** "It was therefore necessary for some GER carriages to be dual fitted and
  the first of these were equipped in 1892."
  [LITERATURE:https://www.gersociety.org.uk/rolling-stock/carriages/developments]
- **Great Eastern vehicles in a vacuum train, 1903.** "The five Great Eastern horse boxes and the
  Great Eastern fruit van were fitted with blocks on all wheels capable of being worked by the
  Westinghouse automatic brake, but were only piped for the vacuum brake."
  [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_Laisterdyke1903.pdf]
- **North Eastern express, 1892.** The train included Great Northern, Great North of Scotland and
  Caledonian vehicles, "of which 10 were fitted with the Westinghouse-brake, and the other three
  with through pipes". [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_ManorHouse1892.pdf]
- **Joint stock.** "For working through trains from England to Scotland the LNWR and Caledonian
  Railways provided vehicles known as the West Coast Joint Stock. The Midland and North British
  Railways who's stock was known as Midland - North British Joint Stock and similarly there was the
  East Coast Joint Sock". [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf]
- **London, Midland & Scottish.** 2,598 coaching vehicles were dual fitted in the 1930s.
  [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf]
- **Great Western, 1883, on partly fitted trains.** "In the formation of Trains when the whole of
  the coaches are not fitted with the Automatic Vacuum Brake those that are so fitted must be placed
  together and next to the Engine."
  [LITERATURE:https://www.gwr.org.uk/notes/Instructions-for-Working-the-Continuous-Automatic-Vacuum-Brake-Feb1883.pdf]
- **Limits of a chain-braked section.** "Any one brake van could work the brakes on no more than
  five or six vehicles". [LITERATURE:https://web.archive.org/web/20160817090320/http:/lnwrs.org.uk/Glossary/glossarycc.php]

## 5. Freight: fitted, piped and unfitted

| Term | Definition (British Railways, 1967) | Source |
|---|---|---|
| Fitted | "'Fitted' vehicles, which are provided with brake equipment to enable the brake blocks to be operated by the power brake". The vacuum pipe ends are painted red. | BRB *Automatic Vacuum Brake* (1967), p. 4 [LITERATURE:http://www.barrowmoremrg.co.uk/BRBDocuments/Instructions/BRB_Automatic_Vacumm_Brakes_1967_web.pdf] |
| Piped (through-piped only) | "'Piped' vehicles, which are provided with hand brake equipment, and with a continuous brake pipe and hose couplings, but are not fitted with equipment to enable the brake blocks to be operated by the power brake." The vacuum pipe ends are painted white. | As above. |
| Unfitted | "Unfitted vehicles, on which the brake blocks are worked by hand, and which have no power brake equipment." | As above. |
| Partly fitted train | "Freight trains may be worked fully fitted with the continuous (air or vacuum) brake, partly fitted, or unfitted; in each case the fitted vehicles are Instanter (short position) or tight-coupled, and the unfitted vehicles, which are in rear of the fitted vehicles, are usually loose-coupled." | As above. |
| Piped brake vans | "Some goods brake vans are equipped with continuous brake, pipe and a guard's brake application valve and gauge, to enable them to be used for Class 4 freight trains, (brake or pipe fitted throughout)." | As above. |

### 5a. Before 1948

- In the 1880s, "fish trucks and horseboxes were only piped and frequently included in passenger
  trains". [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf]
- For the half-year ending 30 June 1890, of 54,056 passenger vehicles 38,237 had brakes fulfilling
  the Board's conditions, 5,912 had brakes that did not, 7,644 were "fitted only with apparatus for
  working or connecting brakes, or through pipes, rods or chains", and 2,263 had none.
  [LITERATURE:https://www.lmssociety.org.uk/monographs/M07.pdf]
- South Eastern, 1898: "The engine, tender, and horse-box were fitted with the automatic vacuum
  brake". [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_Appledore1898.pdf]
- North Eastern, 1892: three vehicles of an express ran "with through pipes" only, beside ten
  Westinghouse-fitted vehicles. [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_ManorHouse1892.pdf]
- Great Eastern, 1903: horse boxes and a fruit van with Westinghouse brake gear were "only piped
  for the vacuum brake" in a vacuum-braked train.
  [LITERATURE:https://www.railwaysarchive.co.uk/documents/BoT_Laisterdyke1903.pdf]
- Great Western, 1924: "a number of goods trains partially fitted with the vacuum brake have been
  running since 1905, the number of vacuum fitted vehicles not exceeding 35". (C. K. Dumas,
  "Brakes for Long Goods Trains", Swindon Engineering Society, 18 November 1924.)
  [LITERATURE:http://kesr-mic.org.uk/resources/Brakes+for+Long+Goods+Trains.pdf]

### 5b. British Railways

- Fitted wagon types named in 1967: 16-ton and 21-ton mineral wagons ("Minfits"), tank wagons,
  wagons with S.A.B. empty/loaded equipment, wagons with Girling disc brakes, and wagons with the
  Gresham & Craven A.F.I. system (accelerator, freight direct admission valve, inshot).
  [LITERATURE:http://www.barrowmoremrg.co.uk/BRBDocuments/Instructions/BRB_Automatic_Vacumm_Brakes_1967_web.pdf]
- "At the end of 1955 the number of freight-carrying fitted wagons was 178,033, an increase of 7,401
  since the end of 1954." [LITERATURE:https://my1950s.com/wp-content/uploads/2022/02/BR-1956-OCR.pdf]
- A secondary history gives "something like a million assorted 'unfitted' wagons and vans and about
  a hundred thousand 'fitted' vehicles" at the end of 1948, and "only about 20 percent of the LNER
  stock was 'fitted'". The number of piped-only wagons at any date is not established.
  [LITERATURE:http://igg.org.uk/rail/4-rstock/04arstock5.htm]

## 6. Mapping to pakset families

"Evidence" is strong where a primary or company-level source states the system, thin where the
source is company-level only or secondary, and "none" where nothing was found.

| Family (files) | System | Evidence | Note |
|---|---|---|---|
| `trains/4-wheel-1860s.dat`; objects ending `-unfitted` in `trains/4wheel-1870s.dat` and `trains/4-wheel-1870s-sub.dat` | None (hand brake only) | Pakset comment | The `-unfitted` objects are defined in the pakset as vehicles without a continuous brake. |
| Objects ending `-fitted` in `trains/4wheel-1870s.dat` and `trains/4-wheel-1870s-sub.dat` (1876-1911) | Differs by company and date | Thin | One object carries LNWR, MR, GNR, GWR and LSWR liveries. In 1876-90 the LNWR had the chain brake then the simple vacuum, the GNR the simple vacuum, and the MR, GWR and LSWR an automatic vacuum. The object cannot be right for all of them. |
| `trains/lbscr-4wheel-*.dat`, fitted objects (1875-1901) | Westinghouse air | Strong (company level) | The pakset comment says so; the LBSCR adopted it in 1875. |
| Other `trains/lbscr-*` carriages (`lbscr-6wheel-carriages.dat`, `lbscr-non-cor-lav.dat`) | Westinghouse air | Thin | Company-level only. |
| `trains/ltsr-4wheel.dat`, `ltsr-6wheel.dat`, `ltsr-bogie.dat`, `ltsr-cor.dat` | Westinghouse air | Strong (company level) | Converted to vacuum by the LMS in 1934, after the pakset retirement dates. |
| `trains/teak-*.dat` (Great Eastern, 1896-1913) | Westinghouse air | Strong (company level) | The company adopted it for all carriage stock in 1882. |
| `trains/gnr-6wheel-*.dat` (1876-1909) | Simple vacuum at introduction; automatic vacuum after 1884-87 | Strong for dates, thin for carriages | One object spans both systems. The changeover method on carriages is not established. |
| `trains/gnr-clerestory-cor.dat`, `gnr-howlden-bogie.dat`, `gnr-gresley-cor.dat`, `gnr-non-cor-elliptical.dat`, `gnr-suburban-4wheel.dat` (1895-1925) | Automatic vacuum | Thin | Company-level only. |
| `trains/mr-*` carriages from `mr-31ft-arc-carriages.dat` (1875) onward | Automatic vacuum | Strong (company level) | The earliest may be of the Sanders & Bolitho "leak-off" pattern. |
| `trains/lnwr-50ft-cor.dat` (1903), `lnwr-dining-twin.dat` (1893) | Automatic vacuum | Thin | The dining cars of 1893 fall in the changeover years. |
| `trains/secr-*` (1917-1928) | Automatic vacuum | Thin | Company-level only. |
| `trains/pullman-open-platform.dat` (1874-1889) | Not established | None | Depends on the company worked over: the Midland used vacuum and the London, Chatham & Dover Westinghouse air. |
| Other `trains/pullman-*.dat` (1888-1961) | Automatic vacuum | Thin | Company-level only (Southern, Midland, LMS, BR). |
| `trains/lswr-*`, `trains/gwr-*` carriages and autocoaches, `trains/lms-*`, `trains/lner-*` (steam-hauled), `trains/sr-maunsell-carriages.dat`, `sr-bullied-corridor-carriages.dat` | Automatic vacuum | Thin | Company-level only, except the Maunsell stock. |
| Southern electric units: `trains/sr-2-nol.dat`, `sr-2hal.dat`, `sr-3sub.dat`, `sr-4-lav.dat`, `sr-401[bil].dat`, `sr-404[cor].dat`, `sr-5-bel.dat`, `sr-6-pan.dat`, `sr-augmentation-trailers.dat`, `sr-bullied-4-sub.dat`, `sr-4dd.dat`, `sr-cc.dat` | Westinghouse air; electro-pneumatic from the 4-DD (1949) and the EPB units (1950-51) | Thin | Which of the earlier units had electro-pneumatic brakes is not established. |
| `london-underground/1890-tube-stock.dat` to `1923-tube-stock-orig.dat` | Westinghouse air | Thin | Stock built after 1929 had electro-pneumatic brakes; earlier stock was converted by 1940, so the 1923 stock may have had them late in life. |
| `london-underground/1938-tube-stock.dat`, `1940-wc-stock.dat`, `1959`, `1967`, `1973`, `1983`, `1992`, `1995`, `2009`, `br-cl483.dat`, `br-cl485.dat`, `lul-*` | Westinghouse air and electro-pneumatic | Strong for the principle, thin per file | |
| `london-underground/district-*` electric stock and locomotives | Westinghouse air; electro-pneumatic on later builds | Thin | |
| `london-underground/met-*` electric stock | Westinghouse air | Thin | Some Metropolitan units kept vacuum brakes for a while. |
| `london-underground/met-ashbury-1863.dat` fitted objects (1876-1889) | Smith's simple vacuum | Thin | Clark's chain brake was also on the Metropolitan by 1866. |
| `london-underground/district-4-wheel.dat` fitted objects (1876-1890) | Westinghouse air | Thin | Company-level for 1885. |
| `trains/ner-tyneside-emu.dat`, `ner-tyne-petrol-electric-railcar.dat`, `ner-ee1.dat`, `ner-ef1.dat`, `ner-es1.dat` | Westinghouse air | Thin | Company-level only. |
| `trains/mersey-emu.dat`, `mersey-emu-1923.dat` | Westinghouse air | Strong (company level) | |
| `trains/lor-emu.dat`, `trains/lyr-emu.dat`, `trains/msja-emu.dat` | Not established | None | |
| `trains/br-101.dat` to `br-128.dat`, `ac-railbus.dat`, `leyland-railbus.dat` | Automatic vacuum, two-pipe quick release | Strong (system level) | "Diesel mechanical multiple unit trains are fitted with the Gresham & Craven Quick Release Vacuum Brake System" (BRB 1967, p. 19). |
| Other `trains/br-*` multiple units | Air; electro-pneumatic on most post-1970 units | Thin | Per-class evidence not established. |
| `trains/br-cl*.dat` locomotives | By class | Thin | Class 73 dual fitted. All other classes not established here. |
| `trains/wagon-cool-fast.dat`, `wagon-piece-fast.dat`, `wagon-cool-bogie.dat`, `wagon-piece-bogie.dat` | Automatic vacuum (fitted) | Thin | Marked "Fitted" in the pakset. |
| `trains/wagon-haa.dat`, `wagon-hta.dat`, `wagon-tta.dat`, `wagon-2-car-flat.dat`, `wagon-3-car-bogie.dat`, container wagons | Air | Thin | Inferred from the dates and from the pakset name "Air Braked Tanker (TTA)". `[UNVERIFIED]` |
| Other `trains/wagon-*.dat` | None (hand brake) | Thin | The pakset comments say "manual brakes" for several; the rest are not individually established. |
| `trains/wagon-brake-*.dat`, `brake-6w-15t.dat` | Hand-brake vans | Thin | The BR standard brake van (1950-1984) may have been piped or fitted. |
| `narrowgauge/fr-*`, `whr-*`, `lbr-*` | Vacuum on the Ffestiniog and Welsh Highland | Thin | The year the Ffestiniog introduced it is not established; the pakset dates its fitted stock from 1886-87. |
| `trams/*`, `maglev/*` | Not researched | None | Trams and maglev vehicles are self-contained. |

## 7. Recommended categories

**Smallest set: five braking categories.**

| Category | Meaning | A face with this category |
|---|---|---|
| `VAC` | Automatic vacuum train pipe (21 or 25 inches) | Provides `VAC`; a fitted face requires `VAC` of the neighbouring face |
| `SVAC` | Simple (non-automatic) vacuum train pipe, Smith pattern | Provides `SVAC`; a fitted face requires `SVAC` |
| `AIR` | Automatic air train pipe (Westinghouse one-pipe or British Railways two-pipe) | Provides `AIR`; a fitted face requires `AIR` |
| `EP` | Electro-pneumatic brake control wires, in addition to `AIR` | Provides `EP` and `AIR`; requires `EP` |
| `CHAIN` | Clarke & Webb chain brake | Provides `CHAIN`; a fitted face requires `CHAIN` |

A double-fitted face provides `VAC` and `AIR` and requires any of `VAC` or `AIR`. A piped-only
face provides its system and requires nothing. An unfitted face provides nothing and requires
nothing. A locomotive face provides the systems its engine can work and requires nothing, so that a
locomotive may also head an unfitted train.

**Compatibility matrix** (yes = both brakes can work):

| | `VAC` | `SVAC` | `AIR` | `EP` (`EP`+`AIR`) | `CHAIN` | `VAC`+`AIR` | Unfitted |
|---|---|---|---|---|---|---|---|
| `VAC` | yes | no | no | no | no | yes | no |
| `SVAC` | no | yes | no | no | no | no | no |
| `AIR` | no | no | yes | no | no | yes | no |
| `EP` | no | no | no | yes | no | no | no |
| `CHAIN` | no | no | no | no | yes | no | no |
| `VAC`+`AIR` | yes | no | yes | no | no | yes | no |
| Unfitted | no | no | no | no | no | no | yes |

**Merged systems and why.**

- All automatic vacuum patterns are one category (`VAC`), because they share one pipe, one hose
  coupling and the same action (section 1b).
- The Westinghouse one-pipe and British Railways two-pipe air brakes are one category (`AIR`),
  because both are automatic air brakes on the same fail-safe principle. The two working together in
  one train is not established; if the category budget allows, a split is the more accurate choice
  for the London Underground and Southern electric stock that survives into the era of two-pipe
  stock.
- Electro-pneumatic brakes with and without an air back-up are one category (`EP`), for the reason
  given in section 1c.

**Does the Smith simple vacuum brake merit a category of its own?** Yes if any pakset vehicle is
modelled as simple-vacuum fitted: it is incompatible with automatic vacuum (section 1a) and it has
confirmed users among the pakset's companies (Great Northern 1875-87, Metropolitan in 1886-98,
London & North Western until 1890). If the pakset instead declares all such stock as automatic
vacuum, `SVAC` can be omitted, but that would be wrong for the years before the changeover.

**What a pairwise rule cannot express.** The documented rule for a partly fitted train is that the
fitted vehicles are placed together next to the engine and the unfitted vehicles are in rear
(section 4a). A rule under which every fitted face requires its system of the neighbouring face
forbids that formation, because the last fitted vehicle cannot couple to the first unfitted one. A
directional rule, under which a fitted or piped face requires its system only of the neighbour on
the engine side, reproduces the documented formation, but does not prevent a fitted vehicle from
being placed the other way round behind an unfitted one, where its brake would not work. Which
rule to adopt is an engine and pakset design decision, not a research finding.

## Open questions

- The year London & North Western carriages were first fitted with the Clarke & Webb chain brake in
  ordinary service, the number of carriages by brake type in 1889-92, and when the last chain-braked
  vehicles were dealt with. The 1870 purchase date and the 1874 North London decision rest on a
  1877 return that could not be opened here.
- How the Great Northern changed its carriages from simple to automatic vacuum, and whether the
  two kinds ran in one train during the changeover.
- Whether the London, Brighton & South Coast train at the 1875 Newark trials had a Westinghouse
  vacuum brake or the automatic air brake, and when each was adopted.
- When the Southern Railway finished converting or withdrawing the inherited Westinghouse-braked
  carriages, and whether boat-train or Continental stock kept the air brake.
- Whether the London, Chatham & Dover and South Eastern systems ran side by side on the South
  Eastern & Chatham after 1899.
- The system used by the Great North of Scotland Railway.
- Whether the Westinghouse one-pipe air brake and the British Railways two-pipe air brake can work
  in one train.
- The dates of the 1963-64 British Railways decisions on the air brake (only a forum quotation of a
  book was found), the dates of conversion by region, which coaching vehicles were dual fitted, and
  the date vacuum-braked freight ceased.
- The number of fitted, piped-only and unfitted wagons at any date, and which wagon types were
  piped before 1948 beyond fish trucks, horseboxes and foreign-company vehicles.
- Which Southern, London Underground and British Railways electric and diesel units had
  electro-pneumatic brakes, and which had air only.
- The brake systems of the Liverpool Overhead Railway, Lancashire & Yorkshire, Manchester South
  Junction & Altrincham and North Eastern electric units, and of Pullman cars before 1890.
- The year the Ffestiniog Railway introduced the vacuum brake.
- The brake system of each British Railways locomotive class other than Class 73.
