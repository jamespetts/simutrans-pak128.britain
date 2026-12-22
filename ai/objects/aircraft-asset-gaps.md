---
status: draft
verified: New ex-15 @ 96f459812, 2026-12-22
---
# Aircraft asset gaps (current register)

**Covers**: the coverage audit of passenger aircraft in `New/air/` (including the `air192/` and
`air256/` folders) against the types significant on UK domestic and near-European routes, roughly
up to 3,000 km, from 1909 to 2026. Parent: [vehicle](vehicle.md).

## Scope and comparison basis

- **UK short-haul aircraft** in this register means passenger aircraft significant on UK domestic
  and near-European routes of up to roughly 3,000 km during the pakset's 1909–2026 period. The
  scope includes British-built types and foreign types important to UK operators.
- **Near-European** covers UK domestic routes, the Republic of Ireland, the Channel Islands, the
  Isle of Man, and continental European and nearby destinations within that range.
- **UK significance** is judged from the strength of evidence that a type was operated in
  service by UK airlines, or was a British-built type in widespread UK service. Cargo-only
  types, military variants and long-haul widebodies are outside the scope; mail and cargo
  sections of an in-scope passenger type count as coverage of that type.
- Coverage is checked against the live `Obj=vehicle` sections in `New/air/**/*.dat`, including
  `New/air/air192/` and `New/air/air256/`. Each `.dat` is split into object sections at its
  `---` separator lines, because one file can define several objects (for example a passenger
  variant, a high-density variant and a cargo or mail variant). A type counts as covered when any
  live section defines it, whatever the capacity slot or filename. `[CODE New ex-15 @ 96f459812]`
- The audit reads the live `.dat` files directly and matches object names, not filenames or a
  generated scratch inventory; object names can differ from filenames, and generated inventories
  under `New/ai/temp/` are not authoritative. `[CODE New ex-15 @ 96f459812]`
- The priority order below is an editorial assessment of the coverage gap and the strength of
  the cited UK operator evidence. It is not a measured ranking; it records the prioritisation
  agreed for this register and awaits confirmation. `[USER-DIRECTION:2026-12-22]`

## Missing types: highest priority

These are the types judged most important to add first. Each is absent from the live tree.

### Boeing 757-200

No live section under `New/air/` defines the Boeing 757. `[CODE New ex-15 @ 96f459812]`
British Airways began using the 757-200 on its London–Belfast shuttle in February 1983, replacing
the Hawker Siddeley Trident, and retired the type in November 2010 after 27 years; Monarch
Airlines began 757 charter services in March 1983.
`[LITERATURE:https://en.wikipedia.org/wiki/Boeing_757]`

### Bombardier Dash 8/Q400 family

No live section defines the Dash 8-100, Dash 8-200, Dash 8-300 or Q400.
`[CODE New ex-15 @ 96f459812]` Flybe, the British regional airline, operated 81 Q400 aircraft
between 2002 and 2020 and became the world's largest Q400 operator in 2014; it also operated
three Dash 8-200 and ten Dash 8-300 aircraft.
`[LITERATURE:https://en.wikipedia.org/wiki/Flybe_(1979%E2%80%932020)]`

### BAe Jetstream 31/41

No live section defines the Jetstream 31, Jetstream 32 or Jetstream 41.
`[CODE New ex-15 @ 96f459812]` Eastern Airways, a British regional airline that ceased
operations in October 2025, operated seven Jetstream 41 aircraft at cessation and had acquired
two Jetstream 32 aircraft in 1999. The Jetstream 41's first delivery was to Manx Airlines on
25 November 1992. `[LITERATURE:https://en.wikipedia.org/wiki/Eastern_Airways]`
`[LITERATURE:https://en.wikipedia.org/wiki/British_Aerospace_Jetstream_41]`

### Hawker Siddeley/Avro/BAe 748

No live section defines the HS 748. `[CODE New ex-15 @ 96f459812]` British Airways is listed as
the type's primary user, Dan-Air and Channel Airways were UK operators, and the Series 2A was the
most-produced variant with 157 aircraft built.
`[LITERATURE:https://en.wikipedia.org/wiki/Hawker_Siddeley_HS_748]`

### Airbus A320neo and A321neo

No live section defines an A320neo-family variant (A319neo, A320neo or A321neo); the live Airbus
single-aisle objects are the A318, A319, A320 and A321.
`[CODE New ex-15 @ 96f459812]` EasyJet's corporate fleet page, as at 30 September 2026, lists 79
A320neo and 33 A321neo aircraft.
`[LITERATURE:https://corporate.easyjet.com/about/easyJet-Airline/default.aspx]`

### Britten-Norman BN-2 Islander

No live section defines the BN-2 Islander. `[CODE New ex-15 @ 96f459812]` Loganair's own fleet
page lists the BN-2 Islander alongside its ATR 42/72, Embraer 145 and Twin Otter aircraft, and
its April 2026 fleet table lists two Islanders operated for Orkney Islands Council. The type
remains in production, with manufacture returning to the United Kingdom in 2023, and Loganair
used Islanders as air ambulances between 1976 and 2006.
`[LITERATURE:https://www.loganair.co.uk/flying-with-us/our-fleet/]`
`[LITERATURE:https://en.wikipedia.org/wiki/Loganair]`
`[LITERATURE:https://en.wikipedia.org/wiki/Britten-Norman_BN-2_Islander]`

## Missing types: next priority

### Handley Page Dart Herald

No live section defines the Herald. `[CODE New ex-15 @ 96f459812]` British European Airways
leased three Heralds for its Scottish Highlands and Islands routes and began Herald operations in
March 1962; UK operators also included Jersey Airlines, British United Airways, British Island
Airways (which operated up to 20 in 1979), Air UK, British Air Ferries, British Midland and
British United Island Airways. The last passenger flight was in 1987.
`[LITERATURE:https://en.wikipedia.org/wiki/Handley_Page_Dart_Herald]`

### Shorts 330/360

No live section defines the Short 330 or Short 360. `[CODE New ex-15 @ 96f459812]` UK operators
of the Short 330 included British Air Ferries, Brymon Airways, Emerald Airways, Gill Airways,
Titan Airways and BAC Express; UK operators of the Short 360 included AirUK, Loganair, Manx
Airlines, Jersey European (later Flybe), Gill Airways and Capital Airlines. Flybe's historical
fleet lists both types.
`[LITERATURE:https://en.wikipedia.org/wiki/Short_330]`
`[LITERATURE:https://en.wikipedia.org/wiki/Short_360]`
`[LITERATURE:https://en.wikipedia.org/wiki/Flybe_(1979%E2%80%932020)]`

### ATR 42-600 and ATR 72-600

No live section defines the ATR 42-600 or ATR 72-600; the live ATR objects are the 42-320,
42-500, 72-200 and 72-500. `[CODE New ex-15 @ 96f459812]` Loganair's April 2026 fleet table lists
two ATR 42-600 and ten ATR 72-600 aircraft, and its fleet page lists ATR 42 and ATR 72 types;
Eastern Airways operated four ATR 72-600 aircraft at cessation in 2025. The ATR 42-600 and
ATR 72-600 are the current production versions of their families.
`[LITERATURE:https://en.wikipedia.org/wiki/Loganair]`
`[LITERATURE:https://www.loganair.co.uk/flying-with-us/our-fleet/]`
`[LITERATURE:https://en.wikipedia.org/wiki/Eastern_Airways]`
`[LITERATURE:https://en.wikipedia.org/wiki/ATR_42]`
`[LITERATURE:https://en.wikipedia.org/wiki/ATR_72]`

### Embraer E170 and E195

No live section defines the E170 or E195; the live Embraer objects are the E175, E190 and
ERJ-145. `[CODE New ex-15 @ 96f459812]` Flybe was the launch customer for the E195 and operated
14 aircraft from 2006 to 2020; Eastern Airways operated one E170 at cessation in 2025.
`[LITERATURE:https://en.wikipedia.org/wiki/Flybe_(1979%E2%80%932020)]`
`[LITERATURE:https://en.wikipedia.org/wiki/Eastern_Airways]`

### Fokker 70 and Fokker 100

No live section defines the Fokker 70 or Fokker 100; the live Fokker objects are the F27 and
F50. `[CODE New ex-15 @ 96f459812]` British Midland Airways operated the Fokker 70; BMI,
AirUK and KLM uk are listed as former Fokker 100 operators.
`[LITERATURE:https://en.wikipedia.org/wiki/Fokker_70]`
`[LITERATURE:https://en.wikipedia.org/wiki/Fokker_100]`

### Saab 340

No live section defines the Saab 340. `[CODE New ex-15 @ 96f459812]` Flybe operated 14 Saab
340B aircraft from 2008 to 2017, and Loganair retired its Saab 340s in January 2024; former UK
operators also include Business Air, Manx Airlines, Birmingham Executive Airways and Aurigny Air
Services. The Saab 2000 is also absent; Eastern Airways and Loganair operated it, and Loganair
returned its last Saab 2000 to the lessor in March 2020.
`[LITERATURE:https://en.wikipedia.org/wiki/Flybe_(1979%E2%80%932020)]`
`[LITERATURE:https://en.wikipedia.org/wiki/Loganair]`
`[LITERATURE:https://en.wikipedia.org/wiki/List_of_Saab_340_operators]`
`[LITERATURE:https://en.wikipedia.org/wiki/Eastern_Airways]`

### de Havilland Dove and Heron

No live section defines the Dove or Heron. `[CODE New ex-15 @ 96f459812]` UK civil operators of
the Dove included British Midland, Dan-Air, Channel Airways, Skyways, Silver City Airways and
Cambrian Airways; UK civil operators of the Heron included British European Airways, British
United Airways, Jersey Airlines, Cambrian Airways, Channel Airways, British Westpoint Airlines
and British Airways.
`[LITERATURE:https://en.wikipedia.org/wiki/De_Havilland_Dove]`
`[LITERATURE:https://en.wikipedia.org/wiki/De_Havilland_Heron]`
`[LITERATURE:https://en.wikipedia.org/wiki/List_of_de_Havilland_Heron_operators]`

## Missing types: lower priority on current UK evidence

### Airbus A220

No live section defines the Airbus A220 (formerly the Bombardier CSeries).
`[CODE New ex-15 @ 96f459812]` The list of current A220 operators as at November 2026 contains no
United Kingdom-based airline.
`[LITERATURE:https://en.wikipedia.org/wiki/List_of_Airbus_A220_operators]`

### Boeing 737 MAX 10

No live section defines the 737 MAX 10; the live 737 MAX objects are the MAX 7, MAX 8 and
MAX 9. `[CODE New ex-15 @ 96f459812]` Ryanair ordered 300 737 MAX 10 aircraft in May 2023 (150
firm orders and 150 options) for delivery between 2027 and 2033.
`[LITERATURE:https://en.wikipedia.org/wiki/Ryanair]`

### Bombardier CRJ family

No live section defines a CRJ family aircraft.
`[CODE New ex-15 @ 96f459812]` The UK operator evidence found is limited to Flybe, which operated
four CRJ-200ER aircraft from 2002 to 2003, two of them on behalf of Air France.
`[LITERATURE:https://en.wikipedia.org/wiki/Flybe_(1979%E2%80%932020)]`

### Douglas DC-9 and McDonnell Douglas MD-80

No live section defines the DC-9 or MD-80.
`[CODE New ex-15 @ 96f459812]` British Midland operated Douglas DC-9 aircraft including the
DC-9-15 and DC-9-32, and the MD-80 page cites Airtours as an example of its 167-seat high-density
layout.
`[LITERATURE:https://en.wikipedia.org/wiki/British_Midland_International]`
`[LITERATURE:https://en.wikipedia.org/wiki/McDonnell_Douglas_MD-80]`

## Build shortlist

The first five types recommended as initial build candidates, in the order of the prioritisation
above, are:

1. Boeing 757-200.
2. Bombardier Dash 8/Q400 family.
3. BAe Jetstream 31/41.
4. Hawker Siddeley/Avro/BAe 748.
5. Airbus A320neo and A321neo.

If island and small-regional coverage is treated as a priority, the Britten-Norman BN-2
Islander is the sixth choice.

## Existing coverage

The live tree already covers the principal families below; the audit counts a family as covered
when any live object section exists. `[CODE New ex-15 @ 96f459812]`

- **Airbus narrowbodies**: A318, A319, A320 and A321, with high-density and A320 cargo variants.
- **Boeing 737**: 737-100, -200, -300, -400, -700, -800, -900ER and the 737 MAX 7, 8 and 9.
- **Regional turboprops and jets**: ATR 42-320/500, ATR 72-200/500, BAe 146-100/300, BAe ATP,
  Fokker F27-100/200/500, Fokker F50, Dornier 228, Beechcraft 1900C/D, de Havilland Canada Twin
  Otter 300, Embraer E175/E190, ERJ-145 and Fairchild Metroliner.
- **Historical British types**: Vickers Viscount 757/802, Vickers Vanguard 952/953, Vickers VC10
  and Super VC10, Hawker Siddeley Trident 1C/2E/3B, de Havilland Comet 1/4/4B/4C, Bristol
  Britannia, Avro Lancastrian, Airspeed Ambassador, Handley Page O/400 and W8b, and de Havilland
  Dragon Rapide.
- **Earlier piston and jet types**: Douglas DC-2, DC-3, DC-3A, DC-4, DC-6/6B, DC-7/7C, the
  Lockheed Constellation series, Boeing 707, 727 and 747 families, and the Vickers VC1B Viking.

Many present families also have high-density, mail or cargo sections; those sections are
variants of the covered type and do not close a gap for a different type.

## Open questions

- **Confirm the priority order.** The ranking is an editorial assessment. Should the five-type
  shortlist be adopted as the build order, and should the BN-2 Islander enter at sixth place?
- **Dash 8/Q400 variant scope.** Should one object cover the family, or should the Dash 8-100,
  -200, -300 and Q400 be separate objects?
- **A320neo family scope.** Should only the A320neo and A321neo be built, or is the A319neo also
  wanted?
- **Saab 340 and Saab 2000.** Should the Saab 2000 be added alongside the Saab 340, or treated
  as a separate later gap?
- **Historical British types.** The Herald, HS 748, Dove and Heron are no longer in UK service.
  Should they be built for historical era coverage ahead of current types?
- **Lower-priority types.** Is the evidence for the A220, 737 MAX 10, CRJ family or DC-9/MD-80
  strong enough to promote any of them?
- **Operator evidence.** Should the encyclopaedia and airline-page citations be replaced with
  primary operator fleet returns, Civil Aviation Authority registers or annual reports before a
  build begins?
