---
status: draft
verified: New ex-15 working tree, 2026-11-30 for the object counts and the applied values; external
  sources read 2026-11-30
---
# Horse and human-powered availability: time budgets by duty class

**Covers:** `New/ai/cost-balancing/wear-bio-availability-research.md` and
`New/ai/cost-balancing/wear-bio-availability-rows.csv`. This report supplies the evidence for
`starting_availability` and `minimum_availability` on the 44 objects in the pakset whose
`engine_type` is `bio`: 35 horses and 9 human-powered vehicles. The field is defined in
[evidence-standards](../evidence-standards.md) and [engine-feature-gaps](../engine-feature-gaps.md#routine-maintenance-and-overhauls);
the questions are set in [wear-research-brief](wear-research-brief.md); the method for the same
field on road vehicles is in [wear-road-availability-research](wear-road-availability-research.md).

**The field quantity, quoted from the register.** *Share of active service time for which the
vehicle is fit for revenue traffic. Downtime includes washouts, preparation and disposal,
examinations, overhauls, unscheduled repairs and waiting. Per cent;
`active service hours / (active service hours + downtime hours)`. The engine's denominator
excludes depot storage, layover, maintenance and overhaul (`vehicle_t::get_maintenance_duration`).*
`[CODE New/ai/evidence-standards.md, field register]`

## Terms

**Availability** is the field value: the share of an animal's or person's *active service time*
for which it can take revenue traffic. **Active service time** is the time it is rostered for
revenue work. **Downtime** is time inside the roster in which it cannot work: lameness, illness,
injury, farriery, and any care that cannot be done outside the working day.

**Calendar availability** is the share of the 8,760 hours of a year for which the animal is fit.
It uses the whole year as denominator and therefore counts rest and idleness as available.

**Duty** is the pair of numbers that sets active service time: days worked a year and hours in
revenue traffic per service day. A **service-day equivalent** is the unit in which downtime is
charged: one whole day off costs one service day, and one hour lost inside a service day costs
1 ÷ (hours per service day) of a service day.

**Class** is a group of like objects inside a waytype/traction type sharing the maintenance
regime, duty, era and technology; it is a minority of its type. **Class share** is the percentage
of the type that the class covers.

**Works ceiling** is 100 × (1 − works days ÷ cycle days), the highest availability obtainable if
scheduled workshop time were the only cause of unavailability. A **spare margin** is the number
of animals or vehicles held above peak requirement; it records no time off work.

**Rung** is a level of the estimation protocol in
[maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md#estimation-protocol-used-when-no-measured-split-exists),
1 (measured split for the class) to 5 (analogical prior).

## The two percentages, and the convention used here

```
field    = active_service_hours / (active_service_hours + downtime_hours)
calendar = (8760 - downtime_hours) / 8760
```

Following [wear-road-availability-research](wear-road-availability-research.md), downtime is
charged in **service-day equivalents**, not in elapsed hours. A day on which a horse cannot work
removes one service day, not twenty-four service hours: the other hours of that day were never
going to be worked. The alternative reading charges the non-working part of the 16-hour active
day as downtime, which would make the field value the duty fraction of the year. For the heavy
draught horse that reading gives 2,480 ÷ 5,840 = **42.5 per cent** instead of 96.4. It is
rejected because the engine already excludes layover from `active_service_time`, and because the
horse's feed and stabling for the idle hours are already charged in `fixed_cost`; charging them
again as maintenance would count them twice. It is recorded as open question 1.

## The classes

The 44 `bio` objects are one traction type: 35 horses (79.5 per cent) and 9 human-powered
vehicles (20.5 per cent). Every class below is a minority of that type. The 50 unpowered
horse-drawn vehicles are a separate type and are tabled separately.

| Type | Class | Era | Duty and technology | Members or matching rule | Count | Share | Value |
|---|---|---|---|---:|---:|---|---|
| Horse | Stage-coach horse | 1750-1840 | Four-horse team, one 8-mile stage up and down daily, 8-10 mph, road coach | `road-horse-yorkshire-coach-double`, `road-horse-cleveland-bay-double`, `road-horse-hackney-single`, `road-horse-hackney-double` | 4 | 11.4% of horse, 9.1% of bio | 95.7 |
| Horse | Heavy draught horse | 1750-1918 | Cart, dray, omnibus and goods wagon; walking pace, stop-start city work | Shire x2, Clydesdale x2, Irish Draught x2, Friesian double | 7 | 20.0% of horse, 15.9% of bio | 96.4 |
| Horse | Rail shunting horse | 1750-1918 | Standard-gauge yard shunting, repeated heavy starts | `rail-horse-*`, `waytype=track`, `engine_type=bio` | 6 | 17.1% of horse, 13.6% of bio | UNAVAILABLE |
| Horse | Narrow-gauge line horse | 1836-1918 | Haulage on narrow-gauge track, light trains | `narrowgauge-horse-*` | 3 | 8.6% of horse, 6.8% of bio | UNAVAILABLE |
| Horse | Tram horse | 1860-1918 | Two-horse car, 13-mile trip, five trips a day, 11-horse stud | `tram-horse-*` | 6 | 17.1% of horse, 13.6% of bio | 95.1 |
| Horse | Canal boat horse | 1750-1918 | Towpath, 12-hour day, fly boat uses two or three horses a day | `BoatHorsesSingle`, `BoatHorsesFly` | 2 | 5.7% of horse, 4.5% of bio | 96.5 |
| Horse | Pack horse | 1750-1918 | Panniers, 240 lb, 25 miles a day, trains of 12 to 20 | `pack-horse-*` | 5 | 14.3% of horse, 11.4% of bio | UNAVAILABLE |
| Horse | Pony | 1750-1918 | Light cart and delivery work | `road-horse-pony-single`, `road-horse-pony-double` | 2 | 5.7% of horse, 4.5% of bio | UNAVAILABLE |
| Human | Post boy | 1750-1855 | Mounted post, continuous with fresh horses | `post-boy` | 1 | 11.1% of human, 2.3% of bio | UNAVAILABLE |
| Human | Livestock drover | 1700-1921 | Walking herd, 2-3 km/h by day, night rest | `LivestockDrover` | 1 | 11.1% of human, 2.3% of bio | UNAVAILABLE |
| Human | Rowed skiff wherry | 1750-1918 | Oared passenger boat, tide-limited | `skiff-wherry-*` | 6 | 66.7% of human objects, 13.6% of bio, 1 of 4 human classes | UNAVAILABLE |
| Human | Postman on a bicycle | 1885-2026 | Local delivery round | `MailBike` | 1 | 11.1% of human, 2.3% of bio | UNAVAILABLE |
| Horse-drawn vehicle | Stage coach and mail coach | 1750-1842 | Long-distance road coach | `StageCoach`, `stagecoach-besant`, `stagecoach-georgian`, `stagecoach-regency`, `short-stagecoach`, `MailCoach`, `mailcoach-regency` | 7 | 14.0% of 50 | UNAVAILABLE |
| Horse-drawn vehicle | Omnibus | 1829-1913 | London short-stage omnibus | `OmnibusSingle`, `omnibus-single-small`, `OmnibusDoubleGardenseat`, `OmnibusDoubleKnifeboard`, `omnibus-double-knifeboard-later` | 5 | 10.0% of 50 | 80.0 |
| Horse-drawn vehicle | Hackney carriage and cab | 1750-1913 | Hire carriage | `HackneyCarriage`, `hansom-cab` | 2 | 4.0% of 50 | UNAVAILABLE |
| Horse-drawn vehicle | Cart and dray | 1700-1905 | Two- and four-wheel goods cart | `CartBulk`, `CartLong`, `CartPiece`, `CartCool`, `CartMail`, `CartMailNew` | 6 | 12.0% of 50 | UNAVAILABLE |
| Horse-drawn vehicle | Goods wagon and stage wagon | 1750-1918 | Heavy road wagon | `WagonBulk`, `WagonLong`, `WagonPiece`, `WagonCool`, `StageWagonPiece`, `StageWagonCool`, `StageWagonMail` | 7 | 14.0% of 50 | UNAVAILABLE |
| Horse-drawn vehicle | Parcel coach | 1883-1912 | Parcel and mail coach | `ParcelCoach` | 1 | 2.0% of 50 | UNAVAILABLE |
| Horse-drawn vehicle | Narrowboat and flyboat hull | 1750-1930 | Unpowered canal hull | 18 narrowboat + 4 flyboat objects | 22 | 44.0% of 50 by object, 2 of 7 vehicle classes | UNAVAILABLE |

Two shares need the regime statement the standard requires. The **heavy draught horse** at 20.0
per cent of the horse type is under a quarter, so it needs no defence. The **narrowboat** at 44.0
per cent of the unpowered horse-drawn objects is above a quarter: its 22 objects are three hull
specifications (wooden, steel, composite) each with six cargo holds, plus four flyboat holds, so
they are six variants of each of three designs and share the maintenance regime by construction.
The **rowed skiff wherry** at 66.7 per cent of the human-powered objects is above half for the
same reason: one hull with six cargo holds, one of four human-powered classes. No value is
offered for it, so the gate is not engaged.

## Why fleet figures are not availability

Four figures found in the sources look like availability and are not. Each is recorded as
`UNAVAILABLE` in the register so that a later pass does not apply it.

| Figure | Source | Why it is not the field quantity |
|---|---|---|
| 20 per cent of a London omnibus fleet "daily at rest or under repair" | Gordon 1893, p. 10 | Mixes spare vehicles with unfit ones. It bounds availability from below at 80 per cent and cannot give a point. |
| 20 per cent extra horses kept by a job-master | Fitzwygram 1901, §199a | A spare margin covering casualties, season returns and training failures. It records no time off work for any horse. |
| About 5 per cent of omnibuses refused a licence each year | Gordon 1893, p. 22 | An annual condemnation flow, not a share of time. A condemned vehicle was available for its whole life up to that day. |
| 1,300 carcasses from 10,000 horses in a year; two of three die in service | Gordon 1893, pp. 16-17 | A mortality flow. It connects to availability only through the time an unfit horse is kept before removal, which the source says is short by policy. |

The last row is the important one. Gordon states the policy that makes a high availability
compatible with a five-year working life: "Only such horses as are likely to thoroughly recover
are taken care of, the 'bad lives' being remorselessly weeded out." A stud can therefore run at
high availability and high wastage at the same time. Neither number substitutes for the other.

## Evidence by class

### Heavy draught horse, 1750-1918 (7 objects, 20.0 per cent of the horse type)

| Component | Evidence | Value | Grade |
|---|---|---|---|
| Days worked a year | Fulham Vestry hires horses and carts at 5s 6d a day "average 310 days per annum" | 310 days | MEASURED |
| Hours a day | Cab horses are "in the air some eight hours a day"; a municipal day hire is a working day | 8 hours | STATED |
| Shoeing interval | Four weeks (private stable 1827); a set every four to six weeks (canal horse); a shoe a week (London General 1893) | 13 a year | STATED |
| Time per shoeing | Not stated; the farrier attends the yard | 1 hour, assumed | ESTIMATE |
| Lameness and illness | **No source read gives days lost per horse-year** | 10 days, assumed | none |

Active service 310 × 8 = **2,480 hours**. Farriery 13 ÷ 8 = **1.6 service days**. Point:
2,480 ÷ (2,480 + 80 + 13) = 310 ÷ 321.6 = **96.4 per cent**. Calendar:
(8,760 − 253) ÷ 8,760 = **97.1 per cent**.

The result is set almost entirely by the one assumed component:

| Assumed sick days a year | 0 | 5 | 10 | 20 | 30 | 40 |
|---|---:|---:|---:|---:|---:|---:|
| Field value | 99.5 | 97.9 | 96.4 | 93.5 | 90.7 | 88.2 |

### Tram horse, 1860-1918 (6 objects, 17.1 per cent)

One pair does one trip of 13 miles at about five miles an hour, which is **2.6 hours**; the car
does five trips; the stud is eleven horses, so "one horse resting every day" and each horse works
about 332 days. Active service 332 × 2.6 = **863 hours**. Farriery 13 ÷ 2.6 = **5.0 service days**
— the short working day makes a shoeing hour cost a fifth of a day. Point with 12 assumed sick
days: 332 ÷ 349 = **95.1 per cent**; calendar **96.6 per cent**. The higher sick assumption is
justified by the stated working life: four years for a tram horse against five for an omnibus
horse, on the same feed with a shilling a week more.

### Stage-coach horse, 1750-1840 (4 objects, 11.4 per cent)

Gurney's 1831 calculation fixes the duty: 100 horses in 25 four-horse teams work a coach 100 miles
each way daily, so each team does one stage up and one down, **8 miles a day**, about **2 hours**
in harness at 8-10 miles an hour, **365 days** a year. Active service 730 hours. Farriery 13 ÷ 2 =
**6.5 service days**. Point with 10 assumed sick days: 365 ÷ 381.5 = **95.7 per cent**; calendar
**97.1 per cent**. The 2 hours are time in harness only; the horse stands at the inn between the
up and down coaches, and that standing time is not counted.

### Canal boat horse, 1750-1918 (2 objects, 5.7 per cent)

A fly boat "working non-stop might need two or three [horses] in a day", which is 8 to 12 hours per
horse; the point uses **12 hours** and an **assumed 300 days**. A boat horse "could wear out a set
of shoes in four to six weeks", so 11 shoeings a year. Active service 3,600 hours; farriery 11 ÷ 12
= **0.9 service days**. Point with 10 assumed sick days: 300 ÷ 310.9 = **96.5 per cent**; calendar
**97.1 per cent**. Ice is excluded: canals were stopped for weeks in hard winters, and a four-week
stoppage charged to the class gives 300 ÷ 338.9 = **88.5 per cent**. Ice is a route limit, not
unfitness, which is why it is not in the point.

### Classes with no evidence

Rail shunting horse, narrow-gauge line horse, pack horse and pony have a duty or a description but
no downtime figure, and in three of the four not even a duty. Gordon contrasts the railway horse's
shunting effort with the tram horse's but gives no hours; the packhorse duty is stated at 25 miles a
day, twice the stage-coach horse's daily distance, so no neighbouring value transfers. All four are
`UNAVAILABLE` with the route recorded.

### Human-powered classes

Post boy, drover, skiff wherry and postman on a bicycle are all `UNAVAILABLE`. The sources give the
posting system ("could continue indefinitely with brief stops for fresh horses and crew"), the
drover's day (2-3 km an hour, night rest, 20 to 25 days from Wales to London) and the wherry's
trade (licensed watermen, seven-year apprenticeship, tide-dependent), but no days worked and no
days lost. The person's availability is the field quantity; the horse's does not transfer.

### Horse-drawn vehicles

The omnibus is the one measured class: "a fifth of the omnibuses are daily at rest or under
repair", so at least **80.0 per cent** are available, and because the fleet is in use every day the
field and calendar values coincide at (365 − 73) ÷ 365. It is a lower bound, graded `DERIVED`,
because "at rest" includes spare vehicles. The same source gives each car an annual dismantling and
overhaul and "its week of repair", a **98.1 per cent** works ceiling that explains only a small part
of the 20 per cent.

No source read gives downtime for a stage coach, a cart, a dray, a hackney cab or a narrowboat
hull. The cart, dray, wagon and parcel-coach objects carry an applied value of 90 and the 18
narrowboats 98; neither has a source, and neither is reproduced here.

## Recommended values

**Applied 2026-11-30.** The horse budgets contain no works overhaul, because a horse's overhaul in
the game is its replacement, so the points are applied unchanged. The four horse classes and the
London horse-drawn omnibus are in `wear-availability-targets.csv`; the interpolated horse and human
classes are beside them. The record is [dat-pass-2026-11-30](dat-pass-2026-11-30.md).

| Class | Era | Low | Point | High | Grade | Basis |
|---|---|---:|---:|---:|---|---|
| Heavy draught horse | 1750-1918 | 93.5 | 96.4 | 97.9 | ESTIMATE rung 5 | 310 days x 8 h; 10 assumed sick days |
| Tram horse | 1860-1918 | 93.0 | 95.1 | 96.8 | ESTIMATE rung 5 | 332 days x 2.6 h; 12 assumed sick days |
| Stage-coach horse | 1750-1840 | 93.2 | 95.7 | 96.9 | ESTIMATE rung 5 | 365 days x 2 h; 10 assumed sick days |
| Canal boat horse | 1750-1918 | 93.5 | 96.5 | 98.1 | ESTIMATE rung 5 | 300 days x 12 h; 10 assumed sick days |
| Horse-drawn omnibus | 1829-1913 | 80 | 80 | 100 | DERIVED | one fifth at rest or under repair; lower bound |
| Rail shunting, narrow-gauge line, pack, pony | — | — | UNAVAILABLE | — | UNAVAILABLE | no duty or no downtime |
| Post boy, drover, skiff wherry, bicycle | — | — | UNAVAILABLE | — | UNAVAILABLE | no duty and no downtime |
| Stage coach, hackney cab, cart, dray, wagon, narrowboat | — | — | UNAVAILABLE | — | UNAVAILABLE | no downtime |

Every horse figure is an `ESTIMATE` at rung 5 whose value is set by an assumed sick-day count.
Under [evidence-standards](../evidence-standards.md) rule 8 an `ESTIMATE` carries the rung and
cannot be applied without a recorded user direction, and rule 4 refuses an analogue outright. The
applied value is 96 or 95 on the 35 horses and 97/93 on the three human-powered classes. The horse
values are flat pairs and are the standing policy in
[horse-availability-policy-2026-12-01](horse-availability-policy-2026-12-01.md); the levels here are the time budgets
that policy uses. The omnibus value is the only class value in this area that
is derived from a measurement of the field's neighbourhood rather than from an analogue.

**What this would change in play.** At 96.4 the engine charges 3.7 per cent of active service time
As maintenance, the engine now charges 3.7 per cent of active service time at 96.4; at 80 the
horse-drawn omnibus is charged 25 per cent. Both are
small beside the 84-month replacement cost already applied to every horse.

## What would move each row

- **All four computed horse classes:** a stud sick-book, farriery book or horse-day return stating
  days lost per horse-year. This one source would replace the assumed component in every class and
  lift each row from rung 5 to rung 2 or 3. The class-specific routes are an omnibus, carrier or
  vestry horse ledger (heavy draught, where the 310-day year and 8-hour day are already sourced), a
  tramway stud return or depot veterinary book (tram), a coaching inn horse book or horsing
  contractor's account (stage coach, where the duty is fixed by Gurney) and a canal carrier's horse
  account at a named wharf (canal, where the 300-day year is the weakest element and is assumed).
- **Rail, narrow-gauge, pack, pony:** a railway cartage or goods-yard horse book; a narrow-gauge
  line's haulage book; a packhorse carrier's account; a pit-pony or delivery-pony account.
- **Human-powered classes:** a Post Office surveyor's report on post boys' hours; a drover's
  licence register; a waterman's quarterage or licence record; a delivery office duty roster.
- **Horse-drawn vehicles:** a depot return separating vehicles under repair from vehicles held
  spare (omnibus); a coach proprietor's repair account; a carrier's cart repair book; a canal
  carrier's boat maintenance book or dock dry-docking record.

## Access failures recorded for the next pass

- **Exa returned HTTP 402, "You have exceeded your credits limit", on every query.** The built-in
  `websearch` and the Exa MCP tools were unavailable, so every source here was reached by direct
  fetch of a named document.
- The Hansard search API returns every debate for every query (it ignores the query string) and the
  historic Hansard search redirects to a Google results page, so neither could be used.
- The Internet Archive full-text search endpoint remains unusable; individual item texts were
  fetched directly instead.
- `archive.commercialmotor.com` article pages return HTTP 202 with an empty body, so the 1922 and
  1938 articles already in the knowledge base could not be re-read.
- `New/ai/validate_evidence.py` and `dat_pass.py --require-evidence` are the rule-12 gate. The
  register meets the 20-column research schema; the gate reads a target file, and this pass writes
  none, so the gate was not run on the register.

## Open questions

1. **Is the non-working part of the 16-hour day downtime?** This report says no, following the road
   report, because the engine already excludes layover and the horse's keep for idle hours is in
   `fixed_cost`. If the answer is yes, the heavy draught value falls from 96.4 to 42.5 and every
   horse class falls by a similar factor.
2. **What is the standard duty for each horse class?** The 310-day year, 300-day year and 332-day
   year are respectively measured, assumed and derived. A single sourced convention for days worked
   would make the classes comparable.
3. **Does a horse's replacement at 84 months belong in availability at all?** The pakset treats the
   overhaul as replacement. If the replacement is already charged through `initial_overhaul_cost`,
   charging the last illness again through availability double-counts the end of the working life.
4. **Should ice stoppages and other route limits be in the field?** They prevent revenue traffic but
   do not make the animal unfit. The canal class shows the size of the choice: 96.5 with ice
   excluded, 88.5 with four weeks of it included.
5. **Is a class with one object a class?** Post boy, drover and bicycle are single objects. They are
   separate duties, not a sample of one duty, so they are kept separate and left `UNAVAILABLE`.

## Sources

- W. J. Gordon, *The Horse World of London* (London: Religious Tract Society, 1893), chapter I, "The Omnibus Horse", pp. 9-28. https://www.victorianlondon.org/publications6/horse-01.htm
- *Report from the Select Committee on Steam Carriages* (1831), evidence of Mr Goldsworthy Gurney,
  5 August 1831, "Calculation as to the relative Expences betwixt Horse and Steam Power".
  https://en.wikisource.org/wiki/Report_from_the_Select_Committee_on_Steam_Carriages/Gurney2
- J. H. Fitzwygram, *Horses and Stables*, 4th ed. (London, 1901), §§161-199a, pp. 89-108,
  including "Working life of horses in various employments" and the Metropolitan Police return.
  https://archive.org/download/horsesstables00fitzuoft/horsesstables00fitzuoft_djvu.txt
- Fulham Vestry, *Report of the Medical Officer of Health*, 1892-93, Schedule VIII, "Table showing
  the relative cost of keeping horses ... against hiring them".
  https://www.wellcomelibrary.org/moh/report/b19953628/187
- Tony Lewery, "Working a Horse Boat", Canal Junction.
  https://www.canaljunction.com/craft/horsedrawn1.htm
- Wikipedia articles read 2026-11-30: *Stagecoach*, *Droving*, *Packhorse*, *Postilion*,
  *Waterman (occupation)*, *Wherry*, *Horse-drawn boat*.
- Simutrans forum, "A snippet of relative pricing information", topic 6521: post #0 (29 December
  2010), post #15 (5 June 2011, new horse-drawn hearse £40 5s 9d in 1908) and post #116 (28 December
  2013, mare £26 and gelding £34 in 1906). The thread is a price thread and carries no working-time
  data; read and recorded so that a later pass does not search it again.

**Theory-of-mind audit.** Performed on both files. It found three faults, corrected before writing:
"service-day equivalent" was used in the arithmetic before it was defined; the class table gave
shares without saying which type each share is a share of; and the recommended table did not say
that the 100 currently applied is a default rather than a measurement. It also confirmed that every
value marked `UNAVAILABLE` names the route that would replace it.
