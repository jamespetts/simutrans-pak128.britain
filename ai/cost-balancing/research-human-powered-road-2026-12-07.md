---
status: draft
verified: New ex-15 working tree, 2026-12-07 (the .dat values were read from the working tree
  on 2026-12-07; the external sources in section 9 were fetched and read on 2026-12-07)
---
# Purchase price and annual upkeep of the three human-powered road objects

**Covers**: the money fields of the three `engine_type=bio` road vehicles in `New/bus/` whose
motive power is a person rather than an animal drawing a load: `bus/man_on_bicycle.dat`
(`MailBike`), `bus/post-boy.dat` (`post-boy`) and `bus/livestock_driver.dat`
(`LivestockDrover`). For each it states the measured purchase price and the measured annual
routine upkeep in GBP1900, shows the arithmetic that converts them to the engine's raw units, and
recommends values for `cost`, `fixed_cost`, `runningcost`, `max_running_cost` and the four overhaul
fields.

Binding rules: [evidence-standards](../evidence-standards.md) (field quantities),
[maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md) (project hard rule
21: a recurring cost is never a share of capital), [claim-tags](../claim-tags.md). Conversions:
[conversion-chains](../conversion-chains.md) and [vehicle-cost-model](../vehicle-cost-model.md).
Deflation series: `New/config/prices.tab`. Existing corpus for the same field:
[vehicle-cost/base-maintenance](../vehicle-cost/base-maintenance.md),
[vehicle-cost/horse-keep-totals](../vehicle-cost/horse-keep-totals.md),
[research-horse-carts-wagons-upkeep-2026-12-07](research-horse-carts-wagons-upkeep-2026-12-07.md).
Standing policy for the animal overhaul: [horse-availability-policy-2026-12-01](horse-availability-policy-2026-12-01.md).
Standing decision on the running-cost cap: [running-cost-cap-pass-2026-12-01](running-cost-cap-pass-2026-12-01.md).

**Nothing in this report has been applied.** No `.dat` file and no `New/ai/index.md` entry was
changed by this pass.

## 1. Field quantities

Quoted from the field register in [evidence-standards](../evidence-standards.md):

| Field | Quantity as the register defines it |
|---|---|
| `cost` | "Purchase or construction price of the object itself, excluding crew, fuel and station staff." |
| `fixed_cost` | "Monthly standing cost of the object itself." |
| `runningcost` | "Per-kilometre cost of the object itself at the start of the overhaul cycle." |
| `max_running_cost` | "Per-kilometre running cost at the end of the overhaul cycle, as an absolute value." |
| `maintenance`, `fixed_maintenance`, `fixed_cost` | "Routine, time-based upkeep that does not replace the asset ... The drivers are extent, traffic, component count and maintenance regime, **never construction price**." |
| `initial_overhaul_cost`, `max_overhaul_cost` | The money of one heavy works event, at the first event and at the top of the engine's sigmoid ([maintenance-decomposition](../vehicle-cost/maintenance-decomposition.md)). |
| `max_distance_between_overhauls`, `max_months_between_overhauls` | The distance and the calendar interval between heavy works events. A distance of 0 disables the distance trigger. |

## 2. Terms used in this report

- **GBP1900**: pounds sterling brought to the 1900 price level by dividing the nominal figure by the
  index for its own year and multiplying by 100: `nominal x 100 / index`. Vehicle capital uses the
  `vehicle purchase` series in `New/config/prices.tab`; vehicle upkeep uses the `general` series in
  the same file ([vehicle-cost-model](../vehicle-cost-model.md), "Engine scaling of the money
  fields").
- **Raw unit**: the number written in the `.dat` field. The engine stores money in hundredths of the
  displayed currency unit; the pakset's conversion from that unit to 1900 pounds is fixed by
  [conversion-chains](../conversion-chains.md), whose vehicle rows are the numbers used throughout
  this report.
- **Class**: "a group of like vehicles within a waytype and traction type that share the maintenance
  regime, duty, era and technology that determine the field quantity"
  ([evidence-standards](../evidence-standards.md), "What a class is").
- **Band**: the measured low-to-high range of a class's field quantity; an uncertainty around one
  class value, not a set of per-object values waiting to be assigned
  ([maintenance-not-a-share-of-capital](../maintenance-not-a-share-of-capital.md)).
- **Equipment**: for these three rows, the physical property that the engine buys and maintains,
  as distinct from the person who operates it. For `MailBike` it is the bicycle; for `post-boy` it
  is the riding horse together with its saddle, bridle and mail bag; for `LivestockDrover` it is the
  working dog together with the drover's stick and footwear.
- **Crew**: the person. All three sections declare `driver[5]=1`, which charges one person at staff
  grade 5, the general-labourer grade, from `New/config/staff.tab`. Crew wages are therefore already
  paid outside the vehicle fields and must not appear in `fixed_cost` or `runningcost`
  ([vehicle-cost-model](../vehicle-cost-model.md), "What these costs exclude"). Grade 5 is the
  "General labourer" line in `staff.tab` `[CODE New ex-15 working tree, 2026-12-07]`.
- **Artefact**: a `.dat` value that is not a price or a cost of anything, but the output of a rule
  applied to the row. Section 3.2 identifies the artefact that the three rows now carry.

## 3. The three rows as they stand

Read from the working tree on 2026-12-07 `[CODE New ex-15 working tree, 2026-12-07]`. Conversion:
capital `cost x 0.00049539` GBP1900 per vehicle; upkeep `fixed_cost x 0.00099078 x 12 =
fixed_cost x 0.01188936` GBP1900 per vehicle-year; distance `runningcost x 0.00005208` GBP1900 per
vehicle-kilometre ([conversion-chains](../conversion-chains.md)).

| Row | File | `cost` raw | Capital, GBP1900 | `fixed_cost` raw | Upkeep, GBP1900/yr | `runningcost` raw | GBP1900/km |
|---|---|---:|---:|---:|---:|---:|---:|
| `MailBike` | `bus/man_on_bicycle.dat` | 318,941 | 158.00 | 97 | 1.15 | 3 | 0.000156 |
| `post-boy` | `bus/post-boy.dat` | 318,941 | 158.00 | 97 | 1.15 | 3 | 0.000156 |
| `LivestockDrover` | `bus/livestock_driver.dat` | 3,100,595 | 1,536.01 | 1,598 | 19.00 | 27 | 0.001406 |

Arithmetic for the first row: `318,941 x 0.00049539 = 157.999`; `97 x 0.01188936 = 1.153`; `3 x
0.00005208 = 0.00015624`. For the third: `3,100,595 x 0.00049539 = 1,536.00`; `1,598 x 0.01188936 =
19.00`; `27 x 0.00005208 = 0.001406`.

### 3.1 What the numbers mean once converted

- The two mail rows carry a capital of 158 GBP1900, which is twice the top of the measured band for a
  complete four-wheeled horse-drawn van of 2 to 6 tons (45 to 75 GBP1900, in
  [research-horse-carts-wagons-upkeep-2026-12-07](research-horse-carts-wagons-upkeep-2026-12-07.md)
  section 4). It is not the price of a bicycle or of a saddled horse.
- The drover carries a capital of 1,536 GBP1900, about ten times the mail rows (`1,536 / 158 = 9.7`)
  and about nine times a complete four-horse passenger coach (`1,536 / 163.93 = 9.4`; the 163.93
  GBP1900 1760s measurement is carried in
  [research-horse-carts-wagons-upkeep-2026-12-07](research-horse-carts-wagons-upkeep-2026-12-07.md)
  section 4).
- The drover's `fixed_cost` converts to exactly 19.00 GBP1900 a year. The file's own comment says it
  was "Calibrated (approximately) to the cost of 'agricultural labourer' ... (£25/annum, assuming 10
  hours/day 6 days/week)". That is a wage. A wage is crew, and this row pays its crew from
  `staff.tab` through `driver[5]=1`, so the wage is charged twice.
- The mail rows' `fixed_cost` converts to 1.15 GBP1900 a year, which is 0.73 per cent of the 158.00
  GBP1900 beside it (`1.153 / 158.00 = 0.0073`). No real machine or animal is kept for three-quarters
  of one per cent of its purchase price a year.

### 3.2 The values are a class constant and an engine-life conversion, not prices

Two observations of the files establish the provenance without needing the pass that wrote them.

1. **`318,941` is shared with unrelated motor lorries.** In
   `New/ai/cost-balancing/vehicle-families.csv` the same capital appears on `mailbike`, `post-boy`,
   `leylanddaf65-2`, `thornycroftamazon-2` (three cargo fits) and `thornycroftbt-5`. A value that is
   identical on a 1885 postman's bicycle, a 1750 mounted rider and a 1986 Leyland DAF lorry is a
   class constant of the pass that wrote it, not a purchase price of any of them.
   `[CODE New ex-15 working tree, 2026-12-07]`
2. **`max_distance_between_overhauls=1051` is an engine life divided by the time factor.** In
   `New/ai/cost-balancing/wear-dat-targets.csv` all three rows carry the note `80000 / 76.0917
   (time-model factor)`. That is the 80,000 km life of a motor vehicle's major unit, divided by the
   pakset's time compression. A bicycle, a riding horse and a man walking have no 80,000 km major
   unit.

`running-cost-cap-pass-2026-12-01` already names these three sections as the only pakset sections
that carry a non-zero running cost and no cap, and leaves them "for a decision".

## 4. Research question 1: the Post Office postman's bicycle, 1885-1914

### 4.1 The Department's own contract price is not published

The Post Office was asked for it in Parliament and declined. Hansard, 5 March 1897, HC Deb vol 47
cc47-8: asked "what price has been paid", the Secretary to the Treasury replied that "the Department
does not itself provide the cycles, but grants an allowance of four shillings a week in each case,
the postman making his own arrangements as to purchase and maintenance", and that "It would not be
expedient to state the price paid for the bicycles."
`[LITERATURE:https://api.parliament.uk/historic-hansard/commons/1897/mar/05/cycle-posts-rural-districts]`

Hansard, 21 July 1898, HC Deb vol 62 cc650-1, records the nearest fact: the Postmaster General had
"under consideration tenders from 14 leading firms for a supply of 300 cycles to a specification
specially prepared by the engineer-in-chief to the Post Office". No price was given.
`[LITERATURE:https://api.parliament.uk/historic-hansard/commons/1898/jul/21/cycles-for-the-post-office]`

**The Post Office contract price is therefore `UNAVAILABLE`.** It is also the one figure that would
make the capital exact rather than a class value.

### 4.2 What the Department did, and what that fixes

The Postal Heritage Trust information sheet "Bicycles and Motorcycles" (Postal Heritage Trust, 2005)
states the sequence:

- A few early bicycles or "velocipedes" cost **£6 to £8 each before 1880**.
- In 1880 a tricycle experiment paid the riders **5s a week "for the tricycles' purchase and
  maintenance"**.
- "By 1895, sixty-seven cycle posts had been established ... using bicycles and tricycles provided
  by their riders. The riders received a weekly allowance in return. In 1895, the number of cycles
  used led to the weekly allowance being fixed at **four shillings per rider**."
- "Post Office bicycles were first officially introduced in 1896, when 100 were bought ... After this
  initial purchase, bicycles were specially made for the Post Office", until 1904, when the
  specification was abandoned and manufacturers quoted on their own patterns; the standard design
  returned in 1929.
- "The cycles ... were required to carry loads weighing up to **50 lbs**, and had to last at least
  **four years**." Repairs were "carried out by local tradesmen with parts supplied by the Post
  Office".
  `[LITERATURE:https://www.gbps.org.uk/information/downloads/postal-museum/BPMA_Info_Sheet_Bicycles_web.pdf]`

Two consequences for this report:

1. The object is a **carrier bicycle** carrying mail, not a sports roadster. The load requirement is
   the Department's own 50 lb.
2. The 4s weekly allowance is **not** a cost figure. It covered purchase and maintenance *and*
   remunerated the rider: Hansard, 19 July 1897, HC Deb vol 51 cc413-4, states that the object of
   the grant "is simply to remunerate the boys for placing the machines at the disposal of the
   Department". It is therefore used below only as an upper-bound cross-check.

### 4.3 Purchase price, measured

All prices are new machines, retail unless stated. Deflation uses `vehicle purchase` in
`New/config/prices.tab`.

| Year | Machine | Price as stated | Index | GBP1900 | Grade |
|---|---|---|---:|---:|---|
| pre-1880 | Post Office trial bicycles ("velocipedes") | £6 to £8 each | 75 (1879) | 8.00-10.67 | STATED (heritage body) |
| 1884-85 | B.S.A. safety bicycle, "over 1,500 ... sold, the price being £9-9s." | £9 9s | 74 (1885) | **12.77** | STATED (company history) |
| 1896 | New bicycle, general market "from £10 to £30", expected to settle "between five and seven pounds" | £10-£30 | 79 | 12.66-37.97 | STATED (periodical, OCR) |
| 1898 | Stanleigh light roadster, Spencer, Turner and Boldero, London | £11 17s 6d | 83 | 14.31 | MEASURED (retail catalogue) |
| 1908 | Kynoch tradesman's **carrier** bicycle, "complete with carrier, but without basket" | £7 7s | 91 | **8.08** | MEASURED (trade show report) |
| 1908 | Roadsters at the Stanley Show, lowest and highest quoted | £5 5s to £14 14s | 91 | 5.77-16.15 | MEASURED (trade show report) |
| 1910 | Roadsters at the Stanley Show, lowest and highest quoted | £6 6s to £13 13s | 89 | 7.08-15.34 | MEASURED (trade show report) |
| 1912 | "from about six guineas, up to roughly £15 with a three-speed gear and gear-case" | £6 6s to £15 | 95 | 6.63-15.79 | STATED (handbook) |

Sources: the B.S.A. figures and the Otto comparison (200 "Ottos" at £13 each contract, retailed at
£21) are from the B.S.A. company history transcribed at
`[LITERATURE:https://www.gracesguide.co.uk/BSA:_Bicycles]`; the 1908 and 1910 retail prices are the
Stanley Show reports of the *Cycle and Motor Trades Review*, transcribed at
`[LITERATURE:https://www.gracesguide.co.uk/1908_Stanley_Show:_Cycles]` and
`[LITERATURE:https://www.gracesguide.co.uk/1910_Stanley_Show:_Cycles]`; the 1898 price is the
Spencer, Turner and Boldero price list and diary for 1898
`[LITERATURE:https://www.insideoutlibrary.com/p/ia-pricelistdiaryfo00spen-539-416]`; the 1896 range is
*The Spectator*, 30 May 1896, p. 13 `[LITERATURE:https://archive.spectator.co.uk/article/30th-may-1896/14/the-social-effect-of-bicycling]`;
the 1912 range is *The Encyclopaedia of Sport and Games*, vol. 2, "Cycling, II. Buying a Bicycle"
`[LITERATURE:https://cyclearchive.com/books/the-sportsman-encylopaedia-of-sport-vol2-1911/]`.

**The measured band for a new bicycle of this class, 1885-1914, is 5.77 to 16.15 GBP1900.** The
introduction-year measurement (1884-85, £9 9s) deflates to **12.77 GBP1900** and is the value this
report recommends, for three reasons: it is dated to the row's `intro_year=1885`; it is a
manufacturer's price for the first widely sold safety bicycle, which is the machine a postman would
have bought in that year; and B.S.A. is one of the firms that later tendered for Post Office
specifications.

The band excludes one figure that is not the workaday machine: the 1896 top of £30, which deflates to
37.97 GBP1900 and is six times the £5 at which the same article expected the market to settle. That
price is the top of the market at the height of the cycle boom, not what a post office paid.

A caution: the B.S.A. statement does not say whether £9 9s was the factory price or the retail price.
The same source's Otto figures show a 1.6 factor between the two (£13 contract against £21 retail),
so the retail price of the 1885 B.S.A. machine may have been up to about £15 nominal, or 20 GBP1900.
The band above spans that uncertainty and the recommendation sits at its centre.

### 4.4 Annual upkeep, measured

The Post Office kept a reporting threshold on exactly this quantity. *The Telegraph and Telephone
Journal*, vol. 12 no. 138, September 1926, "Notes on Telegraph Practice" by G. T. Archibald,
section XIX:

> "A close watch is kept on the cost of upkeep of cycles and all cases in which the annual cost
> exceeds £4 5[s.] is reported to the Controller of Stores Department. Major repairs are usually
> performed by local tradesmen, the parts being supplied by the Post Office. The riders of official
> bicycles receive an allowance of 1s. per week for cleaning their machines and affecting minor
> adjustments outside their official hours of duty."

`[LITERATURE:http://www.samhallas.co.uk/repository/journals/Telegraph_&_Telephone_Journal/T&T%20Journal%20Vol%2012%20No%20138%20Sep%201926.pdf]`
(the OCR prints the pence mark as "5i."; the figure is £4 5s).

This is the only measured British figure found for the annual upkeep of a Post Office bicycle. Its
arithmetic: `£4 5s = £4.25` nominal 1926; `general` index 1926 = 201; `4.25 x 100 / 201 = 2.11`
GBP1900 a year.

Two qualifications govern its use:

- **It is an upper bound, not a mean.** The Department reported the *cases that exceeded* it, so the
  normal cost of a machine was at or below £4 5s. Using it as the class value therefore overstates
  upkeep rather than understating it.
- **It is dated 1926.** The arrangement it describes — major repairs by local tradesmen, parts from
  the Post Office — is the arrangement the Postal Heritage Trust describes for the 1904-1928 period,
  and the machine is the same class. It is not a measurement of an 1885 machine.

The rider's 1s a week for cleaning and minor adjustment is **not** part of this figure: it is a
payment to the person, and in this pakset the person is paid from `staff.tab`.

### 4.5 Cross-check against the allowance

The 4s weekly allowance of 1895-99, which covered purchase and maintenance together, is £10.40
nominal, or 11.06 GBP1900 at index 94. The recommended annual charge implied by section 8 is
`12.77 / 4 + 2.11 = 5.30` GBP1900 a year. The allowance is therefore about twice the cost, which is
the right order for a payment that also remunerates the rider. This is a consistency check on the
order of magnitude, not a derivation.

## 5. Research question 2: the mounted post-boy, 1750-1855

### 5.1 What the object contains

`post-boy` has `weight=1`, `speed=12`, `is_sidewalker=1` and carries `freight=Post`. The object is
therefore the horse **and** the rider and the mail; because `driver[5]=1` pays the rider, the
`cost` and `fixed_cost` fields must cover the horse, saddle, bridle and mail bag only.

The pakset already carries a measured horse of this class. `bus/horse-hackney.dat`
`road-horse-hackney-single` has `cost=111024`, which is `111,024 x 0.00049539 = 55.00` GBP1900, and
`fixed_cost=3785`, which is `3,785 x 0.01188936 = 45.00` GBP1900 a year
`[CODE New ex-15 working tree, 2026-12-07]`.

### 5.2 Horse purchase prices, measured

| Year | Animal | Price as stated | Index | GBP1900 | Source and grade |
|---|---|---|---:|---:|---|
| 1760 | Manchester stage-coach horses | about £20 each | 51 | 39.22 | Hanforth accounts, MEASURED (carried in [research-pricing-report-6](research-pricing-report-6.md)) |
| 1797 | Gentleman's coach horse or good hunter | 30 guineas | 82 | 38.41 | *Annals of Agriculture* 28, 413, STATED (secondary) |
| 1831 | Stage-coach horse | £20 to £30 | 100 | 20.00-30.00 | Gurney, Select Committee 1831, MEASURED |
| 1893 | London **mail** horse | £36 | 78 | 46.15 | Gordon, *Horse World of London*, ch. 4, MEASURED |
| 1893 | London cab horse | £30 | 78 | 38.46 | Gordon, ch. 2, MEASURED |
| 1890 | Battersea vestry cart horses | £55 14s | 84 | 66.31 | Battersea MOH 1890, MEASURED |
| 1890-91 | Fulham vestry cart horses, 20 bought in 1890 | £47 to £62 10s, 17 of 20 at £55-£60 | 84 | 55.95-74.40 | Fulham MOH, MEASURED |

The horse-price ladder is in [research-pricing-report-6](research-pricing-report-6.md) section 2.1;
the rows above are its own. Reading it: a **riding** horse is 38.41 to 46.15 GBP1900 at 1760, 1797 and
1893, with the 1831 stage-coach horses at 20.00 to 30.00; a heavy London cart horse of the 1890s is
55.95 to 74.40. The pakset's £55 for the hackney is 8.85 above the top of the riding band and just
below the bottom of the cart band; read as a nominal 1750 price it is £30 16s, which matches the 1797
"30 guineas" for a good hunter.

### 5.3 Saddle, bridle and mail bag

| Year | Item | Price as stated | Index | GBP1900 | Source and grade |
|---|---|---|---:|---:|---|
| 1755-65 | "Bare" saddle, London saddler's advertisement | 25s | 51 | 2.45 | Rusbridge thesis quoting the *London Daily Advertiser*, MEASURED |
| 1755-65 | "Common" saddle | 28s | 51 | 2.75 | same, MEASURED |
| 1775 | "Best hunting saddle with silver plated tuft nails", town-made polished stirrups, stitched leathers, spring web girths | £2 12s 6d | 64 | 4.10 | Richard Raithby, saddler, bill of 9 February 1775, The National Archives DD/E/170/8, MEASURED |
| 1775 | Town-made polished snaffle bridle, brown headstole and rein | 10s 6d | 64 | 0.82 | same bill, MEASURED |

Sources: the 1775 saddler's bill is catalogued at
`[LITERATURE:https://discovery.nationalarchives.gov.uk/details/r/a738d7cb-0107-4935-8ac4-ee0c76b05bd2]`
(Nottinghamshire Archives, DD/E/170/8); the 1755-65 advertisements are quoted in Thomas Benjamin Sykes
Rusbridge, *The Culture of Materials and Leather Objects in Eighteenth-Century England* (PhD thesis,
University of Birmingham, 2019), chapter 4
`[LITERATURE:https://etheses.bham.ac.uk/id/eprint/10196/1/Rusbridge2020PhD.pdf]`.

A post-boy's saddle is a working saddle, not a best hunting saddle with silver-plated nails. The
measured pair of components is therefore **2.45 to 2.75 GBP1900 for a plain saddle** and **0.82
GBP1900 for a bridle**, a combined **3.27 to 3.57 GBP1900**; the deluxe 1775 bill gives the top of
the band at **4.92 GBP1900** for saddle and bridle together.

**The mail bag or portmanteau price is `UNAVAILABLE`.** No Post Office or saddler's price for one was
found. It is a leather bag of a few shillings and is not separated here.

### 5.4 Annual keep, measured

The measured band already in the corpus, from itemised London accounts of 1876-1897, is **£28 to £60
a year, with a central value of about £45**, covering feed, farriery, veterinary attention, stabling,
bedding and harness, and **excluding the wages of the man and the depreciation of the animal**
([vehicle-cost/base-maintenance](../vehicle-cost/base-maintenance.md) section on horses;
[vehicle-cost/horse-keep-totals](../vehicle-cost/horse-keep-totals.md), "The range for a working
horse's annual keep in the nineteenth century"). The four complete horse-only accounts sit at £28 6s
(London General Omnibus Company, 1893), £44 16s 7d (Wandsworth, 1897), £56 18s 5d (Fulham,
1892-93) and £59 13s 6d (London coal wharf, 1830).

An earlier and independent observation, from the post-boy's own era, is Jervis, *The Traveller's
Oracle* (1827), Estimate No. 1: a saddle horse kept in the owner's stable costs **£24 6s 11d a
year** for food, shoeing and the horse duty, "exclusive of Stable Rent — Interest of Money paid for
the purchase of the Horses — Saddles — Bridles — Horse Cloths, &c. — Farrier's Bills for Physic —
Turnpikes — Travelling Expenses — Groom's Wages and Livery"
`[LITERATURE:https://www.gutenberg.org/cache/epub/70726/pg70726-images.html]`. It excludes stabling
and harness, so it is a floor rather than a complete keep figure, and it shows that the 1750-1855
keep was below the London 1890s band.

**The corpus value of 45.00 GBP1900 a year is used**, because it is the measured central value of
the class and because the pakset's `road-horse-hackney-single` already carries it. The same figure
therefore does two things at once: it prices the same animal, and it keeps one quantity on one
source. The band spans several years, so no single year is deflated: the corpus converts it at the
1900 price level directly, and its own table gives 3.9 GBP1900 a month for the £45 central value
([vehicle-cost/base-maintenance](../vehicle-cost/base-maintenance.md), "Horses, from the itemised
London accounts of 1876-1897").

### 5.5 The post-boy's own capital

`55.00` (horse, the pakset's measured class value) `+ 3.27` (a plain saddle and a bridle, the bottom
of the measured band) `= 58.27` GBP1900; the deluxe 1775 pair gives `55.00 + 4.92 = 59.92`.

The recommendation is **58.27**: a post-boy rides a working saddle, and the best hunting saddle with
silver-plated nails is not the class.

The measured riding-horse band alone would give `38.41 to 46.15 + 3.27 to 4.92 = 41.68 to 51.07`
GBP1900 (or 23.27 to 35.00 with the 1831 stage-coach horses). The recommendation is 58.27, which is
7.20 above the top of that band and 14 per cent above it. The difference is one question, not two:
whether the pakset's horse object is priced at the 1760-1897 riding-horse level (about 42 to 51
GBP1900) or at the 1890s London horse level (£55). Because `road-horse-hackney-single` already
answers it at £55, this report follows that answer for the post-boy and records the alternative as
open question 1. A single-object answer set at £45 would change both rows by the same argument.

## 6. Research question 3: the drover on foot, 1700-1921

### 6.1 The object has no vehicle

`LivestockDrover` at `speed=5`, `weight=0.75` and `payload=35` of `livestock` is a man walking
livestock along a road. There is no cart, no harness and no horse: what the man owns is a working dog,
a stick and his own footwear. The `cost` field therefore has no vehicle to price.

### 6.2 The dog

| Question | Result | Basis |
|---|---|---|
| Price of a working sheepdog or drover's dog, 1700-1900 | **`UNAVAILABLE`** | No price was found. Youatt, *The Dog* (1845), says only that "A good drover's dog is worth a considerable sum; but the breed is too frequently and injudiciously crossed at the fancy of the owner". `[LITERATURE:https://darwin-online.org.uk/converted/pdf/1845_Youatt_Dog_CUL-DAR.LIB.694.pdf]` |
| Price of a trained sheepdog at a trial sale | £80 for a trial winner in 1902 | A show and trial price, not the price of an ordinary working dog; Theunissen, *Humanimalia* 15.2 (2025), quoting *The Field*, 16 August 1902, p. 315 `[LITERATURE:https://humanimalia.org/article/download/20155/25223/61411]` |
| Annual keep | **`UNAVAILABLE`** as money. The dog was fed from the household and the farm, and a sheepdog was **exempt from the dog licence**, so no duty was paid on it. | Hansard, HL Deb 12 March 1891, vol 351 cc741-4: the exemption was granted to dogs "to attend or watch cattle or sheep" `[LITERATURE:https://api.parliament.uk/historic-hansard/lords/1891/mar/12/question-observations-1]`; Rawdon Briggs Lee, *A History and Description of the Modern Dogs of Great Britain and Ireland* (1894), "the farmer and agriculturist can keep him without paying a licence to the State" `[LITERATURE:https://chestofbooks.com/animals/dogs/Non-Sporting/The-Collie-Or-Sheep-Dog-Part-2.html]` |

### 6.3 What that means for the fields

The drover's economic weight in the pakset is his wage, which `driver[5]=1` already charges from
`staff.tab`. His equipment is a dog and a stick. No measurement of either was found, so:

- the capital and the upkeep cannot be **measured** values;
- the present 1,536.01 GBP1900 capital and 19.00 GBP1900 a year are not measurements either — they
  are an artefact (section 3.2) and a wage (section 3.1);
- project hard rule 21 forbids replacing them with a share of capital, and the absolute rule in the
  project instructions forbids presenting an unmeasured figure as a measurement.

The recommendation in section 8 is therefore a stated **assumption**, labelled as such on the row,
with the band it lies in and an open question for the source that would replace it. The user may
instead prefer to leave the two fields `UNAVAILABLE`; both options are set out.

## 7. Deflation arithmetic

`fixed_cost = GBP1900 per vehicle-year / 0.01188936`; `cost = GBP1900 / 0.00049539`.

| Quantity | Nominal | Year | Index | GBP1900 | Raw |
|---|---|---|---:|---:|---:|
| Bicycle purchase, B.S.A. safety | £9 9s = 9.45 | 1885 | 74 | `9.45 x 100 / 74 = 12.77` | `12.77 / 0.00049539 = 25,778` |
| Bicycle upkeep, Post Office threshold | £4 5s = 4.25 | 1926 | 201 | `4.25 x 100 / 201 = 2.11` | `2.11 / 0.01188936 = 177` |
| Post-boy horse | — | — | — | 55.00 (corpus) | `55.00 / 0.00049539 = 111,024` |
| Post-boy saddle, plain | 25s = 1.25 | 1760 | 51 | `1.25 x 100 / 51 = 2.45` | — |
| Post-boy bridle, snaffle | 10s 6d = 0.525 | 1775 | 64 | `0.525 x 100 / 64 = 0.82` | — |
| Post-boy total capital | — | — | — | `55.00 + 2.45 + 0.82 = 58.27` | `58.27 / 0.00049539 = 117,625` |
| Post-boy upkeep | — | — | — | 45.00 (corpus) | `45.00 / 0.01188936 = 3,785` |
| Drover equipment | assumption | — | — | 2.00 | `2.00 / 0.00049539 = 4,037` |
| Drover dog keep | assumption | — | — | 1.00 | `1.00 / 0.01188936 = 84` |

Checks: `25,778 x 0.00049539 = 12.769`; `177 x 0.01188936 = 2.104`; `117,625 x 0.00049539 =
58.272`; `3,785 x 0.01188936 = 45.001`; `4,037 x 0.00049539 = 2.000`; `84 x 0.01188936 = 0.999`.

## 8. Recommended values

**Presented so the user can review the arithmetic. Not applied.**

| Field | `MailBike` | `post-boy` | `LivestockDrover` |
|---|---:|---:|---:|
| `cost` | **25,778** | **117,625** | **4,037** (assumption) |
| `fixed_cost` | **177** | **3,785** | **84** (assumption) |
| `runningcost` | **0** | **0** | **0** |
| `max_running_cost` | **0** | **0** | **0** |
| `initial_overhaul_cost` | **25,778** | **111,024** | **4,037** (assumption) |
| `max_overhaul_cost` | **25,778** | **111,024** | **4,037** (assumption) |
| `overhauls_before_max_cost` | 1 | 1 | 1 |
| `max_distance_between_overhauls` | **0** | **0** | **0** |
| `max_months_between_overhauls` | **48** | **84** | **84** (assumption) |
| Grade | MEASURED; interval ESTIMATE | MEASURED; interval ESTIMATE | ASSUMPTION |
| Confidence | medium | medium | very low |

### 8.1 Why each choice

- **`cost`.** Each is the purchase price of the equipment in section 2, deflated at the row's own
  era. The bicycle is measured at its introduction year. The post-boy is the pakset's measured horse
  plus a measured saddle and bridle. The drover's is an assumption, because no measurement exists.
- **`fixed_cost`.** The bicycle's is the Post Office's own measured annual cycle-upkeep threshold,
  and is an upper bound. The post-boy's is the corpus's measured central horse keep, which includes
  harness and therefore the saddle and bridle. The drover's is an assumption for the dog's food.
- **`runningcost` = 0 for all three.** No source read measures a per-kilometre cost for a bicycle, a
  ridden horse or a walking man. For the horse the corpus already holds that the keep is entirely
  time-based and that "the animal rule has no distance-based maintenance"
  (`bus/horse-hackney.dat` comment; [vehicle-cost/base-maintenance](../vehicle-cost/base-maintenance.md):
  "the horse itself is a separate object and its keep is entirely time-based, which is correct").
  The same reasoning applies to the bicycle and the drover: tyres and shoes are consumed by distance,
  but no measured rate per kilometre exists, and inventing one would put an unmeasured value in a
  measured field.
- **`max_running_cost` = 0.** The direction of 2026-12-01
  ([running-cost-cap-pass-2026-12-01](running-cost-cap-pass-2026-12-01.md)) is that a zero running
  cost takes a zero maximum. That document names these three sections as the outstanding case and
  offers "a cap equal to the base rate (no rise with wear, which matches the animal and human-powered
  rule that the keep is a standing charge)" as a candidate. Setting `runningcost` to 0 resolves the
  case in the direction the same document describes.
- **`max_distance_between_overhauls` = 0.** The standing horse policy
  ([horse-availability-policy-2026-12-01](horse-availability-policy-2026-12-01.md), "The overhaul
  distance returns to 0") withdraws the distance trigger for animals because the overhaul is the
  animal's death, which is a point in time, not a distance. The same document records that the
  distance it withdraws had been set to "the distance the animal works in 84 months". The 1,051 km
  now on these rows is the 80,000 km engine life of a motor vehicle divided by the time compression
  (section 3.2) and describes nothing about a bicycle, a horse or a man.
- **`max_months_between_overhauls`.** 84 for the post-boy is the horse policy's value, and the
  overhaul is the horse's replacement. 48 for the bicycle is the Postal Heritage Trust's statement
  that Post Office cycles "had to last at least four years"; it is an ESTIMATE for the 1885-1914
  period, because the four-year requirement is recorded for the 1929 standard design. 84 for the
  drover is an assumption.
- **`initial_overhaul_cost` and `max_overhaul_cost`.** For the post-boy both are **111,024**, which
  is the horse alone at 55.00 GBP1900, not the whole 58.27: the saddle, bridle and bag survive the
  horse. This follows the horse policy's rule that the overhaul is "charged at 100 per cent of the
  capital cost of a new animal", applied to the animal inside the object. For the bicycle both equal
  the whole machine, which is the same rule applied to a machine that is replaced rather than
  repaired at the end of its life. `overhauls_before_max_cost=1` with equal first and maximum costs
  is the pattern `bus/horse-hackney.dat` already uses.
- **The drover's overhaul.** A working dog dies and is replaced, so the shape of the animal rule
  applies, but a dog's working life is not measured in the sources read. 84 months is carried over
  from the horse policy as an assumption. A user who prefers no overhaul event at all should set
  `max_distance_between_overhauls=0` and `max_months_between_overhauls=0` and both overhaul costs to
  0; the fields would then charge nothing.
- **Left unchanged.** `increase_maintenance_after_years=25`, `years_before_maintenance_max_reached=75`
  and `increase_maintenance_by_percent=250` on `LivestockDrover` are the obsolescence ramp, not a
  price, and no evidence in this pass bears on them.

### 8.2 The effect on each row

| Row | Capital before | Capital after | Upkeep before | Upkeep after |
|---|---:|---:|---:|---:|
| `MailBike` | 158.00 | 12.77 | 1.15 | 2.11 |
| `post-boy` | 158.00 | 58.27 | 1.15 | 45.00 |
| `LivestockDrover` | 1,536.01 | 2.00 | 19.00 | 1.00 |

The drover's row falls by a factor of 768 in capital and 19 in upkeep. That is the size of the error,
not a balance adjustment: a man walking a flock is not a motor lorry, and the 1,536.01 GBP1900 beside
him is the same class constant that a 1986 Leyland DAF lorry carries (section 3.2).

## 9. Sources read

Every row was fetched and read on 2026-12-07.

| # | Source | Reference | URL | What it supplied |
|---|---|---|---|---|
| 1 | Hansard, HC Deb 5 March 1897, vol 47 cc47-8 | "Cycle Posts (Rural Districts)" | https://api.parliament.uk/historic-hansard/commons/1897/mar/05/cycle-posts-rural-districts | the 4s weekly allowance for a postman's own cycle, covering purchase and maintenance; the refusal to state the price paid |
| 2 | Hansard, HC Deb 21 July 1898, vol 62 cc650-1 | "Cycles for the Post Office" | https://api.parliament.uk/historic-hansard/commons/1898/jul/21/cycles-for-the-post-office | tenders from 14 firms for 300 cycles to the Post Office's own specification; no price |
| 3 | Hansard, HC Deb 19 July 1897, vol 51 cc413-4 | "Post Office Cycles" | https://api.parliament.uk/historic-hansard/commons/1897/jul/19/post-office-cycles | the purpose of the allowance: "to remunerate the boys for placing the machines at the disposal of the Department" |
| 4 | Hansard, HC Deb 13 December 1906, vol 167 c641 | "Cycle Postmen" | https://api.parliament.uk/historic-hansard/commons/1906/dec/13/cycle-postmen | the special allowance for cleaning and minor repairs; the definition of "minor repairs" |
| 5 | Postal Heritage Trust, *Bicycles and Motorcycles* (information sheet, 2005) | Archive information sheet, sources POST 10, POST 30, POST 33, Shipway 1934 | https://www.gbps.org.uk/information/downloads/postal-museum/BPMA_Info_Sheet_Bicycles_web.pdf | £6-£8 for pre-1880 bicycles; 5s a week in 1880; 4s a week from 1895; 100 bought in 1896; own specification to 1904; 50 lb load; "had to last at least four years"; repairs by local tradesmen with Post Office parts |
| 6 | G. T. Archibald, "Notes on Telegraph Practice", *The Telegraph and Telephone Journal*, vol. 12 no. 138, September 1926, pp. 257-260 | section XIX, "Concerning the Delivery of Telegrams" | http://www.samhallas.co.uk/repository/journals/Telegraph_&_Telephone_Journal/T&T%20Journal%20Vol%2012%20No%20138%20Sep%201926.pdf | "all cases in which the annual cost exceeds £4 5[s.] is reported to the Controller of Stores Department"; 4,000 machines; major repairs by local tradesmen |
| 7 | B.S.A. company history, transcribed | "BSA: Bicycles" | https://www.gracesguide.co.uk/BSA:_Bicycles | the 1884-85 B.S.A. safety bicycle at £9 9s; the Otto contract at £13 against a £21 retail |
| 8 | *Cycle and Motor Trades Review*, Stanley Show reports, 1908 and 1910, transcribed | "1908 Stanley Show: Cycles", "1910 Stanley Show: Cycles" | https://www.gracesguide.co.uk/1908_Stanley_Show:_Cycles and https://www.gracesguide.co.uk/1910_Stanley_Show:_Cycles | retail prices of roadsters and of a tradesman's carrier bicycle, £5 5s to £14 14s |
| 9 | Spencer, Turner and Boldero, *Price list and diary for 1898* | London cycle retailer's catalogue, p. 470 | https://www.insideoutlibrary.com/p/ia-pricelistdiaryfo00spen-539-416 | Stanleigh light roadster, £11 17s 6d |
| 10 | *The Spectator*, 30 May 1896, p. 13 | "The Social Effect of Bicycling" | https://archive.spectator.co.uk/article/30th-may-1896/14/the-social-effect-of-bicycling | bicycles at "from £10 to £30", expected to settle "between five and seven pounds" |
| 11 | *The Encyclopaedia of Sport and Games*, vol. 2 (1912) | "Cycling, II. Buying a Bicycle" | https://cyclearchive.com/books/the-sportsman-encylopaedia-of-sport-vol2-1911/ | "from about six guineas, up to roughly £15 with a three-speed gear and gear-case" |
| 12 | The National Archives, Nottinghamshire Archives DD/E/170/8 | Richard Raithby (receipted by John Simpson), bill of 9 February 1775, £3 17s | https://discovery.nationalarchives.gov.uk/details/r/a738d7cb-0107-4935-8ac4-ee0c76b05bd2 | best hunting saddle £2 12s 6d; snaffle bridle 10s 6d |
| 13 | T. B. S. Rusbridge, *The Culture of Materials and Leather Objects in Eighteenth-Century England* (PhD thesis, Birmingham, 2019), ch. 4 | quoting the *London Daily Advertiser* for William Wyatt, Chancery Lane | https://etheses.bham.ac.uk/id/eprint/10196/1/Rusbridge2020PhD.pdf | "Bare" saddles at 25s, "Common" at 28s, ladies' hunting side saddles at 36s |
| 14 | John Jervis, *The Traveller's Oracle* (London, 1827), Estimate No. 1 | Project Gutenberg ebook 70726 | https://www.gutenberg.org/cache/epub/70726/pg70726-images.html | a saddle horse kept in the owner's stable at £24 6s 11d a year, with the excluded heads named |
| 15 | W. Youatt, *The Dog* (1845), "The Sheep-dog" | Darwin Online, CUL-DAR.LIB.694 | https://darwin-online.org.uk/converted/pdf/1845_Youatt_Dog_CUL-DAR.LIB.694.pdf | "A good drover's dog is worth a considerable sum"; the drover's dog as a distinct larger type |
| 16 | Hansard, HL Deb 12 March 1891, vol 351 cc741-4 | Lord Stanley of Alderley, on the dog licence | https://api.parliament.uk/historic-hansard/lords/1891/mar/12/question-observations-1 | the exemption of dogs kept "to attend or watch cattle or sheep" from the dog licence |
| 17 | Rawdon Briggs Lee, *A History and Description of the Modern Dogs of Great Britain and Ireland* (1894), "The Collie or Sheep Dog" | Non-Sporting Division, part 2 | https://chestofbooks.com/animals/dogs/Non-Sporting/The-Collie-Or-Sheep-Dog-Part-2.html | "the farmer and agriculturist can keep him without paying a licence to the State"; the 7s 6d duty if the exemption is lost |
| 18 | B. Theunissen, "My Kingdom for a Barking Dog!", *Humanimalia* 15.2 (2025) | quoting *The Field*, 16 August 1902, p. 315 | https://humanimalia.org/article/download/20155/25223/61411 | a trial-winning dog sold for £80 in 1902, as a show-and-trial price only |
| 19 | `New/ai/cost-balancing/research-pricing-report-6.md` | horse purchase prices 1790s-1922 | (in this repository) | the horse price ladder used in section 5.2: 1760 coach horses, 1797 hunter, 1831 stage coach, 1893 London mail, cab and cart horses, 1890 vestry horses |

### 9.1 Access failures

- **Postmaster General annual reports** (gbps.org.uk): the 1903 (no. 49) and 1914 (no. 60) reports
  were requested and returned a Cloudflare challenge page instead of a PDF. Only the search index
  text was available, which is why section 4.2 quotes the Postal Heritage Trust sheet rather than
  the reports themselves. No cycle price or repair figure was obtained from either report.
- **The Post Office contract price for a bicycle**: not published (source 1).
- **A Post Office cycle repair account**: not found. Source 6 gives the Department's reporting
  threshold, which is an administrative control, not an account.
- **A price for a drover's dog or a sheepdog's annual keep**: not found in the sources read.

## 10. Open questions

1. **Which horse level does the pakset use?** `road-horse-hackney-single` carries 55.00 GBP1900 and
   `post-boy` is recommended to match it. The measured riding-horse prices of the post-boy's era
   (1760-1897) are 38.41 to 46.15 GBP1900. If the user prefers the era-measured level, both rows move
   together, by about 10 GBP1900.
2. **Is the bicycle's four-year life a fair class value?** The requirement is recorded for the 1929
   standard design. A 1904-1928 Post Office cycle, or a pre-1904 machine, may have been replaced on a
   different interval.
3. **Would the user accept an assumed value for `LivestockDrover`?** The alternative is to mark
   `cost` and `fixed_cost` `UNAVAILABLE` and leave the artefact in place, which is worse for the
   player and no more truthful.
4. **Should the drover carry an overhaul at all?** Section 8 recommends a dog replacement at 84
   months as an assumption; setting both triggers to 0 removes the event.
5. **What would price a drover's dog?** An estate or farm account that records a dog bought or sold,
   a droving contract that includes the dog, or a sheriff's valuation in a theft case. None was
   found on the surfaces searched.

## 11. Theory-of-mind audit

Performed. The report was read back as a reader who knows nothing of the session or the pakset.

- Every term with a special meaning is defined in section 2 before it is used: GBP1900, raw unit,
  class, band, equipment, crew, artefact. The distinction between "equipment" and "crew" is the
  distinction the report's whole argument rests on, so it is stated first.
- Each row is named by its exact `.dat` name and file path, and each external source by URL and page.
- The arithmetic in sections 3, 7 and 8 is written out, so a reader can recompute any figure.
- The four grades are used consistently: MEASURED for a price or cost taken from a document that
  states it, STATED for a document that states a range without a supporting account, ESTIMATE for a
  value derived from another measurement, ASSUMPTION for a value with no measurement behind it at
  all. Section 8 grades every row, so no reader can mistake the drover's figures for measurements.
- Corrections made while drafting: the report first described the current capital as "the 1950 petrol
  lorry price", which the files do not support — the same constant sits on a 1933 Thornycroft and a
  1986 Leyland DAF, so section 3.2 states the file observation instead; the overhaul for the post-boy
  was first described as the whole object's capital, which would have replaced the saddle with the
  horse, so section 8 sets it at the horse alone; and the 4s weekly allowance was first treated as a
  cost, so section 4.2 now states what it is and section 4.5 uses it only as an order-of-magnitude
  check.
- Residual risk: the 1885 B.S.A. price may be a factory price rather than a retail price, which the
  same source's Otto figures suggest could add up to 60 per cent. Section 4.3 states the risk and the
  band that contains it rather than choosing silently. A reader who rejects the 1885 anchor still has
  the 1898 and 1908 retail prices, and the recommendation lies inside their range.
