---
status: draft
verified: none
---
# British railway coupling types: research reference for coupling categories

**Covers**: the coupling types used on British railways that bear on the 2,391 rail vehicles in `New/trains/`, `New/london-underground/`, `New/narrowgauge/`, `New/trams/` and `New/maglev/` (listed in `ai/temp/rail-inventory.csv`, at the workspace root): what each type is, when and by whom it was used, which types physically meet, which multiple units shared a type, and a recommended set of nine coupling categories with a compatibility matrix. No `.dat` file is changed by this document.

## 1. Reading this document

- `[LITERATURE:<url>]` marks a claim from a published source.
- A URL marked † was read by a research subagent and not re-read by me; every other URL was fetched and read by me.
- `[UNVERIFIED]` marks an inference by me, or a subagent finding that I did not repeat.
- Pakset statements were read from the files and the inventory named.

Terms:

- **Face**: one end of one vehicle.
- **Category**: one of the sixteen numbers (0 to 15) that a face declares in its "provides", "requires" and "requires any" sets.
- **Drawhook**: the forged hook on the headstock that links are hung on.
- **Link**: the loose connecting piece hung on a drawhook: a three-link chain, an instanter chain or a screw link.
- **Knuckle coupler**: an automatic centre coupler whose two heads lock as the vehicles are pushed together.
- **Drophead**: a knuckle coupler that can be hinged down to expose the drawhook beneath it.
- **Unit end**: the outer end of a multiple unit, which carries the working coupler.
- **Intermediate end**: an end between two vehicles of one unit.
- **DVT**: driving van trailer, the unpowered vehicle with a cab at the outer end of a push-pull train.
- **AAR**: Association of American Railroads, whose knuckle coupler contour is the standard the British automatic couplers follow.
- **HST**: High Speed Train, the Class 43 power cars and their Mk3 trailers.
- **UIC**: International Union of Railways.
- **TOPS code**: the British Railways vehicle code, for example BG for a gangwayed brake van or GUV for a general utility van; the pakset uses the same letters in file names such as `br-mk1-bg.dat`.
- **NER, LNER, LMS, GWR, SR**: the North Eastern, London and North Eastern, London, Midland and Scottish, Great Western and Southern Railways.

### 1.1 What the engine does with categories

- `dataobj/coupling_constraints.h` (sibling workspace `simutrans-extended-sources`): "The face accepts a neighbouring face when every category in its 'requires' mask is in the neighbour's 'provides' mask and, when its 'requires_any' mask is not empty, at least one category of that mask is in the neighbour's 'provides' mask."
- `descriptor/vehicle_desc.h`, `vehicle_desc_t::can_lead`: "A face that has a partner list decides by that list alone; a face without a partner list decides by its coupling constraints, against the categories of the neighbouring face."
- `descriptor/writer/vehicle_writer.cc`: the `.dat` keys are `coupling_constraint_provides[front][n]`, `coupling_constraint_requires[front][n]` and `coupling_constraint_requires_any[front][n]`, the face being `front` or `rear` and n from 0 to 15; "the value of each such key is the number of the category to set".
- `gui/components/gui_convoy_assembler.cc`: the assembler skips a vehicle whose waytype differs from the depot's waytype (`info->get_waytype() != depot->get_wegtyp()`).

Three consequences follow.

1. A category has no effect on a face that still has a `Constraint[Prev]` or `Constraint[Next]` list. To let categories decide a face, its list must be removed.
2. A pair of faces stands only if each face accepts the other.
3. Standard-gauge, narrow-gauge, tram and maglev vehicles cannot be assembled into one consist [UNVERIFIED: this follows from the assembler filter; I did not read the in-field coupling code].

## 2. Sources

Every source is cited inline by URL, so no separate list is kept. The four that carry most of the weight are these.

- Railtrack, GM/RC2509 Issue One, *Code of Practice for Traction & Rolling Stock: Mechanical Coupling Systems* (January 1996, withdrawn; text copy at https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html), cited as "CoP §x".
- RSSB, SD001 *System Data for Mechanical and Electrical Coupling of Rail Vehicles* (index archived 2013 at https://web.archive.org/web/20131221005408/http:/www.rssb.co.uk/RGS/Pages/MECHANICALANDELECTRICALCOUPLINGINDEX.aspx; Issue 2 of December 2014, section M009, at https://vignette.wikia.nocookie.net/obts/images/c/c1/RailCarCoupler.UICS_0000.PDF), cited as "SD001".
- British Railways, General Appendix 1960, "Instructions in the operation of 'Buck-eye' automatic couplers and Pullman gangways", reproduced at https://norgrove.me.uk/buckeye.htm.
- *The Railway Magazine*, vol. 4 (1899) https://archive.org/details/railwaymagazine4189unse, vol. 54 (1924) https://archive.org/details/trm-54i, vol. 56 (1925) https://archive.org/details/trm-56i and vol. 60 (1927) https://archive.org/details/trm-60i, read in the full-text OCR.

## 3. The coupling types and their use in Britain

### 3.1 Drawhook and link

| Type | What it is | Use | Source |
|---|---|---|---|
| Three-link | Three chain links hung on the drawhook; about a foot of slack between buffers | British goods standard; the Railway Clearing House specification of 1887 favoured it and in 1905 the Railway Clearing House ordered five-link couplings replaced by 1914; still found on older British Railways wagons in 1996 | [LITERATURE:https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Railways/Rolling_Stock] [LITERATURE:http://igg.org.uk/rail/4-rstock/04arstock2b.htm] [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] |
| Screw link | The middle link replaced by a threaded bar with a weighted lever, screwed up until the buffers touch | Invented by Henry Booth and patented in 1837; "for passenger trains and occasionally for fast goods trains screw couplings are substituted for the simple chains" (1911); required for goods vehicles marshalled in passenger trains; the LNER used it as standard on vacuum-brake-fitted wagons; in 1996 the standard on most locomotives and freight | the three sources in the row above |
| Instanter | Three links whose centre link is T-shaped, giving a "long" (loose) and a "short" position, flipped with a shunting pole | Patent GB 7896 of 1907 (F. W. Marillier) [LITERATURE:https://patents.google.com/patent/GB190707896A/en]†; "introduced by the Great Western Railway over forty years ago" (British Railways research report E-495 of 1964) [LITERATURE:https://www.rssb.co.uk/spark/sparkitem/pb014505]†, that is about 1918; Great Western unfitted brake vans had it as standard from about 1918 [LITERATURE:http://www.gwr.org.uk/nobrakes.html]†; "not allowed to be used with passenger stock"; in 1996 confined to freight vehicles of 60 mph or less, where the short position leaves a 32 mm gap between buffer heads | [LITERATURE:http://igg.org.uk/rail/4-rstock/04arstock2b.htm] [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] |
| Security chains | Two extra chains on the headstock, coupled when a goods vehicle was attached to a passenger coach | Up to about 1926 | [LITERATURE:http://igg.org.uk/rail/4-rstock/04arstock2b.htm] |

### 3.2 Automatic couplers before 1948

| Company | Coupler | Stock | Date | Source |
|---|---|---|---|---|
| Great Northern Railway | Gould vestibule and automatic coupler | twelve-wheel dining cars | 1897 (index entry to a *Railway Magazine* article) | [LITERATURE:https://steamindex.com/rlymag/rm1on.htm]† |
| Great Central Railway | "Gould's vestibule and automatic coupler" | new express trains | 1899 | [LITERATURE:https://archive.org/details/railwaymagazine4189unse] |
| South Eastern Railway | "American-style vestibule train with electric lighting and automatic couplers" (make not stated) | built by the Metropolitan Carriage & Wagon Company | 1897 (index entry) | [LITERATURE:https://steamindex.com/rlymag/rm1on.htm]† |
| North Eastern Railway | Gould-type automatic centre couplers, buffers 1143 mm apart instead of 1727 mm | passenger coaches | from 1900 | [LITERATURE:https://britbahn.wikidot.com/kupplungen]† |
| Metropolitan Railway | "adopted the Buckeye coupler" after "an initial flirt with link and pin couplings" | electric stock | not stated in that source; a German-language railway wiki gives 1904 to 1906, with buffers 1397 mm apart† | [LITERATURE:https://trainweb.us/tubeprune/coupling.htm] [LITERATURE:https://britbahn.wikidot.com/kupplungen]† |
| District Railway and the tube railways | Ward coupler (Stearn and Ward, Chicago, 1902), with central sprung buffers | all District and tube cars from 1905; superseded by the Wedgelock from the 1936 Tube Stock | 1905 to 1936 | [LITERATURE:https://trainweb.us/tubeprune/coupling.htm] |
| Central London Railway | "a simple link and pin arrangement" with a central sprung buffer plate | 1903 tube stock | 1903 | [LITERATURE:https://trainweb.us/tubeprune/coupling.htm] |
| Mersey Railway | "automatic centre couplers and centre buffers" (make not stated) | 1903 electric cars | 1903 | [LITERATURE:https://doi.org/10.1680/imotp.1910.17736]† |
| Lancashire & Yorkshire Railway | "American pattern buckeye couplings joined the cars together" | Manchester to Bury stock | 1916 | [LITERATURE:https://lyrs.org.uk/electrifying-the-railway/] |
| North Eastern and LNER, Tyneside | "Cowhead" couplers; "buffers were only fitted to the luggage and parcels vans" | 1904 and 1937 electric stock | 1904, 1937 | [LITERATURE:https://www.lner.info/locos/Electric/ner_tyneside.php] [LITERATURE:https://www.lner.info/locos/Electric/lner_tyneside.php] |
| LNER | automatic coupling with Pullman vestibule | "All new stock will be fitted with Pullman vestibules, while stock for the important main line services will be fitted with automatic couplings" | 1924 | [LITERATURE:https://archive.org/details/trm-54i] |
| LNER | the same | Hook of Holland train: "The L.N.E.R. is the first British railway to introduce this type of coupling" | in service 30 March 1925 | [LITERATURE:https://archive.org/details/trm-56i] |
| Great Western Railway | buckeye with hinged buffers and Pullman gangways | corridor thirds and brake thirds of two Paddington to Swansea trains (1923), then 28 more coaches (1924); buckeye at inner ends or at both ends, ordinary couplings at the outer ends | 1923 and 1924; "the last GWR coaches to be built with buckeyes"; sets "split up in 1930/31 and rebuilt for normal use with screw couplings and normal buffers" | [LITERATURE:https://gwrcoaches.org.uk/Seventy.shtml] |
| Southern Railway | "buckeye couplers, retractable buffers and Pullman type gangways"; "Some of the brake thirds and brake composites had British Standard gangways at the brake ends" | Maunsell corridor stock | orders placed 1925; "By 1926 ... 'standard'" | [LITERATURE:https://www.srg.org.uk/phoenix/maunsell.html] |
| LMS, LNWR, MR, LBSCR, LSWR, SECR, GER, LTSR, HR, CR, NBR, GNSR | none found | | | |

- Reach was small. In 1911 "Automatic couplers resembling the Janney are adopted in a few special cases in Great Britain ... but the great majority of couplings remain non-automatic" [LITERATURE:https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Railways/Rolling_Stock]. In 1927: "Automatic couplings can be seen in service on some of the London electric lines. They are also used for some of the special car sets on the L.N.E.R. Otherwise, they are not generally employed in this country" [LITERATURE:https://archive.org/details/trm-60i].
- The first use in Britain of a buckeye-pattern coupler was not established. The candidates are the Great Northern and Great Central Gould couplers of 1897 to 1899, the South Eastern vestibule train of 1897 and the LNER claim of 1925.
- Locomotives: "Only Gresley Pacifics, A1 and later A3/A4 had buckeye couplings on the tender rear" (forum evidence) [LITERATURE:https://www.lner.info/forums/viewtopic.php?t=8694].
- The British automatic coupler was the "drophead" pattern, which "could drop down to reveal a coupling hook" (forum evidence, consistent with CoP §B3) [LITERATURE:https://www.lner.info/forums/viewtopic.php?t=8694].

### 3.3 Big Four and British Railways passenger stock

| Stock | Fitting | Source |
|---|---|---|
| British Railways Mk1 (1951 to 1964) | "Drophead Buckeye both ends"; "Design features ... included buckeye couplers and bow ends from the LNER" | [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] [LITERATURE:https://www.brc-stockbook.co.uk/markis.htm] |
| Mk2, Mk2a, Mk3, Mk3a | "All other MK1,2,3 passenger vehicles ... Drophead Buckeye both ends" | [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] |
| Mk2 DBSO (driving brake second open) | "Drawhook only cab end, Drophead Buckeye non cab end" | [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] |
| Mk3 DVT | SD001: "drawhook front end", buckeye rear end; CoP §A2: "Drophead Buckeye both ends". The sources conflict; both allow coupling to a screw-fitted locomotive | [LITERATURE:https://web.archive.org/web/20131221005408/http:/www.rssb.co.uk/RGS/Pages/MECHANICALANDELECTRICALCOUPLINGINDEX.aspx] [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] |
| Mk3 HST trailers and Class 43 inner ends | Alliance coupler: "similar to the Buckeye coupler system without the facility for conversion"; head "a 10A AAR contour"; centre height 997 mm | [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] |
| Mk4 and Mk4 DVT | "Tightlock (Not EMU compatible) both ends, except Drophead Buckeye non gangwayed end of TOE" (the DVT); Tightlock height 997 mm on Mk4 against 925 mm on EMUs | [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] |
| Non-passenger coaching stock | some general utility vans "Screw both ends"; the gangwayed brake vans, parcel vans and other general utility vans "Drophead Buckeye both ends" (CoP §A3, by TOPS code) | [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] |
| Locomotives 33/1, 73, 90/0, 91 | "Drophead buckeye automatic both ends"; 33/0, 33/2 and 90/1 had screw | [LITERATURE:https://web.archive.org/web/20131221005408/http:/www.rssb.co.uk/RGS/Pages/MECHANICALANDELECTRICALCOUPLINGINDEX.aspx] |
| Mk5a (Caledonian Sleeper, 2019) | not established | |

"Buckeye plus screw link" describes two arrangements, neither of which needs an adapter.

1. The drophead itself: the head is lowered onto its support pin, the side buffers are pulled out to the "long" position and saddles are placed on them, and "Place the screw coupling shackle on the 'Buck-eye' hook and screw up in the usual way." This is the normal way a rake of buckeye coaches is attached to a screw-fitted locomotive, and the normal state of a coach stabled against screw stock or a buffer stop (British Railways instructions, 1960) [LITERATURE:https://norgrove.me.uk/buckeye.htm]. CoP §5.3 gives the reason: drophead buckeyes "allow haulage by locomotives fitted with screw couplers whichever vehicle is positioned at the rake ends" [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html].
2. One buckeye end and one screw end on the same vehicle, as on the Great Western coaches of 1923 and 1924 ("Buckeye coupling and bow-end at left hand end", "at both ends") [LITERATURE:https://gwrcoaches.org.uk/Seventy.shtml].

"Buckeye only" (no drawhook and no side buffers) means the Alliance coupler on HST stock and the fixed couplers of the HTA hopper ("it has no drawhook or buffers") [LITERATURE:https://vignette.wikia.nocookie.net/obts/images/c/c1/RailCarCoupler.UICS_0000.PDF].

### 3.4 Multiple-unit and later automatic couplers

| Coupler | Description | Where fitted | Source |
|---|---|---|---|
| Drophead buckeye at unit ends | see §3.3 | Classes 302 to 305, 308 to 310, 312, 411, 412, 421 to 423, 205, 207, 325 and 442; Classes 123 and 126 "differed from all other DMUs by having buckeye couplings and Pullman gangways" | [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] [LITERATURE:https://www.railcar.co.uk/type/class-126/] |
| Screw at unit ends | drawhook, screw link, side buffers | Classes 101, 116, 117, 118, 119 and 121 ("Screw both ends"); the sentence quoted in the row above says that the Swindon sets "differed from all other DMUs by having buckeye couplings", which places the other first-generation classes on screw | [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] [LITERATURE:https://www.railcar.co.uk/type/class-126/] |
| BSI Compact | centre-buffer coupler with a CK2 head, 925 mm: "All vehicles are generally similar and compatible with each other. However, only couplers used on unit ends have an electrical head"; first British use on the Tyne and Wear Metro, 1978 | 142, 143, 144, 150/0, 168 and 170 (cab ends); 150/1, 150/2, 153, 155, 156, 158, 159, 165 and 166 (all ends); Class 141 from 1988-89 (as built: "Tightlock - outer Bar - inner"; "Multiple restriction: Within class") | [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] [LITERATURE:https://web.archive.org/web/20131221005408/http:/www.rssb.co.uk/RGS/Pages/MECHANICALANDELECTRICALCOUPLINGINDEX.aspx] [LITERATURE:http://www.users.madasafish.com/~dysgraphyk/156/class156_BSI_coupling.htm] [LITERATURE:https://web.archive.org/web/20050309225637/http:/www.therailwaycentre.com/Recognition%20tech%20Data%20DMU/DMU_141.html] |
| Tightlock, EMU type | "All EMU types are compatible with each other"; 925 mm; three manufacturers, abbreviated SFE, WCR and NAP in the source [LITERATURE:https://www.raildeliverygroup.com/publications/acop/247-emutightlockcouplerandautoconnectormaintenance/file.html]† | 313 to 323, 334, 357, 365, 455, 456, 465, 466, 507 and 508; 375/3, 375/6 and 375/7 as built | [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] [LITERATURE:https://sremg.org.uk/emu/class375.shtml] |
| Dellner | latch-type coupler; types 10 and 12 | type 12: 220, 221, 222, 350, 360, 375 to 377, 444, 450, and 390 "at 'non-standard' height"; type 10: 333; Alstom Aventra fleets (Crossrail, London Overground, Greater Anglia, South Western Railway, West Midlands Trains, c2c); Class 385 [LITERATURE:https://dbesg.deutschebahn.com/esg/case-studies/coupler_adapter_hitachi-8930848]†; Class 57/3 [LITERATURE:https://www.railmagazine.com/features-1/the-invasion-of-the-bodysnatchers]† | [LITERATURE:https://web.archive.org/web/20131221005408/http:/www.rssb.co.uk/RGS/Pages/MECHANICALANDELECTRICALCOUPLINGINDEX.aspx] [LITERATURE:https://www.dellner.com/wp-content/uploads/2022/07/Reference-projects-UK.pdf] |
| Scharfenberg | latch-type coupler; families 330 and 10, and an AAR-type head | type 330: 175, 180, 460; type 10: 332; AAR type: 458; 373 (Eurostar) subsets and power cars | [LITERATURE:https://web.archive.org/web/20131221005408/http:/www.rssb.co.uk/RGS/Pages/MECHANICALANDELECTRICALCOUPLINGINDEX.aspx] [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] |
| Swinghead | "a 10A-profile AAR knuckle coupler on an articulated shank that can be swung to one side to expose a UIC drawhook"; 954 mm on locomotives; "potential to knuckle-couple with drophead buckeyes and Alliance couplers ... as they share the same 10A profile" | Classes 66/0 and 67; FAA and BYA wagons; the HTA hopper's fixed couplers are "compatible with the Swinghead" | [LITERATURE:https://vignette.wikia.nocookie.net/obts/images/c/c1/RailCarCoupler.UICS_0000.PDF] |
| Wedgelock | fully automatic coupler that connects mechanical, electrical and pneumatic lines; bar couplers inside units | London Underground stock from the 1936 Tube Stock onwards; per-stock data sheets confirm it for 1967, 1972, 2009 and S stocks [LITERATURE:https://foi.tfl.gov.uk/FOI-2132-2021/2132-2021-Rolling_Stock_Data_Sheet_2nd_Edition.pdf]† [LITERATURE:https://foi.tfl.gov.uk/FOI-4043-2324/Rolling_stock_Data_Sheet_4th_Edition.pdf]†; Class 483 | [LITERATURE:https://trainweb.us/tubeprune/coupling.htm] [LITERATURE:https://web.archive.org/web/20131221005408/http:/www.rssb.co.uk/RGS/Pages/MECHANICALANDELECTRICALCOUPLINGINDEX.aspx] |
| Class 43 cab end | a connection point behind the nose panel, used with coupling bars carried on the vehicle: a short bar for HST to HST and a long bar for locomotive to HST | rescue and assistance only | [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] [LITERATURE:http://igg.org.uk/rail/00-app3-4/ap3-demu.htm] |

### 3.5 Freight stock

- In 1996 most freight vehicles had, at both ends, a drawhook with a screw coupler, an instanter coupler or an international screw coupler: "some older vehicles may still have 3 link chain type coupling" (CoP §A8) [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html].
- Exceptions named in CoP §A8 or SD001: Freightliner rakes (screw at the outer ends, bar couplers between vehicles); FSA and FTA flats (screw couplers "at lower height at the intermediate positions"); "flat wagons and ironstone tippers ... fitted with buckeye couplings or AAR E/F couplers"; the HTA hopper (fixed 10A couplers); AAR E/F couplers on intermediate vehicles in block formation [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] [LITERATURE:https://web.archive.org/web/20131221005408/http:/www.rssb.co.uk/RGS/Pages/MECHANICALANDELECTRICALCOUPLINGINDEX.aspx].
- "Following nationalisation British Rail retained the three link, instanter and screw couplings" [LITERATURE:http://igg.org.uk/rail/4-rstock/04arstock2b.htm]. Which coupler became standard for air-braked wagons, and the date the three-link was phased out, were not established; CoP §B2.1 limits the instanter to vehicles of not more than 60 mph [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html].
- In 1920 "British railway goods wagons are not fitted with automatic couplings" [LITERATURE:https://archive.org/details/trm-47p]†.

### 3.6 Narrow-gauge railways

| Line | Coupler | Source |
|---|---|---|
| Ffestiniog | Four standard types: "Hook and Link, Screw, Norwegian (Chopper), and RAF-Type". A chopper is a central buffer with a pivoted hook that drops into a slot in the opposing buffer, 1 ft 5½ in above rail; first used on the bogie coaches of 1872. Variants are "not necessarily compatible, even assuming that they are both the same height". Locomotives had hook and link until the revival. Small Birmingham carriages had screw couplings at the bottom end and were joined to the locomotive "by using a single loose link". Quarrymen's carriages: "screw couplings within the sets and hook-and-link at the ends". War Department toastracks: "two-hole links between horizontal pins", not choppers | [LITERATURE:https://www.festipedia.org.uk/wiki/Coupling] |
| Welsh Highland (North Wales Narrow Gauge Railways) | choppers "which looked similar to the Spooner type but turned out to be not entirely compatible"; a mixed train parted in Moelwyn Tunnel on 1 July 1924. Today's Welsh Highland Railway Garratt carries "its FR/WHR chopper coupling" [LITERATURE:https://welshhighlandheritage.co.uk/WHRProject/87.htm]† | [LITERATURE:https://www.festipedia.org.uk/wiki/Coupling] |
| Talyllyn | side buffers and screw couplings (fleet codes: "Sprung side buffers, conventional draw hook for screw coupling"; "Low centre buffers"; "Dumb side buffers") | [LITERATURE:https://www.talyllyn.co.uk/about/rolling-stock/carriages] |
| Lynton & Barnstaple | "Norwegian coupling" in the National Archives catalogue†; replica coaches carry "Jones Calthrop couplers", expected to be "interoperable with the smaller FR-style chopper couplers"† | [LITERATURE:https://images.nationalarchives.gov.uk/asset/80612/]† [LITERATURE:https://www.lynton-rail.org.uk/story/coach-7-underframe-and-bogies-10th-feb-2012]† |
| Sand Hutton | "three link drawhooks and large dumb buffers"† | [LITERATURE:http://disused-stations.org.uk/features/sand_hutton_light_railway/index.shtml]† |
| Derwent Valley Light Railway | "the A.B.C. combined centre buffer and coupler"† | [LITERATURE:https://archive.commercialmotor.com/article/9th-december-1924/23/an-economical-petrol-railcar]† |
| Welshpool & Llanfair | original locomotives had choppers, removed under British Railways† | [LITERATURE:https://preservedbritishsteamlocomotives.com/822-823-0-6-0t-welshpool-llanfair-light-railway-narrow-gauge/]† |
| Corris, Vale of Rheidol, Lincolnshire Coast, Ashover, Bowland Forest, slate quarry lines | not established | |

Whether a chopper can be coupled to hook-and-link or to a standard-gauge screw link was not established.

### 3.7 Trams and tram-trains

- Metrolink T68: "Phase I will be operated by single vehicles but they can be coupled in tandem ... The LRVs can be driven from either end, or coupled together in multiple" [LITERATURE:https://www.steane.com/images/documents/Metrolink/Metrolink%20Topic%20Sheet%20Vehicles.pdf]†. The coupler head carried "the mechanical connection, a pneumatic air line valve and an electrical head containing 130 contacts"; T68 couplers were fixed and T68a couplers retractable; "T68a trams ... were only worked as single units" [LITERATURE:https://www.lrta.info/archive/Manchester/lrv_t68.html].
- Croydon CR4000: "simple retractable couplers for emergency use only"; Croydon, Birmingham and Sheffield "are not allowed by the HMRI to operate trams in multiple in regular service" [LITERATURE:https://croydon-tramlink.co.uk/info/trams/couple.shtml].
- Midland Metro T69 "cannot operate in multiple"†; West Midlands Urbos 3 has "an emergency folding coupler at each end" and is "not expected to operate in multiple"† [LITERATURE:https://www.railway-technology.com/projects/midland/]† [LITERATURE:https://www.railengineer.co.uk/caf-trams-for-midland-metro-expansion-project/]†.
- Blackpool Progress Twin: railcoaches 275 and 276 rebuilt as a twin set; "The flat cabs were required to allow the fitting of couplings"† [LITERATURE:https://blackpool-trams.yolasite.com/twin-cars.php]†.
- Blackpool Flexity 2, Edinburgh, Nottingham, Sheffield Supertram, Croydon Variobahn and the Sheffield Class 399 tram-train: emergency or recovery couplers are described in [LITERATURE:https://www.railengineer.co.uk/caf-trams-for-midland-metro-expansion-project/]†, [LITERATURE:https://www.thepwi.org/wp-content/uploads/2021/02/Journal-202001-Vol138-Pt1-Sheffield-tram-train-pilot.pdf]† and [LITERATURE:https://www.britishtramsonline.co.uk/news/?p=4586]†; the coupler make was not established.
- Historic trams and their trailers: the fitting used between a tram and a trailer was not established.

### 3.8 Maglev

- Birmingham Airport Maglev: "a pair of two-car, 80-passenger trains"† [LITERATURE:https://trid.trb.org/view/203071]†. The coupler was not established.
- Transrapid: "self-sufficient vehicle section coupled together"† [LITERATURE:https://www.osti.gov/etdeweb/biblio/412473]†. The coupler was not established.
- The pakset's maglev vehicles are fictional: the comments in `New/maglev/*.dat` say "maglev stock is fictional".

## 4. Physical compatibility

CoP Appendix C lists which systems can be joined and by what means. "Screw" there means a vehicle with side buffers, a drawhook and a screw coupler; "Buckeye down" and "Buckeye up" are the two positions of a drophead; "HST adapter" is the Class 43 connection point used with its adaptor bars; "Bar" is a semi-permanent coupler. The table below is my reconstruction from a garbled text copy, and cells I could not read with confidence are blank [UNVERIFIED: reconstruction].

### 4.1 Joins possible, and on what terms

| | Screw | Instanter | Buckeye down | Buckeye up | Alliance | BSI | Tightlock | Scharfenberg | HST adapter | Bar |
|---|---|---|---|---|---|---|---|---|---|---|
| Screw | yes | yes (2) | yes | no | yes (3) | yes (4) | yes (4) | yes (5) | yes (3) | yes (7) |
| Instanter | yes (2) | yes | yes (8) | no | no | no | no | no | no | no |
| Buckeye down | yes | yes (8) | yes (9) | no | no | no | no | | | no |
| Buckeye up | no | no | no | yes | yes (11) | no | yes (12) | no | no | no |
| Alliance | yes (3) | no | no | yes (11) | yes | yes (12) | yes (12) | no | no | no |
| BSI | yes (4) | no | no | no | yes (12) | yes | no | no | no | no |
| Tightlock | yes (4) | no | no | yes (12) | yes (12) | no | yes (13) | no | no | no |
| Scharfenberg | yes (5) | no | no | no | no | no | no | yes (13) | no | no |
| HST adapter | yes (3) | no | | no | no | no | no | no | yes (14) | no |
| Bar | yes (7) | no | no | no | no | no | no | no | no | yes (15) |

Notes as printed: (2) "Screw coupling must be used." (3) "Depot use only with specially adapted shunters equipped with articulating drawbars and adapter couplers." (4) "Via an adaptor coupling to certain locomotives only equipped with articulating drawbars. For rescue and assistance only." (5) "Via special equipment and adaptors for certain types of locomotive only. For rescue and assistance only." (7) "Via adaptors (where supplied) for depot movements only." (8) "Only by an emergency screw coupling except where the Buckeye fitted vehicle is a locomotive ... These cases are to be avoided." (9) "Physically possible by use of an emergency screw coupler but in special and restricted circumstances only." (11) "For empty stock movements between depots only." (12) "Via special equipment providing the Buckeye or Alliance coupler is not fitted with Lower Shelf Bracket." (13) "Except where incompatible due to designed differences in coupler height above rail level." (14) "Via special equipment. For rescue, assistance and transfer only." (15) "Only for compatible types." [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html]

- **Screw link to three-link**: yes. All three link types hang on the same drawhook: "the end of the chain from one wagon was lifted up and slipped onto the hook of the next" [LITERATURE:http://igg.org.uk/rail/4-rstock/04arstock2b.htm]. Where the vehicles must be drawn tight, the screw link is used.
- **Instanter to three-link or screw link**: yes, by the same hook. The rule is that a passenger train uses the screw: "the law required a screw coupling to be used on coaches and the vehicles attached to them", and where two vehicles had only instanters "an 'emergency screw link coupling' would be used" [LITERATURE:http://igg.org.uk/rail/4-rstock/04arstock2b.htm]. The legal basis of that rule was not established.
- **Buckeye to screw link**: yes, and it was normal working, not an exception (§3.3) [LITERATURE:https://norgrove.me.uk/buckeye.htm].
- **Buckeye (head up) to Alliance**: possible, "For empty stock movements between depots only". To BSI or Scharfenberg: no. To Tightlock: only through special equipment.
- **Swinghead to buckeye or Alliance**: "potential" only [LITERATURE:https://vignette.wikia.nocookie.net/obts/images/c/c1/RailCarCoupler.UICS_0000.PDF].

### 4.2 Transition and emergency fittings

- CoP Appendix D, "for rescue and assistance of failed trains": HST power cars to screw-fitted locomotives; HST to HST; HST to locomotives with screw or buckeye; HST to a BSI multiple unit; BSI multiple unit to a screw-fitted locomotive; "EMU fitted with Tightlock couplers to loco hauled coaches (MK1, MK2 type)" [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html].
- British Railways instructions, 1960: "An emergency screw coupling with two 'D' shackles of equal length is carried in the guards compartment of all brake vehicles fitted with automatic 'Buck-eye' couplers"; ex-LNER vehicles also carried an emergency link coupling; "Ex S.R. and B.R. standard vehicles do not carry an emergency link coupling" [LITERATURE:https://norgrove.me.uk/buckeye.htm].
- First-generation multiple units carried an emergency screw link coupling in the guard's compartment for towing or a broken coupling [LITERATURE:http://igg.org.uk/rail/4-rstock/04arstock2b.htm].
- BSI units: "assistance by locomotive is possible with an emergency adapter coupling (which is carried on board some units)"; with no brake continuity "the combined train must not exceed 10mph" [LITERATURE:http://www.users.madasafish.com/~dysgraphyk/156/class156_BSI_coupling.htm].
- HST: short and long coupling bars; eight power cars were fitted with buffers and screw coupling in 1989 for Class 91 trials [LITERATURE:http://igg.org.uk/rail/00-app3-4/ap3-demu.htm].
- A "buckeye adapter" as a named fitting separate from the drophead hook and the emergency screw coupling was not found.

### 4.3 Heights and buffer centres

| Item | Height above rail | Source |
|---|---|---|
| BSI coupler; Tightlock (EMU) | 925 mm | [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] |
| Tightlock (Mk4); Alliance; buckeye centre | 997 mm | [LITERATURE:https://pdfcoffee.com/gmrc2509-iss-1-pdf-free.html] |
| Swinghead | 954 mm (locomotive), 964 mm (wagon) | [LITERATURE:https://vignette.wikia.nocookie.net/obts/images/c/c1/RailCarCoupler.UICS_0000.PDF] |
| Ffestiniog chopper | 1 ft 5½ in (445 mm) | [LITERATURE:https://www.festipedia.org.uk/wiki/Coupling] |
| Buffers, 1887 standard | "three foot four inches above rail height", centres "about five foot eight inches apart" | [LITERATURE:http://igg.org.uk/rail/4-rstock/04arstock2c.htm]† |

The North Eastern Railway's Gould-fitted coaches had buffers 1143 mm apart and the Metropolitan Railway's were 1397 mm apart [LITERATURE:https://britbahn.wikidot.com/kupplungen]†; whether that prevented coupling was not established.

## 5. Multiple working: the inventory's lists against the record

| Inventory group | What the record shows | Current lists | Assessment |
|---|---|---|---|
| `trains/br-166.dat`, `br-165.dat` | same BSI Compact coupler as the 14x and 15x units: "All vehicles are generally similar and compatible with each other" (CoP §B5.3), and SD001 lists 141 to 166 and 170 under the Compact system. The electrical connector differs (E022 against E021), so they do not work in normal multiple | 165 and 166 couple only to each other; the `.dat` asks "whether this should be compatible with the class 14x and 15x BSI system" | the couplers are physically compatible. The lists answer "no" to the file's own question |
| `trains/br-375.dat`, `br-375-dual-voltage.dat` | 375/3, 375/6 and 375/7 were built with Tightlock; 375/8 and 375/9 with Dellner. South Central's 375/3 became 377/3 after conversion in late 2003; South Eastern's were converted without renumbering. The couplers of 378, 379 and 387 were not established | both files couple to 376, 378, 379 and 387; the dual-voltage file's comment says that it differs from 377 "only in coupling" | as built, a Tightlock 375 cannot couple to a Dellner-fitted unit. The lists contradict the file's comment; the conversion date is not established |
| `trains/br-150.dat` | 150001 and 150002 were three-car sets (DMS-MS-DMS); "as built, they had an additional brake pipe connection on the coupler head and were incompatible with later build units" | the three-car set couples to 141, 142, 144, 153, 156, 158, 159 and 170 | contradiction as built; any later modification was not established |
| `trains/br-141.dat` | as built "Tightlock - outer Bar - inner", multiple working "Within class"; from 1988-89 "BSI - outer", multiple working "Class 14x, 15x and 170" | `br-141-0-*` couples only within itself; `br-141-1-*` couples to the BSI group | consistent |
| `trains/br-220.dat`, `br-221.dat`, `br-222.dat` | all Dellner type 12 (SD001). Class 220 "can work with the tilting Class 221 Super Voyagers" [LITERATURE:http://igg.org.uk/rail/00-app3-4/ap3-demu.htm] | each couples only within itself | mechanically compatible; the lists are stricter than the couplers |
| `trains/br-332.dat`, `br-333.dat` | 332 has a Scharfenberg type 10; 333 a Dellner type 10. CoP §B7.1 states that compatibility between 373 and 332 "is not a requirement" | they couple to each other | not established |
| `trains/br-175.dat`, `br-180.dat` | both Scharfenberg type 330 with the same connector (E032) | each couples only within itself | not established; the couplers are the same family |
| `trains/br-444.dat`, `br-450.dat` | both Dellner type 12 | they couple to each other | consistent |
| `trains/br-mk4-dvt.dat` | the non-gangwayed end is a drophead buckeye | `Constraint[Prev][0]=any` | contradiction: it can couple only to a drophead knuckle face (a Class 91, for example) |
| `trains/br-cl43.dat` | Alliance coupler at the inner end; the cab end has a connection point only | the power car couples to Mk3 trailers | inner end consistent; the cab end cannot couple in normal working |
| `trains/br-cl33.dat`, `br-cl90.dat` | 33/1 and 90/0 had buckeyes; 33/0, 33/2 and 90/1 had screw | one object per class; the 33 file carries the note "SR EMU" and a remark on hauling 4-TC sets, which points to 33/1 | ambiguous for the 90 |
| `trains/br-cl66.dat`, `br-cl67.dat`, `br-cl70.dat` | 67 and 66/0 have Swinghead couplers; 66/4 to 66/9 have screw; Class 70 not established | the three couple to each other, and all three files carry the comment `# AAR` | 66 and 67 are consistent with the Swinghead; the comment in the 70 file is a pakset assumption |
| `trains/br-101.dat` and the other first-generation units | cab ends are screw on all first-generation units except the Swindon Inter-City and Trans-Pennine sets (123, 126) | 101, 104, 110, 114, 117, 120, 121 and 128 couple to one another; 123, 127 and the Derby Lightweights do not | consistent |
| `trains/mersey-emu.dat`, `mersey-emu-1923.dat` | 1903 cars had "automatic centre couplers and centre buffers" (make not stated) | the 1903 and 1923 sets couple to each other | not established |
| `london-underground/br-cl485.dat` | Class 485 was ex-London Underground 1923 tube stock ("Ex-LU 1923 tube stock" in the Southern Electric Group's list), so it kept the Ward coupler [LITERATURE:https://sremg.org.uk/proto/otherdir.shtml]† | couples only within itself | consistent |
| `narrowgauge/fr-*.dat`, `whr-*.dat` | Ffestiniog and North Wales Narrow Gauge Railways choppers were "not entirely compatible" [LITERATURE:https://www.festipedia.org.uk/wiki/Coupling] | many files use `any` | the lists treat two different choppers as interchangeable |
| `trams/metrolink-t86-*.dat` | T68a trams "were only worked as single units". No source I read names a Metrolink "T86" [UNVERIFIED] | T86 and T68A couple to each other | unverified |

## 6. Recommended categories

### 6.1 The nine categories

| No. | Name | What it is |
|---|---|---|
| 0 | `drawhook` | a drawhook with side buffers, carrying three-link, instanter or screw links |
| 1 | `knuckle` | a 10A-profile knuckle coupler head: drophead buckeye, Alliance, Swinghead |
| 2 | `bsi` | BSI Compact coupler, 925 mm |
| 3 | `tightlock` | Tightlock coupler, EMU type, 925 mm |
| 4 | `dellner` | Dellner latch-type coupler (types 10 and 12) |
| 5 | `scharfenberg` | Scharfenberg latch-type couplers (types 330 and 10) and the AAR-type head of Class 458 |
| 6 | `tube_auto` | the automatic couplers of London Underground, Docklands Light Railway and the pre-1948 electric railways (Ward, Wedgelock, Metropolitan buckeye, Cowhead, link and pin, and the Mersey and Lancashire & Yorkshire electric cars) |
| 7 | `semi` | semi-permanent couplers used only inside a fixed formation: bar couplers, Mk4 Tightlock (997 mm), centre buffer and three-link |
| 8 | `off_gauge` | narrow-gauge, tram and maglev couplers of every kind |

### 6.2 Face declarations

Each row is one kind of face. Braces list the categories in the set.

| Face | provides | requires | requires any |
|---|---|---|---|
| Drawhook | {0} | {0} | none |
| Drophead knuckle (Mk1 to Mk3 coaches, 1920s LNER and Southern corridor stock, first-generation EMU unit ends, locomotives 33/1, 73, 90/0 and 91) | {1, 0} | none | {1, 0} |
| Fixed knuckle (Alliance on Class 43 inner ends, Mk3 HST trailers and some EMU intermediate ends; HTA hopper) | {1} | {1} | none |
| Swinghead knuckle (Class 66/0, Class 67) | {1, 0} | none | {1, 0} |
| BSI; Tightlock; Dellner; Scharfenberg; `tube_auto`; `semi`; `off_gauge` | {n} | {n} | none |
| Class 43 cab end | none | {15} | none |

The drophead row is the "buckeye plus screw" face: it offers both categories and needs either. Category 15 is a reserved bit, not a tenth category: no face provides it, so the Class 43 cab end accepts no neighbour, and no neighbour that requires a category accepts it.

**The one liberty the nine-category set takes.** The 1996 Code of Practice allows an instanter-fitted vehicle beside a dropped buckeye only "by an emergency screw coupling", and says such cases are to be avoided; no source I read describes a three-link vehicle's links being placed on a buckeye hook. On a strict reading of "without any adapter or special fitting", a three-link or instanter face and a drophead knuckle face do not stand together. Distinguishing them needs one more category, `screw` (number 9), provided only by drawhooks that carry a screw link. Then three-link and instanter faces provide {0} and require {0}; screw faces provide {0, 9} and require {0}; drophead and swinghead faces provide {1, 0, 9}, require none and require any of {1, 9}. The nine-category set treats those two cases alike, as a join that is physically possible in restricted circumstances with the emergency screw coupling.

### 6.3 Compatibility matrix

"Yes" means the faces can be joined with no adapter; "convert" means the knuckle head is lowered and the buffers extended, the normal way of attaching a buckeye vehicle to a screw-fitted one; "no" means no direct joining.

| | drawhook | drophead | fixed knuckle | swinghead | bsi | tightlock | dellner | scharfenberg | tube_auto | semi | off_gauge |
|---|---|---|---|---|---|---|---|---|---|---|---|
| drawhook | yes | convert | no | convert | no | no | no | no | no | no | no |
| drophead | convert | yes | yes | yes | no | no | no | no | no | no | no |
| fixed knuckle | no | yes | yes | yes | no | no | no | no | no | no | no |
| swinghead | convert | yes | yes | yes | no | no | no | no | no | no | no |
| bsi | no | no | no | no | yes | no | no | no | no | no | no |
| tightlock | no | no | no | no | no | yes | no | no | no | no | no |
| dellner | no | no | no | no | no | no | yes | no | no | no | no |
| scharfenberg | no | no | no | no | no | no | no | yes | no | no | no |
| tube_auto | no | no | no | no | no | no | no | no | yes | no | no |
| semi | no | no | no | no | no | no | no | no | no | yes | no |
| off_gauge | no | no | no | no | no | no | no | no | no | no | yes |

### 6.4 What was merged, and what cannot be detected

The number of mutually incompatible interfaces in the inventory exceeds sixteen, so nine categories are a merge. Each merge needs the partner lists kept on the vehicles named, because a face with a list is decided by that list.

| Merge | Pairings the merge cannot detect | Partner lists to keep |
|---|---|---|
| Three-link, instanter and screw link in `drawhook` | three-link and instanter vehicles beside a dropped knuckle, which the 1996 Code of Practice allows only with an emergency screw coupling (see §6.2) | none |
| Drophead buckeye, Alliance and Swinghead in `knuckle` | none that are certain; Swinghead to buckeye is "potential" only | none |
| Dellner types 10 and 12, and the 390's "non-standard" height | 333 against 350; 800 and 801 against type 12 stock; 390 against other Dellner stock | 332, 333, 390, 800, 801 |
| Scharfenberg types 330 and 10 and the AAR-type head | 175, 180 and 460 against 332, 458 and 373 | 175, 180, 332, 373, 458, 460 |
| Ward, Wedgelock, Metropolitan, Cowhead and link-and-pin in `tube_auto` | every stock change on the Underground: 1906 stock against 1938 stock, 1938 against 1973, Metropolitan against District | all `london-underground/` vehicles, the Docklands Light Railway, Mersey, Lancashire & Yorkshire, NER and LNER Tyneside, Liverpool Overhead |
| Bar couplers and Mk4 Tightlock in `semi` | intermediate ends of different units | all unit vehicles with intermediate ends |
| All narrow-gauge, tram and maglev couplers in `off_gauge` | Ffestiniog against Welsh Highland; Talyllyn screw against Ffestiniog chopper; every tram system against every other | all `narrowgauge/`, `trams/` and `maglev/` vehicles |
| Cross-waytype pairs | none arise, because the assembler admits only one waytype | none |

If the narrow-gauge, tram and maglev waytypes are to be kept apart, `off_gauge` can be split into three categories later; the other merges cannot be split without exceeding nine.

### 6.5 Assignment of inventory groups to faces

| Group | Unit end or outer face | Intermediate faces |
|---|---|---|
| Steam locomotives and tenders, and the diesel and electric locomotives that SD001 lists with screw coupling | `drawhook` [UNVERIFIED for steam locomotives: no source read lists their fittings, and the LNER A1, A3 and A4 tenders below are the known exception] | not applicable |
| LNER A1, A3 and A4 tenders | drophead knuckle at the rear end (forum evidence, §3.2) | not applicable |
| Locomotives 33/1, 73, 90/0 and 91 | drophead knuckle | not applicable |
| Class 43 | fixed knuckle at the inner end; unconnectable at the cab end | not applicable |
| Classes 66/0 and 67 | swinghead knuckle | not applicable |
| Class 57 (the pakset object is liveried for First Great Western, which points to 57/3 [UNVERIFIED]) | `dellner` if 57/3 | not applicable |
| Locomotives 68, 69, 70, 88, 93 and 99 | not established | not applicable |
| Pre-1923 coaching stock other than the Gould-fitted sets in §3.2; all LMS stock; all Great Western stock | `drawhook` | `drawhook` |
| LNER main-line corridor stock built from 1924, Southern corridor stock built from 1925, Pullman cars of that period and the Great Western buckeye sets of 1923 and 1924 | drophead knuckle at inner ends; `drawhook` at the outer end where the vehicle has only one buckeye end | as the outer faces |
| Mk1, Mk2, Mk2a, Mk3, Mk3a and the Mk3 DVT | drophead knuckle at both ends | drophead knuckle |
| Mk2 DBSO | `drawhook` at the cab end; drophead knuckle at the other | not applicable |
| Mk4 DVT | drophead knuckle at the non-gangwayed end; `semi` at the inner end | not applicable |
| Mk4 coaches | `semi` | `semi` |
| Mk5a | not established | not established |
| First-generation units 101, 104, 110, 114, 117, 120, 121, 128 and the Derby Lightweights | `drawhook` | `semi` (not established) |
| Class 123 | `knuckle`; whether drophead was not established | `semi` (not established) |
| Classes 202 and 205 | drophead knuckle | fixed knuckle |
| First-generation electric units 302 to 305, 308 to 310, 312, 325, 410 to 423, 430, 442, 491, 499, 501 and 506 | drophead knuckle | fixed knuckle on 310, 312, 411, 412, 421 and 423; `semi` on 325 and 442 (bar couplers); not established on the others |
| Southern and London & South Western electric units built before 1951 | `drawhook` on the suburban units ("On cab ends there was the usual central drawhook with side buffers") [LITERATURE:https://www.bloodandcustard.com/SR-2BIL.html]†; not established on the corridor units | `semi` |
| 141 as built (`br-141-0-*`); 313 to 323; 334; 357; 365; 455; 456; 465; 507; 375 as built | `tightlock` | `semi` |
| 141 from 1988-89 (`br-141-1-*`); 142; 144; 150; 153; 156; 158; 159; 165; 166; 170 | `bsi` | `bsi` where fitted at all ends, otherwise `semi` |
| 175; 180; 332; 373; 458; 460 | `scharfenberg` | `semi` |
| 185; 220; 221; 222; 333; 345; 350; 360; 375 after conversion; 376; 378; 379; 380; 385; 387; 390; 444; 450; 700; 707; 710; 717; 720; 730; 769 | `dellner` (not established for 185, 378, 379, 380, 387, 700, 707 and 769) | `semi` |
| Classes 139, 210, 251, 331, 374, 395, 397, 195, 196, 800 and 801 | not established | not established |
| Freight wagons except the HTA hopper | `drawhook` | `drawhook`; `semi` for bar-coupled rakes |
| HTA hopper | fixed knuckle | not applicable |
| London Underground stock from 1936 onwards, Class 483, Docklands Light Railway, Metropolitan and District electric stock, Mersey, Lancashire & Yorkshire, NER and LNER Tyneside, Liverpool Overhead | `tube_auto` | `semi` |
| Metropolitan and District steam-era stock | `drawhook` | `drawhook` |
| Narrow-gauge, tram and maglev vehicles | `off_gauge` | `off_gauge` |

## Open questions

1. When each company adopted the screw coupling for passenger stock, and when the three-link ceased to be standard for passenger stock.
2. The first use in Britain of a buckeye-pattern coupler, and the makes of the South Eastern 1897 and Mersey 1903 couplers.
3. Whether the LMS ever fitted buckeyes (a forum post names three Royal twelve-wheelers), and which pre-grouping companies other than those in §3.2 used automatic couplers.
4. The year British Railways adopted the buckeye as standard for new passenger stock; which early Mk1 vehicles were built with screw couplings; which TOPS-coded vans and brakes had screw against buckeye.
5. The Mk3 DVT front end: drawhook or drophead buckeye (SD001 against CoP §A2).
6. The instanter's first railway use and its introducing company (patent 1907 against "patented in the 1890's" and "over forty years ago" in 1964).
7. The coupler used inside first-generation multiple units, and whether the Swindon sets' buckeye was a drophead.
8. The unit-end and intermediate couplers of each Southern Railway electric unit (4-COR, 4-GRI, 6-PAN, 6-PUL, 5-BEL, 6-CITY, 2-PUL, 4-LAV, 2-NOL, 2-HAL, 4-SUB and the London & South Western units), and of Classes 307, 501 and 506.
9. Couplers of Classes 139, 185, 210, 251, 331, 374, 378, 379, 380, 387, 395, 397, 195, 196, 700, 707, 710, 717, 720, 730, 769, 800, 801 and Mk5a, and of locomotives 68, 69, 70, 88, 93 and 99; whether Dellner type 10 can meet type 12; the Class 390 coupler height.
10. Dates of the Tightlock to Dellner conversions on Classes 375 and 376, and the coupler of Class 376 as built.
11. Whether Class 332 can couple to 333; whether 175 couples to 180; whether 220, 221 and 222 couple to one another; whether the Class 150 prototypes were modified to work with later BSI units.
12. The coupler and multiple-working ability of every London Underground stock before 1936 other than the Ward and link-and-pin patterns, and whether any two stocks can couple across types.
13. The couplers of the Docklands Light Railway and of the Mersey, Lancashire & Yorkshire and Liverpool Overhead electric stock, and whether the Metropolitan coupler was compatible with the Ward.
14. Which wagon types carried buckeye, AAR, bar or low-height screw couplers; the standard coupler for air-braked wagons; the date the three-link was phased out.
15. Narrow gauge: the couplers of the Corris, Vale of Rheidol, Lincolnshire Coast, Ashover, Bowland Forest and slate quarry stock; the Ffestiniog Ashbury, Sentry and Barn stock; the Welsh Highland Pullman; whether a chopper can meet hook-and-link or a standard-gauge screw link.
16. Trams: the fitting between a historic tram and its trailer; the couplers of Edinburgh, Nottingham, Sheffield Supertram, Croydon Variobahn, Blackpool Centenary and Flexity 2; the coupling of the Progress Twin cars; whether any Metrolink "T86" existed.
17. Maglev: the couplers of the Birmingham and Transrapid vehicles.
18. The drawhook height above rail on British stock; the buffer centres of the North Eastern Railway's Gould-fitted coaches (1143 mm or 1067 mm); whether non-standard buffer centres ever prevented coupling.
19. Which inventory files hold the buckeye-fitted coaching stock of the LNER, Southern and Pullman periods, and of the pre-1923 Gould-fitted sets.
20. Whether the engine's in-field coupling code can place vehicles of different waytypes in one consist.
