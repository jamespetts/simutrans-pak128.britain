---
status: draft
verified: none
---
# Auxiliary services by pakset vehicle family: steam heat and electric train supply (round 2)

**Covers**: the position of each vehicle family in `New/trains/`, `New/london-underground/` and
`New/narrowgauge/` on steam heating apparatus, through steam pipes, electric train supply and electric train
heating, and which locomotives and multiple units could supply those services. This file updates and corrects
[research-auxiliaries.md](research-auxiliaries.md), which established the adoption dates and recommended that
both services be recorded as services a vehicle provides rather than as requirements on its neighbours.

## 1 Method and the meaning of the table

- The inventory was read on 2026-12-20 with `py -3` from `ai/temp/rail-inventory.csv`: 2,391 rail vehicles in
  1,056 `.dat` files, of which 875 files are in `trains/`, 60 in `london-underground/` and 53 in
  `narrowgauge/`. The `.dat` files hold no heating data except one comment in `trains/mersey-emu.dat`
  ("Unheated with hard plywood seats in third class").
- The table has one row for each pakset family. A family is one `.dat` file where the file models a distinct
  build, and a set of files where the files share one build and one answer and differ only in accommodation or
  in the position of the brake compartment. Where several files share a row, the file names are given as a
  pattern with the number of files, so that no file is left without a position.
- Terms in the table:
  - **steam**: the vehicle is heated by steam from the train and passes the pipe to the next vehicle.
  - **steam through**: the vehicle carries the train pipe and is not itself heated.
  - **electric**: the vehicle uses electric train supply or electric train heating from the train.
  - **electric through**: the vehicle passes the electric supply on and does not use it.
  - **provider**: a locomotive or multiple-unit vehicle that supplies the service to its train.
  - **both**: steam and electric. **neither**: no steam pipe and no electric train supply jumper.
  - **not established**: no source was found that states the fitment for that family.
- "Year from" is the year the service applies to the family from. A year taken from a company adoption date is
  not evidence that a particular build was fitted in that year; the Evidence column records that difference.
- Evidence strength: **class-level** means a source states the fitment for the build or vehicle type the file
  models; **company-level** means a source states the company's standard or adoption date and the family is
  assigned on that basis; **none** means no source was found.
- Tags: `[LITERATURE:<url>]` for a published page; `[UNVERIFIED]` for inference of mine. A statement carried
  from the first report whose page was not read again in this pass is marked "(round 1)".
- The pakset introduction and retirement dates are stated for orientation only; they are not evidence.

## 2 Company adoption dates for steam heating: what this pass added

| Company | Date | What the source states | Source |
|---|---|---|---|
| Great Western | 1892 to 1902 (drawings); 1893 (adoption) | Swindon drawings: "Steam heating arrangement on corridor train" 1892/11; "Arrangement of valve for heating apparatus (steam) on engine" 1893/08; "Arrangement of steam heating apparatus on corridor train" 1894/05; "Position of steam pipes on engine & carriages" 1898/11; "Great Western, Midland & Gold Car companies: steam heating connections between carriages" 1902/11; "Arrangement of steam heating for carriages" 1919/12 | [LITERATURE:https://www.railwaymuseum.org.uk/sites/default/files/2022-05/2022-04-26%20Swindon%20C%26W%20Drawings%20List%20pt%202.pdf] |
| Great Western | 1893 | "Steam heating of carriages was introduced" (round 1) | [LITERATURE:http://www.greatwestern.org.uk/m_in_gwr_history3.htm] (round 1) |
| Great Western | 1946 and 1949 | "Arrangement & detail of steam heating Hawksworth carriages" 1946/02; "Arrangement & details of steam heating, train pipe: non-corridor brake 3rd class carriage" 1949/04 | Swindon list, as above |
| Midland | 1901 (Pullman cars); 1902 (joint drawing); 1914 to 1915 (Plaistow drawings) | "Arrangement of Steam Heating on Bullion Vans" 1914/04/27 and "Arrangement of Steam Heating on 4 Wheeled Pass Lugg Van" 1914/05/11; "Arrangement of Direct Steam Heating for No.2800 First Class Saloon" 1915/05/29; the 1902 drawing above names the Midland company | [LITERATURE:https://www.railwaymuseum.org.uk/sites/default/files/2018-03/Plaistow%20Drawings%20List.pdf] |
| London & North Western | 1900 to 1905 | Wolverton drawings 5705 (23/11/1900) and 8425 (14/12/1905) (round 1); the drawing list was seen again in this pass | [LITERATURE:https://www.railwaymuseum.org.uk/sites/default/files/2018-07/Wolverton-Archive-Carriage-Wagon-Drawings-List-WOLV_3_2.pdf] |
| Great Eastern | by 1923 main line and suburban | "By Grouping passengers were able to enjoy in the latest well upholstered main line carriage electric lighting, steam heating and corridors"; suburban stock "were provided with heating and electric lighting" | [LITERATURE:https://gersociety.org.uk/rolling-stock/carriages/developments] |
| Great Eastern | 1904 main line; 1910 resolution; 1921 suburban | Dates from the same page as read in the first pass (round 1) | as above |
| Great Northern | 1911 | Doncaster-built suburban twin sets of 1911 were steam heated (round 1); the GNR invalid saloon was "heated by the non-storage steam heaters" (round 1) | [LITERATURE:https://steamindex.com/locomag/locomag17.htm] |
| London, Brighton & South Coast | 1908 (locomotive arrangement); 1911 (apparatus drawing) | Brighton Works drawing B6928, 18/02/1908, "Steam Heating Arrangement, Class H"; B6930, 21/09/1914, "Wrought Iron Details for Steam Heating Gear"; Wolverton drawing G14, 29/11/1911, "Pintsch low pressure steam heating apparatus" | [LITERATURE:https://www.railwaymuseum.org.uk/sites/default/files/2018-04/Southern%20Railway%20Locomotive%20Microfilm%20List.pdf] and the Wolverton list above |
| Lancashire & Yorkshire | 1917 | "Instructions as to Heating of Trains" (April 1917) (round 1) | [LITERATURE:https://lyrs.org.uk/new/wp-content/uploads/2022/04/Document_1917_Heating_Of_Trains.pdf] |
| London, Tilbury & Southend | none found for steam | Plaistow list holds "Electric Heater Stand" 1912/07/29 and "System of Heating Lighting & Ventilating For Railway Cars" 1909/08/11; no steam heating drawing is dated before the Midland drawings of 1914 | Plaistow list, as above |
| South Eastern & Chatham | March 1914 (royal saloon only) | Royal Saloon 1R: "Steam Heating: March 1914 fitted with steam heating apparatus"; an undated Ashford drawing is titled "Detail of fastening for coupling ball, for carriages with wood underframe and fitted with steam heating" | [LITERATURE:https://sremg.org.uk/coach/coupe/coupe_se07.pdf] and [LITERATURE:https://www.railwaymuseum.org.uk/sites/default/files/2018-05/Southern-Railway-Carriage-Wagon-Drawings-List.pdf] |
| North Eastern | none found | The LNER drawing list holds Doncaster and York "N" series drawings from 1929 to 1932 for main steam pipes, steam heater regulators and steam heating controls, not North Eastern dated ones | [LITERATURE:https://www.railwaymuseum.org.uk/sites/default/files/2019-01/London%20%26%20North%20Eastern%20Carriage%20and%20Wagon.pdf] |
| Great Central | none found | - | - |
| London & South Western | by 1935 | Invalid saloons "fitted with the latest arrangement of steam heating" (round 1) | [LITERATURE:https://railwaywondersoftheworld.com/invalids.html] |
| LMS | 1924 (drawing) | Plaistow drawing 2574, 03/07/1924, "Bogie Corridor Carriages 50'-0 x 9'-0 Steam Heating Arrangement Third Brake"; an LMS coach was "converted to Steam Heat Boiler Van in 1960" | Plaistow list and [LITERATURE:https://rcts.org.uk/wp-content/uploads/CommercialGroupinglmsr202601.pdf] |
| Southern | 1923 to 1935 (locomotives and sets); 1959 to 1965 (electric fittings) | Eastleigh drawings "Steam Heating Arrangement: Tender", "Steam Heating Arrangement Class T9, K10, L11" (11/09/1923), "Steam Heating Arrangement, Class H15 & Eng No 335" (17/02/1925); "Re-arrangement of driver's seat, partition & steam heating in No 380 push & pull set" (23/10/1935); 1959 drawings for electric heaters in "SR steam stock"; "Electric heating of loco hauled trains, first used on VEU Nos 7869 & 7957" (01/09/1965) | Southern microfilm list and Southern carriage list, as above |
| British Railways | 1955 season | North Eastern Operating Area General Appendix of 1955 (round 1) | [LITERATURE:https://docslib.org/doc/8229713/no-supplement-general-north-eastern-operating] |

## 3 What supplied the services

### 3.1 Steam locomotives

- Great Western locomotives carried a steam heating apparatus: "In the case of the G.W.R. this is known as the
  Mason's valve ... On tank locomotives, they were provided with connections to the stock at both ends. Larger
  tender locomotives were intended to pull trains only in the forward direction, so the gear was only fitted to
  the rear of the tender. They tended not to be fitted to freight only engines".
  [LITERATURE:https://didcotrailwaycentre.org.uk/article.php/490/going-loco-december-2021]
- A British Railways Standard Class 7 locomotive carried the apparatus: a "carriage warming pressure reducing
  valve" on the firebox top and "train pipes at both ends of the loco/tender" (photographed captions).
  [LITERATURE:http://www.fraserker.com/winson/britannia_pix/page_02.htm]
- The Lancashire & Yorkshire instructions of 1917 refer to engines "which are fitted with heating apparatus",
  which implies that not every engine was fitted (round 1).
- The LBSCR and Southern drawings listed in section 2 are locomotive-side steam heating arrangements.
- Metropolitan Railway steam locomotives on the Extension line supplied steam to the Dreadnought trains
  "through a valve operated by the driver" (section 4, London Underground).
- Whether the Great Northern, London & North Western, Midland, Great Eastern, North Eastern, LMS, LNER and
  SECR locomotives in the pakset carried the apparatus as built is not established.

### 3.2 Diesel locomotives

The RCTS list of locomotives fitted with steam heat generators gives the following for the pakset's classes;
removal years are as stated there. [LITERATURE:https://rcts.org.uk/features/diesel-dilemmas/steam-heat-generators/]

| Pakset class | Fitment as built | Removals |
|---|---|---|
| `BR-Class21`, `BR-Class28`, `BR-Class29` | whole class, Spanner Mark I | - |
| `BR-Class31` | whole class, Spanner Mark I | removals listed to December 1982 |
| `BR-Class35` | whole class, Stone-Vapor or Spanner Mark III | - |
| `BR-Class41` | whole class, Spanner Mark I | - |
| `BR-Class52` | whole class, Spanner Mark III | - |
| `BR-Class55` | whole class, Spanner Mark II | - |
| `BR-Class24` | all built with Stone-Vapor, with a query over D5002 to D5006 | D5102 to D5111 in 1966 |
| `BR-Class25` | D5176 to D5178, D5183 to D5237, D7568 to D7597 | D7592 in about 1973 |
| `BR-Class26` | all built with Stone-Vapor | D5300 to D5306 in 1967 |
| `BR-Class27` | D5347 to D5369 and D5379 to D5415 | twelve locomotives in 1973 to 1976 when fitted with electric train supply |
| `BR-Class37` | D6700 to D6938 built with Clayton; D6947 and D6960 to D6968 fitted in 1967 to 1968 | D6755 to D6938 in about 1964; D6701 to D6710 in 1967 to 1968 |
| `BR-Class40` | part Stone-Vapor, part Clayton | removals listed to May 1980 |
| `BR-Class45` | D1 to D165 Stone-Vapor, D166 to D193 Spanner Mark III | D1 to D10 in 1962; the fifty that became Class 45/1 in 1973 to 1975 |
| `BR-Class47` | four build groups, Spanner Mark III, Stone-Vapor and Clayton | from the locomotives that became Class 47/4 when electric train supply was fitted |
| `BR-Class15` | not in the RCTS list | four locomotives converted to electric pre-heating units from 1969 (Model Rail article, section 3.3) |
| `BR-Class09`, `BR-Class16`, `BR-Class17`, `BR-Class20`, `BR-Class30`, `BR-Class56`, `BR-Class58`, `BR-Class60`, `BR-Class62`, `BR-Class66`, `BR-Class69`, `BR-Class70`, `SR-1-Co-Co-1` | not in the RCTS list | - |
| `SR-CC` | the RCTS "Class 70" entry covers 20001 to 20003 and states "All fitted. However, references differ as to when and type fitted"; the pakset's `SR-CC`, an electric locomotive built 1941 to 1945, is taken to be of that class [UNVERIFIED] | not established |

The same page records that official notifications and physical fitment disagreed, and that equipment was
often isolated rather than removed.

### 3.3 Electric and mixed-traffic locomotives

- "The class 33s, 71s, 73s and 74s were all fitted with ETH equipment from new. ... Classes 81-85 were
  ETH-fitted from new, although unable to heat air-conditioned stock owing to the incompatible earthing of
  their main transformer windings. The later classes 86 and 87 rectified this issue. ... The first 20 Class
  47s (D1500-1520) were built as dual-heat engines ... by August 1973 some 112 engines had been converted to
  ETH or dual-heat operation."
  [LITERATURE:https://pocketmags.com/pt/model-rail-magazine/sep-24/articles/heat-on]
- The RCTS list records Bastian & Allen electrically heated steam boilers on Class 76 (E26000, E26020,
  E26046 to E26057) and on all seven Class 77 locomotives, which are the pakset's `LNER-ClassEM1` and
  `LNER-ClassEM2` (section 3.2 source).
- A Mark 4 rake takes "a separate ETS winding on the main transformer of an electric locomotive or from an ETS
  alternator or generator on a diesel electric locomotive", at 750 V to 1,050 V, from a Class 91.
  [LITERATURE:https://www.steane.com/images/documents/GEC%20ALSTHOM/Mark%20IV%20Coaches%20for%20British%20Rail%20Intercity.pdf]
- The Class 90 has "a train heating index of 95"; the electric train supply jumper cables were removed from
  90126 to 90150 for freight use. [LITERATURE:https://www.railmagazine.com/features-1/the-many-ups-and-downs-of-br-s-class-90-locomotive]
- The Class 67 "supplied up to 300 hp for train heating and air-conditioning as required".
  [LITERATURE:http://www.nwrail.org.uk/c67.htm]
- The Class 68 supplies 900 V DC to Mark 5A coaches; a Class 92's Electric Train Heat supply required
  modification to power Mark 5 systems. [LITERATURE:https://www.railmagazine.com/news/fleet/first-transpennine-express-mk-5as-arrive-in-uk-1]
  [LITERATURE:https://www.modernrailways.com/article/new-stock-usher-world-class-sleeper-service]
- No source was found for electric train supply on `BR-Class57`, `BR-Class88`, `BR-Class89`, `BR-Class93` or
  `BR-Class99`; the Class 93 "is also designed to haul passenger stock".
  [LITERATURE:https://www.railengineer.co.uk/posts/page/125/]

### 3.4 Multiple units

- Southern third-rail units: "a motor-generator that provided current at 70V for all auxiliary circuits except
  the heating, which worked at 660V from the third rail supply" (4-COR).
  [LITERATURE:https://www.southernelectric.org.uk/preservation/4-cor-history/]
- Metropolitan electric stock: "Power for lighting and heating could be obtained through the power train line
  provided to connect the 600-volt supply on the motor car throughout the train."
  [LITERATURE:https://www.lurs.org.uk/_files/ugd/98da3e_a6b0b2d894aa46af92f40889be234ab4.pdf]
- Alternating-current units: "The electric heating supply is taken from the main transformer auxiliary winding
  at a voltage ranging from 175 V to 315 V" (Class 312, a design based on the Class 310).
  [LITERATURE:https://www.steane.com/images/documents/GEC%20Traction/25kV%20&%206k25V%2050Hz%20Express%20Multiple%20Unit%20Trains%20BR%20Class%20312.pdf]
- Diesel multiple units: each vehicle carries a diesel-fired warm-air heater with its own fuel and control
  (round 1). [LITERATURE:https://www.railcar.co.uk/technology/heaters/principles]
- No multiple unit in the pakset takes steam heat from a separate vehicle (round 1). The train heating vans
  listed by the RCTS (44401 to 44420, DS70185 to DS70191, DW123821, DE321071 to DE321078 and others) are not
  in the pakset.

## 4 Family table

| Family (file; name stem) | Pakset dates | Steam heat | Electric supply | Both | Neither | Year from | Evidence | Source |
|---|---|---|---|---|---|---|---|---|
| **Hauled stock built before steam heating existed** | | | | | | | | |
| `trains/lmr-4wheel-*.dat` (9 files), `trains/l&s-*.dat` (3), `trains/gjr-*.dat` (3), `trains/mcr-4wheel-*.dat` (2), `trains/b&djr-*.dat` (2), `trains/lbr-4wheel-open-second.dat`, `trains/4wheel-open-third.dat`, `trains/4wheel-stanhope.dat`, `trains/6wheel-stanhope.dat`, `trains/6wheel-parliamentary.dat`, `trains/stagecoach-rail.dat`, `trains/wagon-passenger.dat`; stems `LMR-4Wheel-*`, `l&s-*`, `gjr-*`, `mcr-*`, `b&djr-*` | 1826 to 1859 | no | no | no | yes | as built | company-level (general history) | steam heating supplied by the locomotive appeared on British built coaches in the 1880s (round 1) [LITERATURE:https://www.igg.org.uk/gansg/1-hist/hist-d.htm] |
| **Four- and six-wheel stock, 1850 to 1918** | | | | | | | | |
| `trains/4wheel-1850s-*.dat` (6 files), `trains/4-wheel-1860s.dat`, `trains/4wheel-1870s.dat`, `trains/4-wheel-1870s-sub.dat`, `trains/brake-6w-15t.dat`, `trains/milk-van.dat`; stems `4-wheel-*`, `4wheel-*` | 1850 to 1918 | not established | no | no | not established | not established | none | foot warmers and stoves into the 1890s and later (round 1); no source states when these builds were fitted |
| **Great Western** | | | | | | | | |
| `trains/gwr-6-wheel-carriages.dat`; `gwr-6-wheel-*` | 1872 to 1893 | not established | no | no | not established | not established | none | company adoption 1893 (section 2) |
| `trains/gwr-clerestory-bogie-arc-carriages.dat`; `gwr-bogie-clerestory-*` | 1881 to 1894 | not established | no | no | not established | not established | none | company adoption 1893 (section 2) |
| `trains/gwr-clerestory-corridor.dat`; `gwr-clerestory-corridor-*` | 1893 to 1908 | yes | no | no | no | steam 1893 | company-level | [LITERATURE:http://www.greatwestern.org.uk/m_in_gwr_history3.htm]; Swindon drawings, section 2 |
| `trains/gwr-clerestory-suburban.dat`; `gwr-clerestory-suburban-*` | 1894 to 1908 | not established | no | no | not established | not established | none | no Great Western suburban date was found |
| `trains/gwr-toplight-corridor.dat`; `gwr-toplight-corridor-*` | 1907 to 1923 | yes | no | no | no | steam 1907 | company-level | Swindon drawings 1892 to 1919, section 2 |
| `trains/gwr-toplight-non-corridor.dat`; `gwr-toplight-*` | 1908 to 1925 | not established | no | no | not established | not established | none | - |
| `trains/gwr-bow-ended-corridor.dat`; `gwr-bow-ended-corridor-*` | 1922 to 1951 | yes | no | no | no | steam 1922 | company-level | Swindon "Arrangement of steam heating for carriages" 1919, section 2 |
| `trains/gwr-bow-ended-non-corridor.dat`, `trains/gwr-bow-ended-non-corridor-60ft.dat`; `gwr-bow-ended-non-corridor-*` | 1925 to 1939 | not established | no | no | not established | not established | none | - |
| `trains/gwr-sunshine-corridor.dat`; `gwr-sunshine-corridor-*` | 1936 to 1951 | yes | no | no | no | steam 1936 | company-level | Swindon drawings, section 2 |
| `trains/gwr-hawksworth-corridor.dat`; `gwr-hawksworth-corridor-*` | 1944 to 1951 | yes | no | no | no | steam 1946 | class-level | Swindon "Arrangement & detail of steam heating Hawksworth carriages" 1946/02, section 2 |
| `trains/gwr-hawksworth-non-corridor.dat`; `gwr-hawksworth-non-corridor-*` | 1945 to 1951 | not established | no | no | not established | steam through on one 1949 brake third | class-level for the brake third only | Swindon "steam heating, train pipe: non-corridor brake 3rd class carriage" 1949/04, section 2 |
| `trains/gwr-non-cor-1930s.dat`; `gwr-non-cor-1930s-*` | 1937 to 1945 | not established | no | no | not established | not established | none | - |
| `trains/gwr-super-saloon.dat`; `gwr-super-saloon*` | 1931 to 1951 | yes | no | no | no | steam 1931 | company-level | Swindon drawings, section 2 |
| `trains/gwr-churchward-autotrailer.dat`, `trains/gwr-collett-autocoach.dat`, `trains/gwr-hawksworth-autocoach.dat`; `gwr-churchward-autotrailer`, `gwr-collett-autotrailer*`, `gwr-hawksworth-autocoach*` | 1906 to 1954 | not established | no | no | not established | not established | none | the supply side is established (GWR tank locomotives had steam connections at both ends, section 3.1); no source states the fitting on the trailers |
| **Midland** | | | | | | | | |
| `trains/mr-4wheel-1848*.dat` (2), `trains/mr-4wheel-composite.dat`; `mr-4wheel-*` | 1845 to 1851 | no | no | no | yes | as built | company-level (general history) | section 4, first row |
| `trains/mr-31ft-arc-carriages.dat`, `trains/mr-43ft-arc-carriages.dat`, `trains/mr-43ft-clerestory-carriages.dat`, `trains/mr-53ft-arc-carriages.dat`, `trains/mr-53ft-clerestory-carriages.dat`; `MR-31ft-arc-*`, `MR-clayton-*` | 1874 to 1897 | not established | no | no | not established | not established | none | Midland adoption dates are 1901 to 1903, after these builds (section 2) |
| `trains/mr-31ft-clerestory-carriages.dat`, `trains/mr-33ft-6-clerestory-carriages.dat`, `trains/mr-45ft-clerestory-carriages.dat`, `trains/mr-48ft-clerestory-carriages.dat`, `trains/mr-48ft-clerestory-corridor-carriages.dat`, `trains/mr-60ft-clerestory-carriages.dat`; `MR-31ft-clerestory-*`, `MR-48ft-clerestory-*` | 1896 to 1917 | yes | no | no | no | steam 1902 | company-level | the 1902 drawing for the Great Western, Midland and "Gold Car" companies and the 1914 to 1915 Plaistow drawings (section 2) |
| `trains/mr-48ft-arc-carriages.dat`, `trains/mr-50ft-arc-carriages.dat`, `trains/mr-54ft-clerestory-carriages.dat`, `trains/mr-54ft-clerestory-corridor-carriages.dat`, `trains/mr-54ft-eliptical-carriages.dat`, `trains/mr-54ft-eliptical-corridor-carriages.dat`, `trains/mr-65ft-clerestory-dining.dat`, `trains/mr-65ft-eliptical-dining.dat`; `MR-48ft-arc-*`, `MR-50ft-arc-*`, `MR-54ft-*`, `MR-65ft-*` | 1902 to 1924 | yes | no | no | no | steam 1902 | company-level | as above |
| **London & North Western** | | | | | | | | |
| `trains/lnwr-6wheel-radials.dat`, `trains/lnwr-8wheel-radials.dat`, `trains/lnwr-6wheel-30ft.dat`; `LNWR-6wheel-radial*`, `LNWR-8wheel-radial*`, `LNWR-6Wheel-*` | 1873 to 1916 | not established | no | no | not established | not established | none | Wolverton steam heating drawings begin in 1900 (section 2) |
| `trains/lnwr-42ft-cor.dat`, `trains/lnwr-50ft-cor.dat`, `trains/lnwr-57ft-cor.dat`; `LNWR-42ft-cor*`, `LNWR-50ft-cor*`, `LNWR-57ft-cor*` | 1893 to 1923 | yes | no | no | no | steam 1905 | company-level | Wolverton drawing 8425 of 1905, steam heating couplings between two corridor vehicles (section 2) |
| `trains/lnwr-42ft-non-cor.dat`, `trains/lnwr-45ft-non-cor-lav.dat`, `trains/lnwr-45ft-full-brake.dat`, `trains/lnwr-50ft-full-brake.dat`, `trains/lnwr-50ft-non-cor-arc.dat`, `trains/lnwr-50ft-non-cor-eliptical.dat`, `trains/lnwr-54ft-non-cor.dat`, `trains/lnwr-57ft-non-cor-lav.dat`, `trains/lnwr-57ft-non-cor.dat`; `LNWR-42ft-non-cor-*`, `LNWR-45ft-*`, `LNWR-50ft-non-cor-*`, `LNWR-54ft-non-cor-*`, `LNWR-57ft-non-cor-*` | 1893 to 1924 | steam through on guards vans and brake vehicles | no | no | not established | steam through 1900 | class-level for guards vans | Wolverton drawing 5705 of 1900, "consolidated steam heating as applied to guards vans" (round 1, drawing list seen again) |
| `trains/lnwr-60ft-6in-diner.dat`, `trains/lnwr-60ft-6in-diner-non-clerestory.dat`, `trains/lnwr-dining-twin.dat`; `LNWR-60ft-6in-diner*`, `LNWR-50ft-6in-diner-twin-*` | 1893 to 1923 | yes | no | no | no | steam 1905 | company-level | company-level only; no drawing was found for the dining cars |
| **Great Eastern and South Eastern & Chatham** | | | | | | | | |
| `trains/teak-clerestory-*.dat` (6 files); `Teak-Clerestory-*` | 1896 to 1913 | yes | no | no | no | steam 1904 (main line); 1910 (new main-line stock) | company-level | [LITERATURE:https://gersociety.org.uk/rolling-stock/carriages/developments] (round 1 dates; page re-read for the grouping statement) |
| `trains/secr-utility-van.dat`; `secr-utility-van` | 1919 to 1928 | not established | no | no | not established | not established | none | the SECR royal saloon was fitted in March 1914 (section 2), which does not establish a date for ordinary stock |
| **Great Northern** | | | | | | | | |
| `trains/gnr-6wheel-*.dat` (6 files); `GNR-6Wheel-*` | 1876 to 1909 | not established | no | no | not established | not established | none | the Great Northern date of 1911 is later than most of these builds (section 2) |
| `trains/gnr-clerestory-cor.dat`, `trains/gnr-howlden-bogie.dat`, `trains/gnr-gresley-cor.dat`, `trains/gnr-non-cor-elliptical.dat`, `trains/gnr-suburban-4wheel.dat`; `gnr-clerestory-cor-*`, `gnr-howlden-bogie-*`, `gnr-gresley-cor*`, `gnr-non-cor-*`, `gnr-suburban-4wheel-*` | 1895 to 1925 | yes | no | no | no | steam 1911 | company-level | [LITERATURE:https://steamindex.com/locomag/locomag17.htm] (round 1) |
| **London, Brighton & South Coast** | | | | | | | | |
| `trains/lbscr-20ft.dat`, `trains/lbscr-4wheel-*.dat` (7 files), `trains/lbscr-6wheel-carriages.dat`, `trains/lbscr-parliamentary-carriages.dat`, `trains/lbscr-non-cor-lav.dat`; `LBSCR-20ft-*`, `LBSCR-4Wheel-*`, `LBSCR-6Wheel-*`, `LBSCR-non-cor-lav*` | 1847 to 1907 | not established | no | no | not established | not established | none | LBSCR apparatus drawings date from 1908 and 1911 (section 2) |
| `trains/lbscr-sub-bogie-48ft.dat`, `trains/lbscr-sub-bogie-54ft.dat`, `trains/lbscr-balloon.dat`; `LBSCR-sub-bogie-*`, `LBSCR-balloon*` | 1894 to 1923 | yes | no | no | no | steam 1911 | company-level | Wolverton drawing G14 of 1911 (section 2); the block trains of 1898 to 1901 had "no form of carriage heating" as built (round 1) |
| `trains/lbscr-balloon-push-pull.dat`; `LBSCR-balloon-push-pull` | 1907 to 1920 | not established | no | no | not established | not established | none | - |
| **London & South Western** | | | | | | | | |
| `trains/lswr-6-wheel-*.dat` (3 files), `trains/lswr-42ft.dat`, `trains/lswr-44ft-full-brake.dat`, `trains/lswr-48ft-arc-*.dat` (3), `trains/lswr-48ft-lav.dat`, `trains/lswr-48ft-sub.dat`, `trains/lswr-48ft-fruit-and-parcels-brake.dat`, `trains/lswr-30ft-full-brake-6-wheel-elliptical.dat`; `lswr-6-wheel-*`, `lswr-42ft-*`, `lswr-48ft-*` | 1878 to 1904 | not established | no | no | not established | not established | none | no London & South Western adoption date before 1935 was found (section 2) |
| `trains/lswr-56ft-lav.dat`, `trains/lswr-56ft-sub.dat`, `trains/lswr-corridor.dat`, `trains/lswr-ironclads.dat`; `lswr-56ft-*`, `LSWR-corridor*`, `LSWR-Ironclad*` | 1903 to 1926 | yes | no | no | no | steam by 1935 | company-level | [LITERATURE:https://railwaywondersoftheworld.com/invalids.html] (round 1) |
| **London, Tilbury & Southend** | | | | | | | | |
| `trains/ltsr-4wheel.dat`, `trains/ltsr-6wheel.dat`, `trains/ltsr-bogie.dat`, `trains/ltsr-cor.dat`; `ltsr-*` | 1877 to 1914 | not established | not established | not established | not established | not established | none | Plaistow list, "Electric Heater Stand" 1912 (section 2) |
| **LNER** | | | | | | | | |
| `trains/lner-gresley-express-*.dat` (8 files), `trains/lner-standard-51ft.dat`, `trains/lner-qaud-art.dat`, `trains/lner-quint-art.dat`, `trains/lner-coronation-*.dat` (4 files); `LNER-Gresley-*`, `LNER-standard-51ft-*`, `LNER-quad-art-*`, `LNER-quint-art-*`, `LNER-Coronation-*` | 1921 to 1951 | yes | no | no | no | steam 1927 | company-level | LNER "Instructions for working the steam heating apparatus" 1927 (round 1) [LITERATURE:https://gersociety.org.uk/files-emporium-home/rr052-steam-heating-instructions-lner-1927]; LNER drawings 1929 to 1932 (section 2) |
| **LMS** | | | | | | | | |
| `trains/lms-period1-cor.dat`, `trains/lms-period3-cor.dat`, `trains/lms-non-cor.dat`, `trains/lms-coronation-scot.dat`, `trains/lms-push-pull.dat`; `LMS-period1-cor*`, `LMS-cor*`, `LMS-TPO`, `LMS-Mail`, `LMS-non-cor-*`, `lms-coronation-*`, `LMS-push-pull-*` | 1923 to 1959 | yes | no | no | no | steam 1924 | company-level | Plaistow drawing 2574 of 1924 (section 2) |
| **Southern Railway** | | | | | | | | |
| `trains/sr-maunsell-carriages.dat`, `trains/sr-bullied-corridor-carriages.dat`; `SR-Maunsell-*`, `SR-Bulleid-Express-*` | 1926 to 1951 | yes | yes, on converted vehicles | yes, on converted vehicles | no | steam 1926; electric 1959 to 1965 | company-level | Southern carriage drawings list, section 2; abbreviations "SH", "EH", "DH", "SRE", "UIC", "VBL" in [LITERATURE:https://sremg.org.uk/proto/BRSCarriages1_5.pdf] |
| `trains/sr-augmentation-trailers.dat`; `lbscr-48ft-augmentation-trailer-*`, `lbscr-54ft-augmentation-trailer-*` | 1916 to 1941 | not established | not established | not established | not established | not established | none | these trailers worked in three-coach electric units (pakset comment); no source was found for their heating |
| **Pullman cars** | | | | | | | | |
| `trains/pullman-open-platform.dat`; `pullman-open-platform-*` | 1874 to 1889 | not established | no | no | not established | not established | none | - |
| `trains/pullman-vestibule.dat`; `pullman-vestibule-*` | 1888 to 1908 | not established | no | no | not established | not established | none | Midland Railway Pullman sleeping cars of 1901 were "fitted with steam heating and oil gas lighting" (round 1) [LITERATURE:https://steamindex.com/locomag/locomag6.htm] |
| `trains/pullman-vestibule-12-wheel.dat`; `pullman-vestibule-12-wheel-*` | 1899 to 1908 | not established | no | no | not established | not established | none | as above |
| `trains/pullman-elliptical-8-wheel.dat`; `pullman-elliptical-8-wheel-*` | 1906 to 1924 | not established | no | no | not established | not established | none | as above |
| `trains/pullman-1908.dat`; `pullman-1908-*` | 1908 to 1924 | not established | no | no | not established | not established | none | - |
| `trains/pullman-k-type.dat`; `pullman-k-type-*` | 1923 to 1928 | yes | no | no | no | steam 1923 | company-level (Pullman Car Company drawings of 1923 and 1924) | "Boiler Connections" 1923/12; "Position of Saloon Heating Pipes. 1st & 3rd Class Cars" 1924/01; "Arrangement of Saloon Steam Heating Regulator"; "Arrangement of Steam Heating. Third Class Cars" [LITERATURE:https://www.railwaymuseum.org.uk/sites/default/files/2018-06/Pullman-car-company-drawings-list-0618.pdf] |
| `trains/pullman-1928.dat`; `pullman-1928-*` | 1928 to 1951 | yes | no | no | no | steam 1928 | class-level | "Steel Cars. Arrangement of Steam Piping for Westinghouse Heating Apparatus for 3rd Class Parlour Cars" 1928/08/23 and the Metropolitan-Cammell drawings 48580 to 48588 of 1928/06, same list |
| `trains/pullman-1951.dat`; `pullman-1951-*` | 1951 to 1961 | yes | no | no | no | steam 1951 | class-level | "Arrangement of Steam Heating for Pullman Cars" 1950/01/23 and "Arrangement of Steam Pipes for 1st Class Kitchen & Parlour Cars" 1951/01/22, same list; supplier list "Brake equipment and steam heating: Westinghouse Brake & Signal Co. Ltd." [LITERATURE:https://sremg.org.uk/coach/coupe/coupe_se12.pdf] |
| `trains/br-mk1-pullman.dat`; `BR-Mk1-PFP`, `BR-Mk1-PSP`, `BR-Mk1-PFK` | 1960 to 1966 | yes | yes, from conversion | yes, from conversion | no | steam as built 1960; dual 1968 to 1975 | class-level | "Pullman Car Co. Ltd. 1st & 2nd Class Cars. Steam Heating Pipes & Details" 1959/11/20, Pullman drawings list; "vacuum braked & steam heated Pressure Ventilation (PV) with Stones Equipment" [LITERATURE:https://sremg.org.uk/coach/coupe/coupe018.pdf]; "Dual brake & dual heat had been fitted by this date" (1975), "Into York Workshop for ... fitting of Air brake and Electrical heating" (1970) [LITERATURE:https://sremg.org.uk/coach/coupe/coupe_se13.pdf] |
| `trains/br-mk2-pullman.dat`; `BR-Mk2-PFP`, `BR-Mk2-PFK`, `BR-Mk2-PFB` | 1966 to 1977 | not established | not established | not established | not established | not established | none | the 1966 build predates the change to electric-only heating (section 4, Mark 2); dual is the expected answer [UNVERIFIED] |
| **British Railways standard hauled stock** | | | | | | | | |
| `trains/br-mk1-bfk.dat`, `br-mk1-bsk.dat`, `br-mk1-ck.dat`, `br-mk1-fk.dat`, `br-mk1-sk.dat`; `BR-Mk1-BFK-*`, `BR-Mk1-BSK-*`, `BR-Mk1-CK`, `BR-Mk1-FK`, `BR-Mk1-SK` | 1951 to 1963 | yes | yes, on converted vehicles | yes, on converted vehicles | no | steam as built 1951; electric by conversion, years per vehicle not established | class-level | "all mark 1 coaches were steam heated and vacuum braked when built, though some were subsequently converted to be air braked and electric heated" [LITERATURE:https://www.prestonanddistrictmrs.org.uk/articles/coaching-stock-in-the-eighties/]; "Vacuum brakes and steam heating were fitted as standard" [LITERATURE:https://www.auran.com/trainz/database/mk1coach.html] |
| `trains/br-mk1-bso.dat`, `br-mk1-fo.dat`, `br-mk1-rb.dat`, `br-mk1-rmb.dat`, `br-mk1-tso.dat`; `BR-Mk1-BSO-*`, `BR-Mk1-FO`, `BR-Mk1-RB`, `BR-Mk1-RMB`, `BR-Mk1-TSO` | 1952 to 1975 | yes | yes, on converted vehicles | yes, on converted vehicles | no | steam as built; electric by conversion | class-level | as above; "1963 Wolverton ... Vacuum braked & steam heated" [LITERATURE:https://www.midnorfolkrailway.co.uk/mark1carriages] |
| `trains/br-mk1-sub.dat`, `br-mk1-sub-cl.dat`, `br-mk1-sub-brake.dat`; `BR-Mk1-Sub`, `BR-Mk1-Sub-cl`, `BR-Mk1-Sub-Brake-*` | 1952 to 1969 | not established | no | no | not established | not established | none | the source pages for the suburban set describe no heating [LITERATURE:https://nnrailway.co.uk/portfolio-items/br-mark-1-suburban-set/] |
| `trains/br-mk1-bg.dat`; `BR-Mk1-BG` | 1951 to 2003 | not established | no | no | not established | not established | none | "few N.P.C.S. vehicles carried steam heating pipes" (round 1) [LITERATURE:https://www.lmssociety.org.uk/topics/npcs.shtml] |
| `trains/br-mk1-guv-b.dat`; `BR-Mk1-GUV` | 1956 to 1960 | steam through | electric through on some | no | no | steam through 1958; electric through not dated | class-level (1958 build) | "The GUVs were 'through piped' for use on steam heated services, although they were not themselves steam heated"; TOPS code NJV, "J" fitted for electrical train heating [LITERATURE:https://www.svrwiki.com/BR_94157_General_Utility_Van] |
| `trains/br-mk1-tpo.dat`; `BR-Mk1-TPO` | 1959 to 2003 | not established | no | no | not established | not established | none | "low-pressure steam heating pipes were provided in the vehicles once through braking and screw link couplings were introduced" (no year) [LITERATURE:http://irps-wl.org.uk/restoration-projects/british/lms-tpo/109-night-mail-museum/historic-mail]; in 1908 a TPO's "heating apparatus runs under and not through the vehicles" [LITERATURE:https://api.parliament.uk/historic-hansard/commons/1908/mar/26/irish-travelling-post-offices] |
| `trains/br-mk1-pos-rm.dat`; `BR-Mk1-POS` | 1959 to 2003 | not established | no | no | not established | not established | none | the RCTS lists the Post Office Sorting vans by lot without heating data [LITERATURE:https://rcts.org.uk/wp-content/uploads/preserved-coaches/2015/Preserved_Coaching_Stock_of_British_Railways_-_Part_One_-_Jan_2015.pdf] |
| `trains/br-mk2a-bfk.dat`, `br-mk2a-bso.dat`, `br-mk2a-fk.dat`, `br-mk2a-so.dat`, `br-mk2a-tso.dat`, `br-mk2a-rmb.dat`; `BR-Mk2a-BFK`, `BR-Mk2a-BSO`, `BR-Mk2a-FK`, `BR-Mk2a-SO`, `BR-Mk2a-TSO`, `BR-Mk2a-RMB` | 1964 to 1975 | yes | yes | yes | no | dual as built, 1964 to 1968 | class-level | preserved Mark 2 and Mark 2A vehicles of 1966 and 1968 are "dual heated" [LITERATURE:https://www.midnorfolkrailway.co.uk/mark2carriages] |
| `trains/br-mk2-bfk.dat`, `br-mk2-bso.dat`, `br-mk2-fo.dat`, `br-mk2-rfb.dat`, `br-mk2-to.dat`, `br-mk2-tsot.dat`; `BR-Mk2-BFK`, `BR-Mk2-BSO`, `BR-Mk2-FO`, `BR-Mk2-RFB`, `BR-Mk2-TSO`, `BR-Mk2-TSOT` | 1973 to 1977 | no | yes | no | no | electric 1971 (Mark 2D onward) | company-level | "all types were built with Electric Train Heating only from this point onwards" [LITERATURE:https://www.midnorfolkrailway.co.uk/mark2carriages]; "in 1971, BR had introduced the Mk 2d carriage which was ETH-only from the start" [LITERATURE:https://pocketmags.com/pt/model-rail-magazine/sep-24/articles/heat-on] |
| `trains/br-mk2-dbso.dat`; `BR-Mk2-DBSO` | 1979 to 1989 | no | yes | no | no | electric 1971 | company-level | as above |
| `trains/br-mk3-fo.dat`, `br-mk3-tfrb.dat`, `br-mk3-tfrb-pullman.dat`, `br-mk3-trb.dat`, `br-mk3-tso.dat`; `BR-Mk3-*`, `BR-Mk3a-*` | 1975 to 1989 | no | yes | no | no | electric as built 1975 | class-level | loco-hauled Mark 3 coaches take the supply from the locomotive (round 1) [LITERATURE:https://www.railmagazine.com/trains/current-trains/making-the-mk-3s-even-better] |
| `trains/br-mk3-dvt.dat`; `BR-Mk3-DVT` | 1988 to 1995 | no | not established | no | not established | not established | none | later operators fitted diesel generators to supply the coaches (round 1) |
| `trains/br-mk4-fo.dat`, `br-mk4-rsb.dat`, `br-mk4-tso.dat`; `BR-Mk4-FO`, `BR-Mk4-RSB`, `BR-Mk4-TSO` | 1989 to 2019 | no | yes | no | no | electric as built 1989 | class-level | [LITERATURE:https://www.steane.com/images/documents/GEC%20ALSTHOM/Mark%20IV%20Coaches%20for%20British%20Rail%20Intercity.pdf] |
| `trains/br-mk4-dvt.dat`; `BR-Mk4-DVT` | 1989 to 2019 | no | electric through | no | no | electric 1989 | class-level | the Mark 4 driving van trailer converts the supply and does not generate it, same paper |
| `trains/br-mk5a.dat`; `BR-Mk5a-DTSO`, `BR-Mk5a-TFO`, `BR-Mk5a-TSO`, `BR-Mk5a-TSOD` | 2019 onward | no | yes | no | no | electric as built | class-level | "The auxiliary power supply offers either 1,000V AC from shore supply or 900V DC from the '68'" [LITERATURE:https://www.railmagazine.com/news/fleet/first-transpennine-express-mk-5as-arrive-in-uk-1] |
| `trains/br-491[tc].dat`; `BR-491[TC]*` | 1966 to 1980 | no | not established | no | not established | not established | none | round 1 cited a statement that a 1963 set was rewired for the hauling locomotive to provide electric heating; the page was not read again |
| `trains/br-499.dat`; `BR-499[TLV]` | 1968 to 1975 | no | electric through | no | no | electric through 1968 | none | the pakset comment describes through-wired Mark 1 gangwayed brakes; no independent source was found (round 1) |
| **London Underground and Metropolitan Railway** | | | | | | | | |
| `london-underground/district-4-wheel.dat`, `met-ashbury-1863.dat`, `met-jubilee.dat`, `met-bogie.dat`; `district-4-wheel-*`, `met-ashbury-1863-*`, `met-jubilee-*`, `met-bogie-*` | 1863 to 1912 | not established | no | no | not established | not established | none | - |
| `london-underground/met-dreadnought.dat`; `met-dreadnought-*` | 1910 to 1931 | yes | yes, from 1921 | yes, from 1921 | no | steam as built 1910; electric 1921 | class-level | "Trains working north of Harrow were provided with steam heating piping, the steam being supplied from the locomotive ... in 1921, on each coach, a set of 100 volt, 350 watt electric heaters was installed ... supplied from the power train lines" [LITERATURE:https://www.lurs.org.uk/_files/ugd/98da3e_c7849833c870473ba52eda2112089fa4.pdf] |
| `london-underground/met-push-pull.dat`; `met-bogie-push-pull-*` | 1917 to 1935 | not established | no | no | not established | not established | none | - |
| `london-underground/met-1905-gate.dat`, `met-1913-circle.dat`, `met-1921-circle.dat`, `met-motor-third.dat`, `met-mv-stock.dat`, `watford-joint-stock.dat`; `Metropolitan1905Gate*`, `Metropolitan1913Circle*`, `Metropolitan1921Circle*`, `Metropolitan-Motor-*`, `met-mv-stock-*`, `WatfordJointStock*` | 1905 to 1931 | no | yes, within the unit | no | no | electric as built | company-level | "Power for lighting and heating could be obtained through the power train line" [LITERATURE:https://www.lurs.org.uk/_files/ugd/98da3e_a6b0b2d894aa46af92f40889be234ab4.pdf] |
| `london-underground/1890-tube-stock.dat` to `london-underground/2009-tube-stock.dat` (16 files), `london-underground/1940-wc-stock.dat`, `london-underground/br-cl483.dat`, `london-underground/br-cl485.dat`; `1890TubeStock*` to `2009TubeStock*`, `1940TubeStock*`, `BR-Class483*`, `BR-Class485*` | 1890 onward | no | yes, within the unit | no | no | electric 1924 | company-level | "Drawing of LER 1924 tube stock - general arrangement of heating & lighting switches", 1925 [LITERATURE:https://www.ltmuseum.co.uk/collections/collections-online/drawings/item/1999-24643] |
| `london-underground/district-a-stock.dat`, `district-bcd-stock.dat`, `district-e-stock.dat`, `district-f-stock.dat`, `district-g-stock.dat`, `district-klmn-stock.dat`; `District_A_Stock*` to `District_KLMN_Stock*` | 1903 to 1937 | no | yes, within the unit | no | no | electric as built | company-level | B Stock test trains carried shoes for "the traction system, lighting, heating supplies" [LITERATURE:https://www.lurs.org.uk/articles11_htm_files/01%20may%2011%20DISTRICT%20ELECTRIC%20TRAINS.pdf] |
| `london-underground/lul-a-stock.dat`, `lul-op-stock.dat`, `lul-r-stock.dat`, `lul-c-stock.dat`, `lul-d-stock.dat`, `lul-s-stock.dat`, `dlr-p86.dat`, `dlr-b92.dat`, `dlr-b07.dat`; `LUL_*_Stock*`, `DLR-*` | 1937 onward | no | no | no | yes | as built | none | [UNVERIFIED] no through-train auxiliary service was found for these units |
| `london-underground/clr-loco.dat`, `district-electric-loco.dat`, `met-bth-loco.dat`, `met-camelback-loco.dat`, `met-vickers.dat`; `1900TubeLoco`, `DistrictElectricLoco`, `MetBTHLoco`, `MetCamelbackLoco`, `Metropolitan-Vickers` | 1900 to 1937 | provider: no | provider: not established | no | - | - | class-level for the absence of steam | "These trains, when working south of Harrow and hauled by an electric locomotive, had no heating" (LURS, Dreadnought article) |
| `london-underground/met-a-class.dat`, `met-b-class.dat`, `met-burnett-tank.dat`, `met-c-class.dat`, `met-e-class.dat`, `met-f-class.dat`, `met-g-class.dat`, `met-h-class.dat`, `met-k-class.dat`; `Metropolitan-*-Class*` | 1864 to 1933 | provider: yes for the locomotives that worked the Dreadnought trains | no | no | - | by 1910 | class-level for the Dreadnought service | the locomotive supplied the steam "through a valve operated by the driver" (LURS, Dreadnought article); the earlier Metropolitan locomotives are not established |
| **Narrow gauge** | | | | | | | | |
| `narrowgauge/fr-*.dat` (11 files), `narrowgauge/lbr-carriages.dat`, `narrowgauge/whr-*.dat` (4 files), `narrowgauge/quarrymens-carriage.dat`; `FR-*`, `lbr-*`, `WHR-*`, `quarrymens-carriage-*` | 1863 onward | no | no | no | yes | as built | class-level for Ffestiniog; none for the others | Ffestiniog coaches use self-contained gas or diesel-fired heating, and Victorian trains used foot warmers (round 1) [LITERATURE:https://www.festipedia.org.uk/wiki/Train_heating] |
| **Multiple units and railcars in `New/trains/`** | | | | | | | | |
| `trains/br-101.dat` to `trains/br-128.dat` (10 files), `trains/br-202.dat`, `br-205.dat`, `br-251.dat`, `br-derby-lightweight.dat`, `ac-railbus.dat`; `BR-101-*` to `BR-128`, `BR-202-*`, `BR-205*`, `BR-251*`, `BR-Derby-Lightweight-*`, `ac-railbus` | 1954 to 1985 | no | no | no | yes | as built | company-level | each vehicle carries its own combustion heater (round 1) [LITERATURE:https://www.railcar.co.uk/technology/heaters/principles] |
| `trains/br-139.dat`, `br-141.dat` to `br-196.dat` (19 files), `br-210.dat`, `br-220.dat`, `br-221.dat`, `br-222.dat`; stems `BR-139` to `BR-222*` | 1984 onward | no | no | no | yes | as built | none | [UNVERIFIED] no through-train auxiliary service was found for these units |
| `trains/br-302.dat`, `br-303.dat`, `br-304.dat`, `br-307.dat`, `br-309.dat`; `BR-302*` to `BR-309*` | 1956 to 1981 | no | not established | no | not established | not established | none | the Class 312 paper describes a design based on the Class 310 and does not describe Classes 302 to 309 [LITERATURE:https://www.steane.com/images/documents/GEC%20Traction/25kV%20&%206k25V%2050Hz%20Express%20Multiple%20Unit%20Trains%20BR%20Class%20312.pdf] |
| `trains/br-310.dat`, `br-312.dat`; `BR-310-*`, `BR-312-*` | 1965 to 1981 | no | yes, within the unit | no | no | electric as built | class-level | "The electric heating supply is taken from the main transformer auxiliary winding" [LITERATURE:https://www.steane.com/images/documents/GEC%20Traction/25kV%20&%206k25V%2050Hz%20Express%20Multiple%20Unit%20Trains%20BR%20Class%20312.pdf] |
| `trains/br-313.dat` to `br-325.dat` (10 files), `br-331.dat` to `br-397.dat` (24 files), `br-700.dat` to `br-730.dat` (7 files), `br-769.dat`, `br-800.dat`, `br-801.dat`, `tyne-wear-cl994.dat`; stems `BR-313*` to `BR-801*`, `TyneWearMetroClass994*` | 1975 onward | no | no | no | yes | as built | none | [UNVERIFIED] no through-train auxiliary service was found for these units |
| `trains/sr-2-nol.dat`, `sr-2hal.dat`, `sr-3sub.dat`, `sr-4-lav.dat`, `sr-401[bil].dat`, `sr-404[cor].dat`, `sr-5-bel.dat`, `sr-6-pan.dat`, `sr-bullied-4-sub.dat`, `sr-bullied-4dd.dat`, `trains/br-410[cep].dat`, `br-414[hap].dat`, `br-415[epb].dat`, `br-421[cig].dat`, `br-423.dat`, `br-430[rep].dat`, `br-442.dat`, `br-444.dat`, `br-450.dat`, `br-455.dat`, `br-456.dat`, `br-458.dat`, `br-460.dat`, `br-465.dat`, `br-501.dat`, `br-506.dat`, `br-507.dat`; stems `SR-*`, `BR-410[CEP]*` to `BR-507*` | 1925 to 2020 | no | yes, within the unit | no | no | electric as built | class-level | 4-COR heating "worked at 660V from the third rail supply" [LITERATURE:https://www.southernelectric.org.uk/preservation/4-cor-history/] |
| `trains/br-489-glv-ic.dat`; `BR-489[GLV]` | 1983 to 1990 | no | provider for its own set | no | no | electric as built | class-level | "the GLV does provide traction current to the class 488 trailers" (round 1) [LITERATURE:https://www.sremg.org.uk/emu/class489.shtml] |
| `trains/br-419.dat`; `BR-419[MLV]` | 1959 to 1996 | no | not established | no | not established | not established | none | - |
| `trains/lor-emu.dat`, `lswr-emu.dat`, `lyr-emu.dat`, `mersey-emu.dat`, `mersey-emu-1923.dat`, `msja-emu.dat`, `ner-tyneside-emu.dat`, `lner-tyneside-emu.dat`, `lms-emu.dat`, `lms-502.dat`; `LOR-EMU*`, `LSWR-EMU*`, `L&YR-EMU*`, `Mersey-EMU*`, `MSJ&A-EMU*`, `NER-Tyneside-unit*`, `LNER-Tyneside*`, `LMS-EMU*` | 1893 to 1959 | no | not established | no | not established | not established | none | the L&YR instructions of 1917 include "HEATING OF ELECTRIC TRAINS" (round 1); the pakset comment in `mersey-emu.dat` states the stock was unheated |
| `trains/gwr-railmotor.dat`, `gwr-pr-railcar.dat`, `gwr-gloucester-railcar.dat`, `gwr-gloucester-parcel-railcar.dat`, `gwr-swindon-railcar.dat`, `gwr-swindon-twinset.dat`, `gwr-railcar-parcels.dat`, `leyland-railbus.dat`, `lner-steam-railmotor-1924.dat`, `lner-steam-railmotor-1928.dat`, `ner-tyne-petrol-electric-railcar.dat`; stems `gwr-*railcar*`, `leyland-railbus`, `lner-steam-railmotor-*`, `ner-tyne-petrol-electric-railcar` | 1903 to 1958 | not established | no | no | not established | not established | none | - |
| `trains/br-cl43.dat`; `BR-Class43`, `BR-Class43Rear` | 1976 to 1987 | no | provider for its own rake | no | no | electric as built | class-level | three-phase supply from the power car to its own rake (round 1) [LITERATURE:https://www.railmagazine.com/trains/current-trains/making-the-mk-3s-even-better] |
| **Locomotives and tenders** | | | | | | | | |
| the 27 tender objects `trains/*tender*.dat`; stems `*-Tender`, `lswr-6-wheel-tender`, `lswr-watercart-tender` | 1833 to 1955 | not established for the tender itself | no | no | not established | not established | company-level for Great Western tender locomotives only | "Larger tender locomotives were intended to pull trains only in the forward direction, so the gear was only fitted to the rear of the tender" (section 3.1); no source was found for the other companies' tenders |
| `trains/sdr-*.dat`, `lmr-*.dat`, `stephenson-*.dat`, `bury-bar-frame-*.dat`, `puffingbilly*.dat`, `jennylind*.dat`, `hawthorn-2-2-2.dat`, `lancashire-witch.dat`, `royal-george.dat`, `sanspariel.dat`, `tayleur-2-2-2.dat`, `vulcan.dat`, `wilberforce.dat`, `stevenson-goods.dat`, `lbr-2-4-0t.dat` and the horse-drawn vehicles; stems as file | 1813 to 1883 | provider: no | no | no | yes | as built | company-level (general history) | steam heating from the locomotive postdates these locomotives by decades (round 1) |
| the 81 steam locomotive files in `trains/gwr-*.dat`; `gwr-*` | 1855 to 1956 | provider: yes | no | no | - | steam heating apparatus, date per locomotive not established | company-level | Mason's valve apparatus on Great Western locomotives; tank locomotives had connections at both ends; freight-only engines tended not to be fitted (section 3.1) |
| `trains/br-5mt.dat`, `br-7mt.dat`, `br-8p.dat`, `br-2mt-tank.dat`, `br-4mt-2-6-0.dat`, `br-4mt-4-6-0.dat`, `br-4mt-tank.dat`; `BR-5MT`, `BR-7MT`, `BR-8P`, `BR-2MT-Tank*`, `BR-4MT-*` | 1951 to 1960 | provider: yes for `BR-7MT` | no | no | - | 1951 | class-level for `BR-7MT` only | photographed Class 7 locomotive with carriage warming reducing valve and train pipes at both ends (section 3.1) |
| `trains/br-9f.dat`; `BR-9F` | 1954 to 1960 | provider: not established | no | no | - | not established | none | - |
| the 46 steam locomotive files in `trains/lbscr-*.dat`; `lbscr-*` | 1846 to 1940 | provider: yes for the class named in the 1908 drawing | no | no | - | 1908 | company-level | Brighton Works "Steam Heating Arrangement, Class H" 1908/02/18 and "Wrought Iron Details for Steam Heating Gear" 1914 (section 2); no drawing names the other classes |
| `trains/lswr-t9.dat`, `lswr-t9-superheated.dat`, `lswr-k10.dat`, `lswr-l11.dat`, `lswr-h15.dat`; `lswr-t9`, `lswr-t9-superheated`, `lswr-k10`, `lswr-l11`, `lswr-h15` | 1899 to 1936 | provider: yes | no | no | - | 1923 (T9, K10, L11); 1925 (H15) | class-level | Eastleigh drawings "Steam Heating Arrangement Class T9, K10, L11" 1923/09/11 and "Steam Heating Arrangement, Class H 15 & Eng No 335" 1925/02/17 (section 2) |
| the 12 steam locomotive files in `trains/sr-*.dat`; `SR-N15`, `SR-Q1`, `SR-Schools`, `SR-Lord-Nelson`, `SR-U-Class`, `SR-W-Class`, `SR-*` | 1922 to 1960 | provider: yes for the tenders | no | no | - | 1924 | company-level | Eastleigh "Steam Heating Arrangement: Tender for 335, 4000 and 4500 Gallon tenders" 1924/08/02 (section 2) |
| `trains/gnr-*.dat` (30 files), `lnwr-*.dat` (44), `mr-*.dat` (29), `ger-*.dat` (4), `ltsr-*.dat` (6), `secr-*.dat` (3), the 13 other `lswr-*.dat` steam files, the 23 steam files in `lms-*.dat`, the 14 steam files in `lner-*.dat`, `lyr-*.dat` (2), `hr-*.dat` (2), `wd-austerity-2-8-0.dat`; stems as file | 1844 to 1954 | provider: not established | no | no | - | not established | none | the Lancashire & Yorkshire instructions show that engines "fitted with heating apparatus" existed by 1917; no company source was found for the others |
| `trains/br-cl21.dat`, `br-cl28.dat`, `br-cl29.dat`, `br-cl31.dat`, `br-cl35.dat`, `br-cl41.dat`, `br-cl52.dat`, `br-cl55.dat`; `BR-Class21`, `BR-Class28*`, `BR-Class29`, `BR-Class31-1`, `BR-Class35`, `BR-Class41`, `BR-Class52`, `BR-Class55` | 1958 to 1975 | provider: yes | no | no | - | as built | class-level | RCTS list of steam heat generators (section 3.2) |
| `trains/br-cl24.dat`, `br-cl25.dat`, `br-cl26.dat`, `br-cl27.dat`, `br-cl37.dat`, `br-cl40.dat`, `br-cl42.dat`, `br-cl45.dat`, `br-cl47.dat`; `BR-Class24` to `BR-Class47` | 1958 to 2000 | provider: part of the class | yes, on `BR-Class45` and `BR-Class47` conversions | yes, on conversions | - | as built; removals 1962 to 1975 | class-level | RCTS list and Model Rail article (sections 3.2 and 3.3) |
| `trains/br-cl09.dat`, `br-cl15.dat`, `br-cl16.dat`, `br-cl17.dat`, `br-cl20.dat`, `br-cl30.dat`, `br-cl56.dat`, `br-cl58.dat`, `br-cl60.dat`, `br-cl62.dat`, `br-cl66.dat`, `br-cl69.dat`, `br-cl70.dat`, `trains/sr-1-co-co-1.dat`, `trains/lms-10000.dat`, `trains/lms-10800.dat`; `BR-Class09` to `BR-Class70`, `SR-1-Co-Co-1`, `LMS-10000`, `LMS-10800` | 1947 onward | provider: no | no | no | yes | as built | class-level (RCTS list) | not in the RCTS list of locomotives fitted with steam heat generators; no electric train supply source was found |
| `trains/br-cl33.dat`, `br-cl71.dat`, `br-cl73.dat`, `br-cl74.dat`, `br-cl81.dat`, `br-cl83.dat`, `br-cl85.dat`, `br-cl86.dat`, `br-cl87.dat`; `BR-Class33`, `BR-Class71`, `BR-Class73`, `BR-Class74`, `BR-Class81` to `BR-Class87` | 1958 to 2014 | provider: no | provider: yes | no | - | electric as built | class-level | Model Rail article (section 3.3) |
| `trains/br-cl50.dat`; `BR-Class50` | 1967 to 1973 | provider: no | provider: not established | no | - | not established | none | not in the RCTS list; the electric train supply source cited in round 1 does not name this class (section 5) |
| `trains/lner-em1.dat`, `trains/lner-em2.dat`; `LNER-ClassEM1`, `LNER-ClassEM2` | 1940 to 1964 | provider: yes | no | no | - | as built | class-level | Bastian & Allen electrically heated steam boilers, RCTS list (section 3.2) |
| `trains/sr-cc.dat`; `SR-CC` | 1941 to 1958 | provider: yes | no | no | - | not established | class-level with a caveat | RCTS "Class 70 (20001-3) All fitted. However, references differ as to when and type fitted"; the identification of `SR-CC` with that class is [UNVERIFIED] |
| `trains/ner-ee1.dat`, `ner-ef1.dat`, `ner-es1.dat`; `NER-ClassEE1`, `NER-ClassEF1`, `NER-ClassES1` | 1905 to 1941 | provider: not established | no | no | - | not established | none | - |
| `trains/br-cl67.dat`; `BR-Class67` | 2000 to 2014 | provider: no | provider: yes | no | - | as built | class-level | "supplied up to 300 hp for train heating and air-conditioning" (section 3.3) |
| `trains/br-cl68.dat`; `BR-Class68` | 2014 onward | provider: no | provider: yes | no | - | as built | class-level | 900 V DC supplied to Mark 5A coaches (section 3.3) |
| `trains/br-cl90.dat`; `BR-Class90` | 1987 to 2014 | provider: no | provider: yes | no | - | as built | class-level | "train heating index of 95" (section 3.3) |
| `trains/br-cl91.dat`; `BR-Class91` | 1988 to 2003 | provider: no | provider: yes | no | - | as built | class-level | ETS winding on the main transformer (section 3.3) |
| `trains/br-cl92.dat`; `BR-Class92` | 1994 onward | provider: no | provider: yes | no | - | as built | class-level | Electric Train Heat supply worked with Mark 5 stock after modification (section 3.3) |
| `trains/br-cl57.dat`, `br-cl88.dat`, `br-cl89.dat`, `br-cl93.dat`, `br-cl99.dat`; `BR-Class57`, `BR-Class88`, `BR-Class89`, `BR-Class93`, `BR-Class99` | 1986 onward | provider: not established | provider: not established | not established | - | not established | none | the Class 93 "is also designed to haul passenger stock" (section 3.3) |
| the 20 powered files in `narrowgauge/`; `DoubleFairlie*`, `SingleFairlie*`, `Garrett-*`, `George-England*`, `hunslet-*`, `manning-wardle-*`, `Baguely-Drewery-0-6-0`, `Funkey-Deisel`, `Hibberd-Planet`, `narrowgauge-horse-*` | 1863 onward | provider: not established | provider: not established | not established | - | not established | none | Ffestiniog trains used foot warmers (round 1) [LITERATURE:https://www.festipedia.org.uk/wiki/Train_heating] |

## 5 Corrections to the first report

- **Mark 1 Pullman cars**: the first report recorded the heating as not established. Steam heating as built is
  established by the Metropolitan-Cammell drawings of November 1959 and the Pullman Car Services statement that
  the cars were "vacuum braked & steam heated"; dual heat was fitted between 1968 and 1975.
- **Metropolitan Dreadnought coaches**: the first report rested on a Wikipedia claim of 1922. The London
  Underground Railway Society article states steam piping supplied from the locomotive for trains north of
  Harrow and electric heaters of 100 V installed in 1921.
- **`SR-CC`**: the first report stated that the RCTS "Class 70" entry covers prototypes the pakset does not
  model. The pakset holds an electric locomotive of 1941 to 1945 named `SR-CC`, which is taken to be that
  class [UNVERIFIED]; the pakset file cites no source for the identity. If the identification holds, the RCTS
  entry states that all three locomotives were fitted with a steam heat generator, with references differing
  on when and which type.
- **General Utility Vans**: the first report's through-pipe claim rested on a forum post. The Severn Valley
  Railway wiki, citing its stock book and Longworth, states that the vans were through piped for steam-heated
  services and were not themselves heated, and records the TOPS code NJV for fitting for electrical train
  heating.
- **Class 50**: the first report included `BR-Class50` among locomotives with electric train heating on the
  authority of the Model Rail article. That article names Classes 33, 71, 73, 74, 81 to 85, 86 and 87, and
  does not name Class 50. Class 50 electric train supply is therefore not established.
- **Class 42/43 in the RCTS list**: the RCTS "Class 42/43" entry is the Western Region diesel-hydraulic class.
  It does not apply to `BR-Class43`, which is the High Speed Train power car.
- **Mark 2 batches**: the first report's reading of the pakset's 1973 introduction as matching the
  air-conditioned builds is supported: the change to electric-only heating came with the Mark 2D in 1971. The
  files still do not name the batch.
- **Pullman cars before 1923**: the first report had only the Midland Railway Pullman cars of 1901. This pass
  adds drawing-list evidence for the Pullman cars of 1923 to 1924, 1928, 1950 to 1951 and 1959 to 1960.
- **Company dates**: this pass adds the Great Western primary drawings (1892 to 1902), the South Eastern &
  Chatham royal saloon (March 1914), the LMS (1924), the London, Brighton & South Coast locomotive arrangement
  (1908) and Southern Railway drawings (1923 to 1965). Missing dates are listed in the open questions.

## Open questions

- Steam heating adoption dates are still missing for the North Eastern Railway, the Great Central Railway, the
  London, Tilbury & Southend Railway (steam), the South Eastern & Chatham Railway ordinary stock, the London &
  South Western Railway before 1935, the Midland Railway before 1901, the Great Northern Railway before 1911,
  and suburban stock on the Great Western, LMS and Southern Railway.
- Heating of the Mark 1 travelling post office and Post Office Sorting vans, of the Mark 1 gangwayed brake,
  and of the Mark 1 non-corridor suburban vehicles is not established.
- Which Mark 2 batch the files in `trains/br-mk2-*.dat` model is not stated in the files. The presence of a
  restaurant buffet and a trolley open suggests the Mark 2E or Mark 2F builds [UNVERIFIED]. The file
  `trains/br-mk2a-rmb.dat` has an introduction of 1973, which is later than the 1964 introduction of the other
  files named Mark 2A; whether that is a deliberate modelling choice or an error was not established.
- Heating of the 1966 Mark 2 Pullman cars, of the Pullman cars of 1874 to 1924, of the Great Western
  autocoaches, of the LBSCR and Metropolitan push-pull trailers and of the Southern augmentation trailers is
  not established.
- The pakset comment in `trains/pullman-k-type.dat` cites Pullman Car Services Special Edition No. 9, which the
  archive index lists as the 1966 Mark 2 Pullman cars. The citation appears to name a different edition from
  the one that documents the K type [UNVERIFIED]. [LITERATURE:https://sremg.org.uk/coach/coupe/]
- Whether the Class 82 Mark 3 driving van trailer supplied electric train supply as built is not established.
- Electric train supply on `BR-Class57`, `BR-Class88`, `BR-Class89`, `BR-Class93` and `BR-Class99` is not
  established, and no source was found for steam heating on `BR-Class09` to `BR-Class70` beyond their absence
  from the RCTS list.
- The Mark 1 steam heating of the Southern augmentation trailers, the electric heating of the pre-1940 electric
  units and the heating of the railcars and railmotors are not established.
- The pakset's dates for the Mark 1 Pullman cars (1960 to 1966) do not match the delivery dates in the
  Pullman Car Services account (1960 to 1961); the drawing dates found are November 1959 to March 1960.
- The railwaymuseum.org.uk drawing lists are long PDF files; this pass read highlighted entries and the
  surrounding pages of them, not every page, so absence of a drawing in this file is not evidence that no
  drawing exists.
- The Swindon drawing list of 1902 is titled "Great Western, Midland & Gold Car companies: steam heating
  connections between carriages"; what the list means by "Gold Car companies" was not established.
- The application of the Plaistow "Electric Heater Stand" drawing of 1912 was not established; it may belong to
  a carriage, a locomotive or workshop equipment.
- This file is not yet keyed from [index](../index.md).
