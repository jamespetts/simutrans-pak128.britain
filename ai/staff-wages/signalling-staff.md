---
status: draft
verified: New ex-15 working tree, 2026-12-21 (staff timescale correction)
---
# Signal box and signalling centre staff

**Covers**: the headcount and grade mix on every `type=signalbox` building in `New/`, the
evidence for the establishment of a box, and why the pakset carries three signalling grades
rather than one. Parent: [building staff](building-staff.md). The wage series and its anchors
are in the v5 block of `config/staff.tab`.

## Establishment is set by shift cover

A box had to be manned for as long as it was open, so its establishment follows the shift
roster, not the number of levers. The measured practice:

- Midland Railway boxes were worked round the clock by two men on twelve-hour shifts, and the
  move to ten-hour shifts added a "fifth man" splitting four hours between two boxes.
  https://midlandrailwaysociety.org.uk/an-introduction-to-midland-railway-signalling/
- A Midland/LMS box at Kibworth, and the four Grantham boxes of the 1950s, each had three
  regular signalmen on eight-hour turns, with rest-day relief and general-purpose relief on top.
  https://www.tracksthroughgrantham.uk/railway-life-at-grantham/signal-boxes-and-signalling/signalling-at-grantham-staff-shifts-and-training/
- Dent box had three signalmen; Dent Head, switched out overnight, had two.
  https://www.foscl.org.uk/sites/1/files/drupal/doc/attachments/Dent-in-the-1950s.pdf
- Severn Bridge Junction, a 180-lever frame worked continuously by two men, had seven
  signallers in 2018. https://www.railmagazine.com/news/rail-features/shrewsbury-s-record-breakers

The mechanical boxes were the family with the largest error: the recorded values were one or
two men for every box, which cannot cover a box open round the clock.

## One head per post

A salary is a monthly charge on the capital timescale, paid for the whole game month, so one
person covers a post for the whole month: the 6.4-hour game month is shorter than a single shift,
and there is no rest-day relief to add. The declared figure is the number of signallers **at the
post**, not a weekly establishment. The derivation is in [time-model](../time-model.md).

That means one signalman for every mechanical box worked by a single man, with the leading
signalman added where a large box carried one, and the cleaner retained. The measured 24-hour
rosters - Kibworth's three regular signalmen with rest-day and general-purpose relief on top,
Severn Bridge Junction's seven signallers for six posts - are establishments on the long
timescale and are not the figure to declare here. What they establish is the shape of the duty:
one man per box, two where the frame needed two.

The 1928 record gives the men at the post directly: London Bridge's 311-lever box was worked by
six signalmen and four recording boys at the busiest period, and Severn Bridge Junction's
180-lever frame was continuously double-manned. `[LITERATURE]`

The power boxes and centres still carry their recorded totals, which are establishments. Their
simultaneous staffing has not been established and is the outstanding item in this family.

## The three grades

The rate attached to the **location**, not to the man: a quiet rural box and a main-line power
box were different jobs at different rates, and a large location had supervisors above the
signallers. The engine pays by staff type, so the location premium is expressed as the mix of
grades the building would really have carried.

| Type | Grade | Where it is used |
|---:|---|---|
| 13 | Junior signaller | small mechanical boxes and one-man cabins |
| 19 | Signaller | medium mechanical boxes |
| 15 | Senior signaller | large mechanical boxes, Westinghouse boxes, power boxes and centres |
| 16 | Signalling supervisor | shift supervisors, relief and leading signalmen, control-room staff |

The names run in pay order rather than index order: junior signaller, signaller, senior signaller,
signalling supervisor. The indexes are not consecutive for the first two because the signaller
grades grew out of the mechanical box split - 13 was the single mechanical grade, 15 and 16 were
added for power boxes and supervision, and 19 was added last for the medium box.

The 1897 London, Tilbury & Southend signalmen were paid in four classes: first 23-26s, second
22-25s, third 21-24s and fourth 20-23s a week. As proportions of the first class the midpoints
are 1.000, 0.959, 0.918 and 0.878. Grade 15 holds the measured signalling average and stands for
the first class; grade 13 is 0.878 of it, the fourth class, for a block post; and grade 19 is
the middle band for a medium box, at 0.939 of the senior rate in 1907 falling to 0.865 in 2026.
1907 is the 1897 second and third class midpoints, 23.5s and 22.5s, averaged to 23s against the
first class 24.5s. 2026 is the Network Rail Operations payscale: grades 5-7 averaged to
GBP 50,427.50 against grades 8-9 averaged to GBP 58,268.50. The arithmetic midpoint of grades 13
and 15 happens to be close to both - 0.939 in 1907, where it is exact, and 0.838 in 2026, where
the measured middle band is 3 per cent above it - but the measured band is used, because a
coincidence is not a derivation.

The three are separate because the measured spread is large. The top and bottom class of
signalman were 1.14 apart in 1897, a large junction box paid half as much again as a small box
in 1946, Network Rail's signaller grades run from GBP 36,196 to GBP 59,391 in 2026, and its
control grades stand 11-23 per cent above that. Grade 15 holds the measured signalling
average; grades 13 and 16 are multiples of it, 0.88 falling to 0.67 and 1.05 rising to 1.20,
which puts 2026 at about GBP 39,500, GBP 58,400 and GBP 69,700 against Network Rail's
grade 2-4 range of GBP 36,196-42,598 and its control range of GBP 66,113-72,837.
`[LITERATURE]`

## The per-building values

| Building | Levers / signals | 13 | 19 | 15 | 16 |
|---|---:|---:|---:|---:|---:|
| `policeman's-cottage` (three variants, 1830-1889) | 4-6 | 1 | - | - | - |
| `underground-signal-cabin-ab`, `-tcb` | 10, 25 | 1 | - | - | - |
| `mechanical-signalbox-small` | 6 | 1 | - | - | - |
| `mechanical-signalbox-intermediate` | 12 | - | 1 | - | - |
| `mechanical-signalbox-large` | 20 | - | - | 1 | - |
| `westinghouse-early-signalbox-small` | 20 | - | - | 1 | - |
| `westinghouse-early-signalbox-large`, `westinghouse-lms-box` | 28 | - | - | 1 | - |
| `power-signalbox-deco` | 36 | - | - | 1 | - |
| `power-signalgox-small` | 42 | - | - | 1 | - |
| `power-signalbox-large` | 56 | - | - | 1 | - |
| `tvm-signalling-tower` | 65 | - | - | 2 | - |
| `signalling-centre` | 75 | - | - | 2 | - |
| `seltrac-control-centre` | 80 | - | - | 2 | - |
| `mini-signalling-centre` | 40 | - | - | 2 | - |
| `retb-cabin` | 45 | - | - | 2 | - |
| `etrms-centre-small` | 25 | - | - | 2 | - |
| `etrms-centre-large` | 175 | - | - | 3 | 1 |

**Every box up to fifty-six signals carries one signaller on duty.** The measured ratio is
roughly one signaller per fifty to eighty signals: Waterloo's 309-lever frame carried four,
London Bridge's 311 six, and Thirsk's twelve-foot panel replaced a 170-lever frame with one man.
A twenty-lever box is therefore a one-man box, and so is a fifty-six-signal power box. The
modern centres carry two, which is the duty signaller and the relief rostered beside him.

Supervision follows the signallers, not the signal count. A one-man box has no separate
supervisor and no cleaner, because it cleaned itself; a supervisor appears only where two or more
signallers are on duty. Only the 175-signal ERTMS centre reaches that point.

**A relief rostered alongside the duty signaller is concurrent.** The London Bridge area
signalling centre reports "one duty signaller plus one relief on shift", and that is two people
at work at the same time: the relief is being paid to be there, ready to take the desk for
breaks, absence or a busy period. What is *not* concurrent is the rest of the roster - the other
shifts, and the men who cover rest days and holidays when this shift is not on at all. The
distinction is between a second man standing beside the first and a second man who works a
different turn.

Where a box is larger than its neighbour but still one-man, the difference is carried by the
**grade** - mechanical boxes are type 13 and power boxes type 15, a premium of about half - and
by the building's own price and maintenance, not by an extra head. `[UNVERIFIED]`

## The measured record

Concurrency means the staff physically at work at one moment. Where a source gives only the
weekly establishment, the concurrency column says so.

| Year | Installation | On duty at once | Establishment | Size | Source |
|---:|---|---|---|---|---|
| 1928 | London Bridge power box, Southern Railway | 6 men at the frame and 4 boys recording | 16 men and 8 boys over three shifts; the four boxes it replaced needed 50 men and 12 boys | 311 levers | https://railwaywondersoftheworld.com/m/electric-power-grand-scale.html |
| 1933 | Thirsk relay interlocking, LNER | 1 signalman | - | a 12-ft panel doing the work of a 170-lever frame | Nock, IRSE Proceedings 1956, https://www.jonroma.net/media/signaling/articles/irse/Power%20Interlockings-%20Past%20History%20and%20Future%20Prospects.%20Nock%2C%20O.%20S.%20IRSE%20Proceedings.%201956.pdf |
| 1962 | Waterloo, Southern Region | 4 on early and middle turns, 3 on late | - | 309 levers | Tyler, IRSE Proceedings 1962, https://www.jonroma.net/media/signaling/articles/irse/Signalling%20Developments%20on%20the%20Southern%20Region.%20Tyler%2C%20J.%20F.%20H.%20IRSE%20Proceedings.%201962.pdf |
| 1972-73 | Preston power box | not stated | 194 posts saved on the West Coast main line, 147 more in the East Lancashire phase; a forecast, not a measured headcount | 466 signals, 87 manual boxes abolished, 114 route miles controlled | http://prestonstation.org.uk/Remodelling_1970s_Signalling.html |
| 1975 | London Bridge Area Signalling Centre | not stated | not stated | 2 control desks, 547 signals, 47.3 route miles | https://railengineer.co.uk/fond-farewell-to-a-favourite-power-box |
| 2008 | East Midlands Control Centre, Derby | not stated | 240 staff of all grades, including East Midlands Trains controllers | over 350 route miles | https://www.networkrailmediacentre.co.uk/news/secretary-of-state-opens-network-rail-control-centre |
| 2011 | Thames Valley Signalling Centre, Didcot | 4 signallers and 1 signaller shift manager | not stated | 5 IECC workstations | RAIB R28/2012, https://assets.publishing.service.gov.uk/media/5a8162dce5274a2e87dbd59b/121220_R282012_Ufton.pdf |
| 2012 | East Midlands Control Centre, Derby | 6 signallers and 1 signaller shift manager | not stated | 6 signaller workstations and 1 supervisor's | RAIB R11/2013, https://assets.publishing.service.gov.uk/media/5a74c51a40f0b61df47785ad/130729_R112013_Lindridge_Farm.pdf |
| 2014 | Manchester Rail Operating Centre | 7 signallers on the opening day, one workstation open | up to 400 staff of all grades when complete | - | https://www.railtechnologymagazine.com/Rail-Industry-Focus-/taking-control-grand-opening-of-manchester-roc |
| 2016 | Wales Rail Operating Centre, Cardiff | 2 signallers and a shift signalling manager identified | not stated | at least 2 workstations | RAIB R15/2017, https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/665893/R152017_171030_Cardiff_East_Junction.pdf |
| 2018 | Severn Bridge Junction, Shrewsbury | 2, continuously double-manned | 7 signallers | 180 levers, 92 in use | https://www.railmagazine.com/news/rail-features/shrewsbury-s-record-breakers |
| 2019-20 | London Bridge Area Signalling Centre | 1 duty signaller plus 1 relief | 15 staff | - | https://www.modernrailways.com/article/bell-tolls-london-bridge-asc |
| 2020 | All Network Rail signalling locations | not stated | about 5,200 signalling staff | average about 5 workstations per centre, up to 15 | RAIB R03/2020, https://assets.publishing.service.gov.uk/media/5eb935c6e90e07083b7d75fe/R032020_200512_HPSO.pdf |
| 2021-22 | Network-wide | not stated | more than 4,800 FTE signallers and 475 FTE control staff | - | ORR PR23 benchmarking, https://www.orr.gov.uk/sites/default/files/2023-10/30-pr23-final-determination-benchmarking-report-operations-and-costs.pdf |

`[LITERATURE]`

## The rule from that record

The measure is the number of **panels or workstations**, not the number of levers. Thirsk's one
man worked a panel that did the work of a 170-lever frame; Waterloo's 309 levers took four;
London Bridge's 311 took six. That is roughly one signaller per fifty to eighty signals.

- **One signaller per panel or workstation**, at least one. Every pakset box up to fifty-six
  signals is therefore a one-man box; the modern centres carry the duty signaller and his relief,
  two, because both are at work at the same time.
- **One supervisor only where two or more signallers are on duty.** A one-man box has none; only
  the 175-signal ERTMS centre reaches that point.
- **A relief rostered alongside the duty signaller is concurrent**, because both are at work.
  The other turns, and the men covering rest days and holidays, are not: they are the
  establishment, and they are what the concurrency convention excludes.
- **A cleaner only where three or more are on duty**; a one- or two-man box cleaned itself.

Three corrections this pass made to the earlier text: London Bridge's box is 311 levers, not 203,
with four recording boys rather than one lad; Preston's 194 saved posts belong to the West Coast
main line with 147 more in the East Lancashire phase, and the 114 route miles is the area the new
box controlled, not the area over which the posts were saved; and the East Midlands' 240 is
everyone in the building, including train controllers, not a signaller count.

## Power boxes and centres

The mechanical box and the signalling centre are not the same job at the same pay, and the
measured saving from centralisation is what makes a centre worth building:

- London Bridge's 1928 power box replaced four cabins worked by "fifty men and twelve boys"
  with sixteen men and eight boys.
  https://railwaywondersoftheworld.com/m/electric-power-grand-scale.html
- Waterloo's 309-lever frame was worked by four signalmen on the early and middle turns and
  three on the late. https://www.jonroma.net/media/signaling/articles/irse/Signalling%20Developments%20on%20the%20Southern%20Region.%20Tyler%2C%20J.%20F.%20H.%20IRSE%20Proceedings.%201962.pdf
- The Preston scheme of 1972 abolished 87 manual boxes for an expected saving of 194
  signalmen's posts over 114 route miles.
  http://prestonstation.org.uk/Remodelling_1970s_Signalling.html
- Network Rail's 2011 plan expected 800 locations and about 6,000 signallers to become 14
  centres and 2,000 signallers.
  http://www.railnews.co.uk/news/general/2011/07/21-4000-jobs-to-go-in.html

## Open questions

- Should a Rail Operating Centre carry a fourth grade above the supervisor, as Network Rail's
  Control 1-4 spine implies? No pakset object is large enough to need one.
- The 1907 Board of Trade signalman figure is an average over all boxes, so the split before
  1946 rests on the 1897 class ladder and on assumption.
