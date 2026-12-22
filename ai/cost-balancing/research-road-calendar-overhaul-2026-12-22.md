---
status: draft
verified: none
---
# Road vehicles: calendar limits on major overhauls

**Covers**: this document, `New/ai/cost-balancing/research-road-calendar-overhaul-2026-12-22.md`, and the per-row evidence table
[research-road-calendar-overhaul-2026-12-22-rows.csv](research-road-calendar-overhaul-2026-12-22-rows.csv), which holds one row, R01 to R85, for each evidence row of the research pass of 2026-12-22 on the engine field `max_months_between_overhauls` for road vehicles. The field quantity is registered in [evidence-standards](../evidence-standards.md): the calendar interval between major overhauls (or working-life replacement for horses), whether or not the vehicle is used, counted in game months, triggering alongside `max_distance_between_overhauls` on whichever limit is reached first.

## Terms

- **Major overhaul**: the pakset's definition of the event the overhaul fields count - a scheduled heavy works event that strips, inspects or renews the vehicle's major assemblies (engine, gearbox, axles, chassis, body). Routine examinations, oil changes, decarbonising, docking and statutory inspections are outside the definition.
- **Calendar limit**: a fixed elapsed-time interval, counted from the last major overhaul or from the building of the vehicle, after which the vehicle must undergo a major overhaul whether or not it has been used.
- **In-service only**: the source ties the interval to a vehicle that is working - the prevalence of use, the mileage run, a licence or certificate that must be renewed to use the vehicle, or an operator's fleet programme - so a stored or laid-up vehicle is outside the regime as the source describes it.
- **Event type**: one of true overhaul, inspection, licence or certification condition, routine servicing.
- **Use**: mileage, operating days, energy throughput, cycles or conditions of work. The rows CSV column `basis_time_or_use` states whether an interval is elapsed time or use.
- **Grade**: `MEASURED` (contemporary transaction, operator record or official report), `STATED` (trade-press or historian figure that is not itself a transaction record), `COMPUTED` (arithmetic on stated figures, shown), `ESTIMATE` (judgement), `UNAVAILABLE` (no figure found; routes tried are listed). The rows CSV carries these grades.
- **Not re-read**: the figure came from a search-result extract and the page was not read in full. The rows CSV column `not_reread_flag` marks these rows, and no conclusion here rests on them.
- **Source list**: the rows CSV column `source_no` names a source as `read-list n` or `not-read-list n`, the numbers of the two lists in the Sources section of this document.

## Position

No road-vehicle type has a source-backed calendar limit on a true major overhaul that holds irrespective of use. Every calendar interval on a true major overhaul found - rows R01, R02, R10, R11, R14, R16 to R19, R21, R37, R39 and R59 - is an in-service regime as its source describes it. One quantified calendar-long component life inside a major assembly exists: a bus traction battery at 20 to 25 years for NCA/NMC cells (R50), which is longer than the same cells' service life and is not a limit on a vehicle overhaul.

## Calendar intervals on true major overhauls

| Type and class | Interval | Rows and sources | Qualification in the source |
|---|---|---|---|
| Motor bus, London Passenger Transport Board, wartime fleet of 5,740 buses | "chassis and body overhauls every two years" | R10; read-list 11 | In-service only: the maintenance system of a working fleet in wartime; silent on stored vehicles |
| Motor bus, London General Omnibus Company, 1920s | Annual complete overhaul at Chiswick, timed by the twelve-month police licence | R01, R02; read-list 1, 2 | In-service only: vehicles "in regular use", "after twelve months' work"; the licence exists only for a vehicle in service |
| Motor bus, London Transport, 1956 to 1985 | Four years (1965, "regardless of mileage"); six years (1970s label); four to five years (1984 and the October 1985 decision); four years (November 1985) | R14, R16 to R19; read-list 3, 4, 7, 8, 9 | In-service only: a works programme of the operating undertaking; the event excludes engines and gearboxes |
| Motor bus, Liverpool Corporation, 1961 | Five-year complete overhaul "for Certificates of Fitness" | R21; read-list 5 | In-service only: the certificate is required for the licence to use the vehicle |
| Steam wagon | First overhaul after about two years, then annually (1918); one operator's thorough overhaul every two years (1923) | R37, R39; read-list 34, 35 | In-service only: "assuming that it has been in constant use"; an operator's working fleet |
| Carriage, horse-drawn | "After three or four Years... go into Dock for a thorough repair" | R59; read-list 55 | In-service only: "Carriages that are in continual use" |

## Regimes that are an inspection, a licence or a certification condition, or a routine interval

| Regime | Interval | What it is | Rows and sources |
|---|---|---|---|
| Metropolitan Police omnibus licence, London | Twelve months | Licence; its expiry set the timing of the annual overhaul, and the 1922 and 1926 articles do not say that a complete overhaul was a licence condition | R01, R02; read-list 1, 2 |
| Certificate of Fitness for public service vehicles | Five years (Road Traffic Act 1930, s. 68(3)); seven years (1960 Act, s. 129(4)); any shorter period of not less than one year | Certification condition; inspection by a certifying officer; condition of the licence to use | R03 to R05, R20; read-list 12, 13, 16, 17, 18 |
| Annual test of light vehicles, from September 1960 | Certificate valid twelve months; first test at ten years of age in 1960, seven from October 1961, six from July 1962, five from April 1963, three from 1966 to 1967 | Inspection; the offence is to use the vehicle on a road without a certificate | R22 to R25; read-list 20 to 23 |
| Plating and testing of heavier goods vehicles, from 1 October 1968 | Annual | Inspection | R26; read-list 24 |
| Goods vehicle test certificate | Re-examination "before the certificate expires" | Inspection | R27; read-list 25 |
| Preventive maintenance safety inspections | 4 to 13 weeks by operating conditions; six weeks for a "Vehicle/trailer 12 years or older", "depending on usage... the frequency may be extended" | Routine inspection | R30; read-list 26 |
| Inspection before returning to service | On return to use | Routine inspection | R30; read-list 26 |
| Off-road (statutory off-road notification) | While off the road | No MoT, no vehicle tax, no preventive maintenance inspection; time-based manufacturer service intervals continue | R29; read-list 28 |
| Road locomotive county council licence | One year | Licence (excise); no overhaul required; exempt if "not used for haulage purposes" | R36; read-list 32 |
| Steam wagon boiler insurance inspection | Annual (1923 trade source) | Inspection by the insurance company's inspector | R40; read-list 36 |
| Steam wagon general inspection | At least every three months | Inspection | R40; read-list 36 |
| Steam wagon boiler tubes | 9 to 12 months (vertical fire tubes), 12 to 15 months (water tubes) before conversion; "about three or four years" with good care and water; "drawn after 3 to 3 1/2 years' use" | Component renewal, condition- and water-quality-dependent | R37 to R39; read-list 34, 35, 37 |
| Preserved traction engine boiler tickets | 10-yearly hydraulic examination with 14-monthly internal and steam examination, or a two-year hydraulic and 12-month internal and steam test | Inspection and certification, at the inspector's discretion | R43; read-list 39 |
| Trolleybus docking | 100,000 to 150,000 miles | True overhaul, use-based (not a calendar regime) | R44; read-list 40 |
| Bus traction battery warranties | Five to ten years; "around seven years" as a warranty average | Commercial warranty | R49; read-list 43 |
| Tyre age limit on steering axles of buses, coaches, goods vehicles over 3.5 t and minibuses | Ten years from manufacture | Component age limit, enforced on use; historic vehicles exempt unless used commercially | R65; read-list 58 |
| Brake fluid | Every two years "regardless of vehicle use"; a DOT 5.1 fluid "every 6 months" | Routine component replacement | R70; read-list 62 |
| Compressed-air desiccant cartridge; engine oil in a stored vehicle | 24 months | Routine component replacement | R71; read-list 29 |
| Carriage wheels, tyres and axle oiling | Ten to twelve months to three or four years by mileage and severity; 3,650 miles in town; oiling twice a year at 10 miles a day | Routine component renewal, use-based | R60; read-list 55 |
| Carriage repaint or varnish | Once a year | Routine servicing | R63; not-read-list 4 |

## Items for which nothing was found, with the routes tried

1. A source stating that any road-vehicle type needs a true major overhaul at a fixed elapsed calendar time irrespective of use. The bus, lorry and van, steam road-vehicle, trolleybus, battery-electric bus, trailer and horse-drawn rounds were searched.
2. The numeral for London Transport's overhaul interval at the opening of Aldenham in 1956: the 22 January 1965 article reads "the interval between overhauls Y, years" and the optical character recognition is not legible. Route tried: the archive page read in full. Remaining route: the printed page, or TfL Corporate Archives file LT001890/077 (vehicle overhaul programmes, 1930-1975).
3. The fixed mileage of Ribble's 1938 complete overhaul: the article says overhauls were "carried out at a fixed mileage" without the number. Route tried: the full page text. Remaining route: the printed page and Ribble or Ribble-group works records.
4. Cooks Transport Services trailer refurbishment interval. TIP Group's material was found and read in the trailer round; no Cooks source appeared. Remaining route: Cooks' own publications or the Commercial Motor archive.
5. A trailer refurbishment interval of 10 to 12 years. TIP Group states seven to ten years and bases the decision on condition, use case and budget after inspecting the fleet.
6. A seven-year battery-life statement in Zemo Partnership or Low Carbon Vehicle Partnership material. The Zemo guide of October 2022 gives 4 to 5 years up to 10 years with 5 to 8 year warranties. Remaining route: other Zemo or Low Carbon Vehicle Partnership bus documents.
7. Any source tying the Aldenham, Chiswick or Liverpool intervals to elapsed time irrespective of use - any statement that a stored bus is still called in for overhaul. The bus and stored-vehicle rounds were searched.
8. Buses laid up during the 1973-74 fuel crisis or the 1980s bus recession and later recommissioned. Two searches (stored vehicles generally; war, fuel-crisis and bus-recession lay-ups) returned the Second World War, preservation and 2020 pandemic cases and one 1974 withdrawal driven by a certificate deadline. Remaining route: the Commercial Motor archive by year (1974-76 and 1986-90) and NBC company records.
9. A statutory boiler overhaul or retube interval for road locomotives and steam wagons in the United Kingdom. Hansard for 1903 and 1927 states that no government inspection system and no compulsory test existed. No later statutory change was researched.
10. A trolleybus overhaul interval expressed in years. The only measured interval is Bradford's 100,000 to 150,000 mile docking; the 1949 article gives a 20-year life against 10 to 12 years for a motorbus, which is a life ratio.
11. Any source requiring a whole-vehicle strip-down overhaul because of elapsed time on a stored road vehicle. The manufacturer's recommissioning list after long storage (Setra, March 2020) and the regulator's return-to-service rules (DVSA, April 2025; Senior Traffic Commissioner, April 2020) require inspection and component replacement.
12. A stated calendar life for rubber hoses, or for a lead-acid battery in a stored road vehicle. The sources give checks and intervals (hoses and lines checked for cracks at recommissioning; batteries recharged every three months and load-tested) but no calendar-life figure.
13. A UK statutory tyre-age limit before the 2020 amendment regulations.
14. The section of the August 2017 Bus & Coach Preservation holding the 1974 Eastern Counties certificate-of-fitness withdrawal (p. 24) and the Wythall RF381 recommissioning (p. 30); the archive.org text was read to its fifteenth page.
15. The industry-recommendation section (3.7.3) of TRL report PPR904; the read reached the end of section 3.5.

## Applied-basis premises the sources do not support

- "The Ministry of Transport 'Goods Vehicle Testing' scheme from 1961": compulsory plating and testing of heavier goods vehicles began on 1 October 1968 in England and Wales and on 1 December 1968 in Scotland; the 1961 Minister's statement is that goods vehicles were inspected by vehicle examiners at stated and unstated intervals (R24, R26).
- "TIP/Cooks 10-12 yr trailer refurbishment": TIP states seven to ten years and treats age as one factor among condition, use case and budget; no Cooks source was found (R58).
- "Zemo/LCVP 7-yr BEB battery life": the Zemo guide read gives 4 to 5 years up to 10 years with 5 to 8 year warranties; the seven-year figure found is a warranty average and a use-derived assumption (R48, R49, R53, R54).
- "CM trolleybus 1.25x bus life": the Commercial Motor source found gives a 20-year trolleybus life against 10 to 12 years for a motorbus, a ratio of 1.67 to 2.0, and no overhaul interval in years (R45, R46).
- "The licence could not be renewed until the bus had been completely overhauled": the 1922 and 1926 articles tie the overhaul to the licence's expiry and to the police's standard of fitness, and do not state that a complete overhaul was a licence condition (R01, R02, R12).

## Findings by vehicle type

### Motor bus and coach

- Chiswick, 1920s: an annual full dismantle - body lifted off, chassis stripped into engine, gearbox, steering, front axle, rear axle and frame on a moving platform, each part cleaned, gauged and marked green, blue or red - timed by the expiry of the twelve-month police licence. The 1922 article gives 3,000 vehicles in regular use, 307 working days, 245 full working days and 12 to 13 buses a day; the 1926 article gives 18 licences lapsing a day, 90 a week, and no more than 1 per cent. of 4,000 buses out of service for complete general overhaul. Neither article states that a complete overhaul was a licence condition; the undated red-rf.com page asserts a Metropolitan Police requirement (R01, R02, R12).
- London Transport, 1943: chassis and body overhauls every two years, with engines, gearboxes and other major units "as and when required", and each major unit completely dismantled and losing its identity (R10).
- Aldenham: pilot overhauls in 1949 and early 1950, the main programme in the second half of 1950 and complete overhauls in bulk from late 1954; RF475 on 13 September 1957, RF500 on 18 September 1961 and RF471 again on 25 May 1966 "with the overhaul period now extended to 5 years"; body 7 to 8 days and chassis 6 to 7 days, with engines and gearboxes left to a separate Chiswick cycle (R11). Later intervals: "after some four years on the road" with certification before release, and the October 1985 decision to discontinue the 4 to 5 year practice (R14); "every four years ... on a strict time basis, regardless of mileage" at 32 to 35 buses a week, averaging GBP 2,000 a bus (R16); six years on the 1970 to 1980 photograph label, which also gives the works as opened in 1954 against the TfL guide's October 1956 (R17); "five and four-year 'Wasp' overhauls" with Routemaster bodies no longer demounted and Aldenham handling 90 per cent of LRT's bus overhauls (R18); four-yearly major overhauls at garages (R19). The interval at the 1956 opening is not legible in the archive text (R15).
- Certificate of Fitness: five years under the Road Traffic Act 1930, s. 68(3), or any shorter period of not less than one year, and seven years under the Road Traffic Act 1960, s. 129(4), in operation on 1 September 1960 (R03 to R05, R20). Liverpool's five-year complete overhaul at Edge Lane was the corporation's chosen cycle, not a statutory maximum, with engines changed only as and when necessary (R21); re-certification periods varied from two to five years between adjacent areas in 1936 (R05).
- Ribble, 1938: complete vehicle overhauls "at a fixed mileage" and "until this mileage is run no major work is done"; the mileage is not stated, and up to eight buses a week were overhauled at Frenchwood (R06).

### Lorry and van

- The annual test is an inspection whose obligation attaches to use: the offence is to "use on a road" a vehicle with no certificate issued within the appropriate period of twelve months (R23, R24). The 1960 scheme applied to vehicles ten years old with braking efficiency of 50 per cent on the foot brake and 25 per cent on the hand brake (R22).
- The age threshold fell in steps: seven years in October 1961, six in July 1962, five in April 1963 and then three (R25). Goods vehicles in 1961 were "inspected at stated and unstated intervals by my right honourable friend's vehicle examiners" (R24). Compulsory plating and testing of heavier goods vehicles began on 1 October 1968 in England and Wales and on 1 December 1968 in Scotland (R26), and a test certificate runs until the vehicle is submitted for a further examination (R27).
- Modern inspection frequency follows assessed deterioration "as a result of the vehicle's usage": 10 to 13 weeks for lightly loaded vehicles in easy conditions, 6 to 10 for general haulage trunking, 4 to 6 for arduous work, 4 for difficult off-road conditions and 6 weeks for a "Vehicle/trailer 12 years or older", expressly qualified by "depending on usage, i.e., low mileage and light conditions, the frequency may be extended"; a vehicle out of service "must be inspected before they are brought back into service" (R30). A vehicle under a statutory off-road notification has no MoT certificate and no preventive maintenance inspection and "cannot be parked or driven on public highway (unless en-route to a MOT test centre)", while time-based manufacturer service intervals "should still be adhered to" (R29).

### Steam road wagon and road locomotive

- No statutory periodic boiler inspection existed: "there is no system of Government inspection of steam boilers in vehicles of the kind to which the noble Lord refers. Neither the Board of Trade nor the Local Government Board have power to require such inspection" (R33), and in 1927 the Minister declined powers to enforce tests because "the most of these vehicles are insured, and that the insurance companies see to them" (R34).
- The Locomotives on Highways Act 1896 contains no boiler provision (R35). The Locomotives Act 1898, s. 9, requires an annual county council licence that remains in force for one year and no longer, with a daily fee of two shillings and sixpence for use in another county and exemptions for agricultural locomotives, locomotives "not used for haulage purposes", steam rollers and road-authority locomotives: an excise and registration measure tied to use that requires no overhaul (R36).
- Trade-press cycles are conditional on use: "assuming that it has been in constant use ... a new machine should be overhauled after about two years running; afterwards it should be done every year. The wagon should be completely stripped" (R37), and one operator of 25 Leyland steam wagons ten to thirteen years old did a thorough overhaul "once every two years" (R39). Tubes "should last about three or four years" with good care and water (R37) or were "drawn after 3 to 3 1/2 years' use" (R38); retubing before conversion ran from nine to twelve months for vertical fire tubes and twelve to fifteen months for water tubes (R39).
- Every other steam calendar event read is an inspection: at least every three months for the wagon and annually by the insurance company's inspector, whose recommendations for repairs "should be immediately carried out" (R40); the military inspection ladder at the Front - an examination on arrival, a second about six months later with steam up, a third "as nearly as possible, six months after the steam inspection" and a hydraulic test "to 60 per cent. above its working pressure" held "for about 30 minutes" (R38); repair work of "a day" to retube a Foden wagon, 14 days to fit a new firebox and two to three days for a new tube plate, each new box followed by a hydraulic test the insurance inspector may witness (R42); and preserved-engine boiler tickets of a 10-yearly hydraulic examination with a 14-monthly internal and steam examination, or a two-year hydraulic and 12-month test, "very much down to the inspector's discretion", on engines "used in public spaces" (R43).

### Trolleybus

- Bradford's docking schedule is mileage: trolleybuses brought to Thornbury "at between 100,000-150,000 miles", with more work entailed in the complete stripping of a vehicle docked late, and brake facings "at about 80,000 miles" against a motorbus average of 20,000 (R44).
- The 1949 comparison is a vehicle-life statement, not an overhaul interval: a "proven life of 20 years, compared with the 10-12 years' estimated life of the internal-combustion-engined bus" (R45). The ratio of the two figures is 1.67 to 2.0 (20 / 12 and 20 / 10), so the applied 1.25 multiplier is not derived from this source (R46).

### Battery-electric bus

- The Zemo Partnership guide states no seven-year battery life: expected lifetime "from 4-5 years up to 10 years, and even longer for some chemistries", 5 to 8 year warranties, one battery replacement in the typical 15 year bus lifetime, and an expectation that battery-electric buses last longer than diesel buses because of reduced vibration. No wording ties the life to elapsed time irrespective of use (R48).
- The seven-year figure appears in two forms: a warranty average - "the average expected life of an e-bus battery is around seven years", with batteries assumed to reach end of life at 80 per cent capacity, averaging warranties from 4,000 cycles (Yutong) through five years (BYD, Optare, Van Hool) and seven years (Bluebus) to ten years (Solaris) - and a use-derived assumption of 7 years from a 2,500-cycle life and about 350 operating days a year, which is 7.14 years (R49, R53, R54).
- Calendar ageing continues while a battery stands and is separate from service life: the reactions "occur regardless of use but can be exacerbated by exposing the battery to unfavorable conditions"; calendar lives can exceed 10 years with regular use and fall sharply when a battery is used less than once every three months, and warranties "are generally structured around calendar life" (R49). NCA/NMC cells show a calendar life of 20 to 25 years, "Excludes influence of charge/discharge", against a service life of 10 to 15 years with intermediate charging or 3.5 to 4.5 years with overnight charging only; LFP cells show 10 to 15 years for both; replacement is still expected "after about 5-10 years", calendar loss is 15 to 25 per cent over 10 to 15 years at 23 degrees C, and calendar life "is reduced by a factor of two every 10 degrees C" (R50). The WRI India paper gives an ideal lifespan of 5 to 7 years, ageing accelerated above 30 degrees C and above 80 per cent state of charge, and a recommendation against parking for a long time under high ambient temperature at a high state of charge (R51, R52). Wherever the sources separate the two, calendar life is equal to or longer than service life, and a battery stored cool at a low state of charge ages far more slowly than one kept fully charged in a hot depot.
- Alexander Dennis frames battery life as energy throughput over a calendar warranty: 1.6GWh over eight years for the Enviro400EV with a 472kWh battery, two consecutive seven-year contract terms on typical Transport for London routes without a battery change, and ten and twelve-year warranty options (R55). The Wrightbus NewPower scheme is a one-off conversion for buses between five and nine years old with a 10-year warranty, and a 17-year total-cost-of-ownership assumption with the conversion at seven years (R56). No source states a fixed calendar interval at which a traction battery must be replaced irrespective of use, and a battery change renews one major assembly instead of stripping the vehicle.

### Trailer and semi-trailer

- TIP Group: "consider refurbishment when the trailer is ideally between 7 and 10 years old", "Typically from 7-10 years of age", an economic lifetime extension of 4 to 8 years, and assets left "much beyond 5 to 6 years without attention tend to perform less reliably". The works depend "on a number of factors such as current condition, extended life expectancy and, of course, available budget", following "an inspection of your trailer fleet" (R58). Age "is only one part of the picture" in a search extract from a TIP Group page of 8 September 2026 that was not re-read.
- Case studies show the same basis: 18 ten-year-old double-deck trailers given new livery, brake system and running gear overhauls and tail lift refurbishment, for five more working years at about half the cost of replacement; 304 trailers "some of which have been in service since 2015" with three refurbishment levels, where a "Full overhaul" replaces "all critical components, including axles, brake systems and even flooring" for another lifecycle of up to eight to ten years; and a tanker barrel that "can last for up to 20 years" while the running gear is replaced (R58).

### Horse-drawn vehicles

- Jervis, 1827: "After three or four Years, Carriages that are in continual use require to go into Dock for a thorough repair." The same source offers a coachmaker's contract to keep the carriage and harness in repair and find wheels for four years at GBP 10 per annum (R59).
- Wheels and axles follow use: a set of wheels runs "at least 3,650 Miles in Town" in twelve months, lasts three or four years with little and gentle use and ten or twelve months with furious driving; Collinge axle oil runs "30 Miles a day for 9 Months, that is, above 7,500 Miles"; ordinary town work at about 10 miles a day needs oiling twice a year (R60).
- Standing is not benign: "by such gentle use (excepting as to the Wheels) it is worn almost as little as if it remained in the Coach-house" (R61); a carriage "retains its freshness better with gentle work than if standing for long periods in a coach-house", "It is non-use which induces moths", and repairs are triggered by loosened bolts and slack tyres (R62).

## Stored, laid-up and preserved vehicles

- Second World War: Red and White United Transport reported that "when fuel rationing was introduced, services were curtailed and many vehicles laid up", with no overhaul information (R07). London Transport stored new RT-type buses at outer-London locations during 1940/41, some used as guardrooms (R08); Green Line coaches were withdrawn two days before war, over 400 converted into ambulances within five hours and the remaining services withdrawn in September 1942 (R09); buses parked in Regent's Park and on Victoria Embankment instead of returning empty to their garages to save fuel; and many buses "nearing the end of their serviceable life ... had to be kept going long past their time for withdrawal".
- Preservation and re-entry: a 1948 Leyland Titan stored at the Science Museum's Wroughton store until 27 November 2024 returned to passenger service in July 2025 after repainting, new tyres, servicing, inspection for passenger operation, deep cleaning and re-upholstery (R76). A Bedford J2 stored in a garage since its last tax disc expired on 1 October 1984 (R77), a Bedford SB5 stored out of use until December 2004 (R78), a Liverpool Titan restored in sixteen weeks after rallying for about twenty years (R79) and a Leyland National resurrected after a ten-year hibernation (R83) show lay-up, chosen restoration and recommissioning after standing (R81, R84, R85).
- Re-entry after the 2020 pandemic: "The PMI schedule is frozen or paused during the period that the vehicle is not used"; a pre-use inspection is recommended, an "enhanced walk-round check" is allowed where a vehicle has passed its inspection period, a full inspection is required for vehicles over 12 years old and more than 50 per cent or four weeks over their cycle, and no vehicle may enter service if more than 17 weeks have passed since its last full inspection (R28). Storage effects are tyre sidewall cracking, flat spots and pressure loss, flat batteries and "rodents chewing through rubber tubing" (R72).
- A manufacturer's recommissioning list for a stored coach: new fuel, replaced water-separator and fuel filter inserts, a new air filter element, engine oil and filter, coolant, tyre pressures, recharged batteries, a check of "hoses and lines for cracks", a desiccant cartridge replaced if the maintenance interval is reached or it is older than 24 months, a brake-function check and a test drive; during storage the engine oil and filter are changed every 24 months, batteries are recharged every three months and the engine is run for about ten minutes a month (R71). No strip-down overhaul appears in that list.

## Low-mileage ceremonial and reserve vehicles

The Lord Mayor's State Coach of 1757 and six City of London carriages are used once a year in the Lord Mayor's Show. The repair history runs: extensive repairs in 1777 "and at regular intervals"; regilding in 1812 and 1868; upholstery in 1812, 1821, 1869 and 1897; thorough repair including regilding by 1905; storage at Newbury from 1939 to 1945; rear brakes in 1951; a complete strip of paint and gilding, timber treatment, undercarriage examination, reconstruction of the rear superstructure, new leather braces, repaint, regild and re-upholstery in 1952 at GBP 5,779; front wheels overhauled in 1967 and 1976 and rear wheels in 1970; and the statement that "it is in excess of 60 years since any major attention has been given". The two chariots not in use had "exterior attention in the 1980s so as to be available for standby" (R64). Major events are decades apart and are driven by decay, appearance and conservation need.

## Legal and administrative nature of the calendar events

- Chiswick: the licence was surrendered to the Scotland Yard officials, bodies and chassis were pooled so that "an overhauled chassis is run underneath and the body dropped into position", and at the end the licensing department tested that "the engine is pulling well, the brakes are efficient and the gearing silent" before the bus went to the police passing station for the district in which it would be garaged. Identity and licence transfer kept the share out of service below 1 per cent, with a bus out for two days. The operator's discretion shows in a strike that "put the department behind its programme to the extent of 178 vehicles", with output raised from 90 to 120 buses a week.
- Aldenham: a bus "would lose its identity" and was remounted with a newly overhauled body, which "saved LT a considerable amount of money by not losing an equivalent amount of road-tax whilst the vehicle was moving through the Works", followed by "final inspection by London Transport and Ministry of Transport staff for certification before release". The red-rf.com page adds that the tax disc holder was moved to the bus leaving with that identity and that works-float buses were delicensed and driven on trade plates; its claim of a dispensation to swap identities is stated as believed and unproven ("does anyone have any proof").
- Certificate of Fitness: issued by a certifying officer after examination under prescribed conditions of fitness, a condition of the licence to use, with wide discretion on both sides - examiners required steering gear overhauled, king-pins renewed at 20 thousandths of an inch wear, a cracked chassis side member replaced and four smooth tyres removed, operators thought some refusals excessive, and re-certification periods varied between areas (R03 to R05, R20).
- Testing and inspection: the annual test inspects prescribed construction and condition requirements; the offence is to use the vehicle on a road without a certificate, and a vehicle off the road under a statutory off-road notification needs no certificate (R23, R29).
- Steam boilers: no government inspection system and no compulsory test; the only statutory calendar event was the annual locomotive licence, a use-linked excise measure, and the periodic events were the insurance company's annual inspection and the occasional hydraulic test after a repair (R33, R34, R36).

## Physical calendar ageing and whole-vehicle overhaul

- Tyres: from 2021 a tyre aged more than ten years may not be used on the front steered axle or axles of a goods vehicle over 3.5 tonnes, a bus or a coach, or on the rear axle of a minibus unless twin-wheeled, and such a tyre "is classed as a dangerous defect"; vehicles of historical interest not used for commercial purpose are exempt, and an inspection advises when a tyre is 9 years old (R31, R65). The underlying research is not a pure age effect: TRL report PPR904 tested 31 first-life 295/80 R22.5 tyres aged between 3 and 19 years and found that ageing "occurs whether a tyre is fitted or not, driven upon or not", that sidewall hardness rises with time with most change in the first three to four years and that all tyres eight years old or older showed steel belt corrosion, while stating that "it was not possible to conclude whether the observed changes were a result of only service use, age alone, or a combination of both" (R66, R67). The British Tyre Manufacturers Association states that tyres on infrequently used vehicles are more susceptible to degradation than tyres on vehicles used frequently, and Michelin advises inspection at five years for a tyre in use and eight years for a tyre not in use (R68, R69).
- Brake fluid: "Brake fluid needs to be replaced every two years, in compliance with manufacturer's recommendations, regardless of vehicle use"; one year is enough for the boiling temperature to fall by up to 80 degrees C, and a DOT 5.1 fluid "should normally be replaced every 6 months" (R70).
- Other calendar items in a stored vehicle: a 24-month interval for engine oil and filter, a 24-month age limit for the compressed-air desiccant cartridge, three-monthly battery recharging and a monthly ten-minute engine run (R71); rodent damage and pressure loss (R72); a move of the vehicle or a quarter turn of its tyres every four months, because "No tyre is designed to carry the weight of a parked vehicle indefinitely" (R73); and water damage where "time takes its toll on a bus sitting out in the open" (R82).
- No source requires a whole-vehicle overhaul for elapsed time. Every calendar-ageing item found is met by replacing or inspecting a component: tyres, brake fluid, air dryer cartridge, engine oil, filters, hoses, batteries. The one statutory calendar item on a traction engine is the boiler hydraulic examination, which is an inspection. Manufacturer and regulator recommissioning lists after long storage consist of fluid, filter, hose, tyre and battery work plus an inspection and a test drive.

## Rows CSV conventions

`year`, `vehicle_type_and_class`, `figure_as_stated`, `event_type`, `basis_time_or_use`, `source_as_stated`, `source_link_cell` and `grade` are the research record's own cells rendered in ASCII: `GBP` for the pound sign, `1/2` for the one-half sign, `degrees C` for the degree sign, `section` for the section sign, `/` for the division sign, `->` for the arrow, `to` for a numeric range, a plain hyphen for a dash or a year span and `per cent` for the percent sign. A year cell of `not applicable` is the record's dash for a computation with no year. `source_title`, `source_date`, `source_page` and `source_url` split `source_as_stated` and `source_link_cell` into publication and title, date, page or section reference and plain URL, with `not stated` where the cell gives none. `in_service_qualification` states what the source says about use; `not_reread_flag` and `source_no` name the reading status and the source.

## Method

- Search tool: Exa only - eleven searches, one per turn with `web_search_exa`, and every cited page read with `web_fetch_exa`. Search-result extracts were never treated as evidence except where a row carries the not-re-read flag, and a long document was continued from the character offset the fetch tool reported.
- Known addresses were read without a preceding search: the Commercial Motor archive articles already cited in [research-pricing-report-37](research-pricing-report-37.md), the TfL Corporate Archives research guides, the London Transport Museum photograph record and the legislation identified.
- Access failures and workarounds: `https://www.gov.uk/statutory-off-road-notification` returned `CRAWL_NOT_FOUND` to the fetch tool, so the off-road rule is cited from the TAS Partnership note of 7 July 2020, which quotes the official position; `archive.commercialmotor.com` article pages were read in full through the fetch endpoint, where the HTTP 202 JavaScript challenge does not arise; the London Transport Museum photograph record 2002/18956, which returned HTTP 403 to a direct read, was read in full through the fetch endpoint; the Bloomberg New Energy Finance e-bus report needed one offset read to reach its battery-life section, which was read in full; the WRI India working paper was read through its executive summary, highlights and key recommendations only, so the sentence that calendar ageing occurs "predominantly when the battery is idle" is a search extract (R52); the August 2017 Bus & Coach Preservation on archive.org was read to its fifteenth page, so statements about pages 24 and 30 remain search extracts (R80, R81); and TRL report PPR904 was read through its executive summary, introduction and literature review to the end of section 3.5, so the industry recommendations in section 3.7.3 are a search extract (R67).
- Reading discipline: every figure is quoted from a page that was read unless the row says otherwise, and optical-character-recognition defects in the Commercial Motor archive are quoted as they appear and flagged where they affect a figure.

## Sources

`source_no` in the rows CSV names each source as `read-list n` or `not-read-list n` in the two lists below. A row can carry the not-re-read flag while its source stands in the read list, where the page or section the row quotes was not reached. Source read-list 19 supports no row of the CSV.

Read list:

1. [LITERATURE:https://archive.commercialmotor.com/article/31st-january-1922/16/a-works-which-ovei]
2. [LITERATURE:https://archive.commercialmotor.com/article/29th-june-1926/11/two-days-for-a-bus-overhaul]
3. [LITERATURE:https://content.tfl.gov.uk/research-guide-33-aldenham-bus-works.pdf]
4. [LITERATURE:https://archive.commercialmotor.com/article/22nd-january-1965/59/ating-the-routemaster]
5. [LITERATURE:https://archive.commercialmotor.com/article/28th-july-1961/52/thinking-in-the-future-with-liverpool-buses]
6. [LITERATURE:https://archive.commercialmotor.com/article/11th-february-1938/96/how-precision-maintenance-keeps-1000-buses-on-the-]
7. [LITERATURE:https://archive.commercialmotor.com/article/7th-april-1984/22/lt-works-plan]
8. [LITERATURE:https://archive.commercialmotor.com/article/30th-november-1985/22/aldenham-loses-some-work]
9. [LITERATURE:https://www.ltmuseum.co.uk/collections/collections-online/photographs/item/2002-18956]
10. [LITERATURE:http://www.red-rf.com/lt_operations_-_general/overhauls.aspx]
11. [LITERATURE:https://archive.commercialmotor.com/article/22nd-october-1943/36/the-engineering-side-of-london-transport]
12. [LITERATURE:https://archive.commercialmotor.com/article/25th-december-1936/35/three-menaces-in-road-passenger-transport]
13. [LITERATURE:https://archive.commercialmotor.com/article/7th-october-1930/54/the-position-of-r-kssenger-vehicles]
14. [LITERATURE:https://archive.commercialmotor.com/article/25th-may-1940/39/operating-aspects-of-passenger-transport]
15. [LITERATURE:https://content.tfl.gov.uk/research-guide-28-london-buses-in-world-war-ii.pdf]
16. [LITERATURE:https://www.legislation.gov.uk/ukpga/Geo5/20-21/43/section/68/enacted]
17. [LITERATURE:https://www.legislation.gov.uk/ukpga/1960/16/section/129/enacted]
18. [LITERATURE:https://www.legislation.gov.uk/ukpga/1960/16/section/270/enacted]
19. [LITERATURE:https://www.legislation.gov.uk/uksi/1981/257/made]
20. [LITERATURE:https://archive.commercialmotor.com/article/26th-august-1960/55/ministry-tests-for-old-vehicles-explained]
21. [LITERATURE:https://www.legislation.gov.uk/ukpga/Eliz2/8-9/16/section/66/enacted]
22. [LITERATURE:https://hansard.parliament.uk/Lords/1961-11-14/debates/e3d42219-a10d-4017-a3e5-72022d18e21b/MotorVehicles(Tests)(Extension)Order1961]
23. [LITERATURE:https://api.parliament.uk/historic-hansard/lords/1966/jul/19/motor-vehicles-tests-extension-order-1966]
24. [LITERATURE:https://hansard.parliament.uk/commons/1968-04-23/debates/de9c9e40-17f0-4bce-a5e5-24232928e272/GoodsVehicles(PlatingAndTesting)]
25. [LITERATURE:https://www.legislation.gov.uk/uksi/1988/1478]
26. [LITERATURE:https://assets.publishing.service.gov.uk/media/6824a454b9226dd8e81ab890/guide-to-maintaining-roadworthiness-commercial-goods-and-public-service-vehicles.pdf]
27. [LITERATURE:https://www.route-one.net/operators/guidance-for-return-to-use-issued-by-senior-tc/]
28. [LITERATURE:https://taspartnership.co.uk/wp-content/uploads/2018/02/TAS-Mothballing-Vehicles-Advice-Note-070720.pdf]
29. [LITERATURE:https://www.mercedes-benz-bus.com/content/dam/mb/us/en/consulting-services/service/service-tips/1598609363_Long_Term_Storage_SETRA_March_2020.pdf]
30. [LITERATURE:https://hansard.parliament.uk/Lords%E2%80%8F/1903-03-19/debates/e78c2808-3f72-4432-a7e4-e65b110e7210/InspectionOfMotorBoilers]
31. [LITERATURE:https://api.parliament.uk/historic-Hansard/commons/1927/may/10/road-vehicles-boiler-tests]
32. [LITERATURE:https://www.legislation.gov.uk/ukpga/Vict/61-62/29/section/9/enacted]
33. [LITERATURE:https://www.legislation.gov.uk/ukpga/Vict/59-60/36/pdfs/ukpga_18960036_en.pdf]
34. [LITERATURE:https://archive.commercialmotor.com/article/10th-january-1918/17/the-upkeep-of-steam-wagons]
35. [LITERATURE:https://archive.commercialmotor.com/article/13th-november-1923/32/thimble-tube-boilers-a-users-experience]
36. [LITERATURE:https://archive.commercialmotor.com/article/28th-august-1923/19/systematic-inspection-of-steam-wagons]
37. [LITERATURE:https://archive.commercialmotor.com/article/11th-january-1921/16/hints-on-overhauling]
38. [LITERATURE:https://archive.commercialmotor.com/article/28th-september-1926/60/speedy-repair-of-steam-wagon-boilers]
39. [LITERATURE:https://www.berrybrooksteam.co.uk/blog/faqs-about-traction-engines/]
40. [LITERATURE:https://archive.commercialmotor.com/article/20th-february-1953/43/43-years-of-trolleybus]
41. [LITERATURE:https://archive.commercialmotor.com/article/4th-february-1949/14/fair-to-the-trolleybusspecial]
42. [LITERATURE:https://www.zemo.org.uk/assets/reports/ZEMO_ZERO_EMISSION_BUS_GUIDE_2022_ONLINE_VERSION.pdf]
43. [LITERATURE:https://www.sustainable-bus.com/wp-content/uploads/2018/07/Electric-Buses-in-Cities-Report-BNEF-C40-Citi-2.pdf]
44. [LITERATURE:https://www.mdpi.com/2071-1050/11/23/6731]
45. [LITERATURE:https://wri-india.org/sites/default/files/Real-world%20Electric%20Bus%20Operation_Working%20Paper%20final%20_revised.pdf]
46. [LITERATURE:https://doi.org/10.1016/j.trd.2022.103373]
47. [LITERATURE:https://www.alexander-dennis.com/alexander-dennis-further-increases-warrantable-energy-throughput-of-its-next-generation-electric-buses-to-1-6gwh-maximum/]
48. [LITERATURE:https://wrightbus.com/en-gb/new-power]
49. [LITERATURE:https://www.bbc.co.uk/news/articles/ce77xrzz93no]
50. [LITERATURE:https://www.route-one.net/suppliers/wrightbus-newpower-scheme-is-giving-fresh-life-to-existing-assets/]
51. [LITERATURE:https://www.tip-group.com/en-gb/refurbishment]
52. [LITERATURE:https://www.tip-group.com/en/refurbishment/refurbish-lease]
53. [LITERATURE:https://www.tip-group.com/en-gb/knowledge/how-g-plan-extending-life-18-double-deck-trailers]
54. [LITERATURE:https://www.globaltrailermag.com/refurbishment-reality-tip-group/]
55. [LITERATURE:https://www.gutenberg.org/cache/epub/70726/pg70726.txt]
56. [LITERATURE:https://bhl-open-data.s3.us-east-2.amazonaws.com/ocr/item-069731/item-069731.txt]
57. [LITERATURE:https://democracy.cityoflondon.gov.uk/documents/s5953/Item%208%20-%20Final%20-%20Lord%20Mayors%20State%20Coach%20etc%20report.pdf]
58. [LITERATURE:https://www.gov.uk/government/publications/use-of-tyres-aged-more-than-10-years-on-goods-vehicles-buses-and-coaches/tyre-age-restrictions-for-good-vehicles-buses-coaches-and-minibuses]
59. [LITERATURE:https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/808468/tyre-ageing-its-effect-on-material-properties-and-structural-integrity.pdf]
60. [LITERATURE:https://btmauk.com/wp-content/uploads/2022/09/BTMA-Tyre-Management-on-Heavy-Vehicles-Leaflet-.pdf]
61. [LITERATURE:https://tvs.michelin.co.uk/daf/Our-multi-life-product]
62. [LITERATURE:https://www.drivparts.com/content/dam/marketing/emea/fmmp/media/eu-ferodo-brake-fluids.pdf]
63. [LITERATURE:https://www.svrwiki.com/Heritage_buses_and_other_vehicles]
64. [LITERATURE:https://archive.org/stream/buscoachpreservationaugust2017/Bus%20%26%20Coach%20Preservation%20-%20August%202017_downmagaz.com_djvu.txt]

Not-read list:

1. [LITERATURE:https://archive.commercialmotor.com/article/8th-december-1925/28/problems-of-the-haulier-and-carrier]
2. [LITERATURE:https://archive.commercialmotor.com/article/13th-november-1923/24/steam-wagon-boiler]
3. [LITERATURE:https://archive.commercialmotor.com/article/4th-march-1949/17/moth-powe-with-pkqq-ye-b-kin-the-ildern]
4. [LITERATURE:https://www.gutenberg.org/cache/epub/72016/pg72016-images.html]
5. [LITERATURE:https://www.busandcoachbuyer.com/is-your-fleet-standing-idle/]
6. [LITERATURE:https://www.mcicoach.com/site-content/uploads/2021/04/Maintenance-Toolkit-MCI-parked-idled-restart-maintenance-checklist.pdf]
7. [LITERATURE:https://buses.org/wp-content/uploads/2024/02/Maintenance-Return-to-Service-Check-List-BISC.pdf]
8. [LITERATURE:https://wtht.co.uk/leyland-nationals/]
9. [LITERATURE:https://www.lvvs.org.uk/news-archive/]
10. [LITERATURE:https://motorsport.manxradio.com/news/isle-of-man-news/number-74-back-in-service/]
11. [LITERATURE:https://wrightbus.com/themes/custom/wrightbus/brochure/WrightBus-Brochure.pdf]
12. [LITERATURE:https://www.tip-group.com/en/knowledge/rethinking-fleet-strategy-combining-refurbishment-sale-and-leaseback]

## Open questions

- What does the engine do when `max_months_between_overhauls` is omitted on a road vehicle? The default was not researched.
- Where is the applied road-overhaul basis recorded, so that the five unsupported premises above can be reviewed in place?
- Should the 1943 two-year London Transport interval be added to the pakset's bus regimes? The research pass records it as an addition to the regimes held in the pakset's road records.
- Should road vehicles keep calendar limits at all, given that no source states an interval that holds irrespective of use?
- The rows CSV grades arithmetic rows `COMPUTED` where [evidence-standards](../evidence-standards.md) lists `DERIVED`; the two schemes are not reconciled here.
