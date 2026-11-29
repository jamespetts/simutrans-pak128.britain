---
status: draft
verified: New ex-15 working tree, 2026-11-29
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

The wage is an hourly cost and a game month is 6.4 hours of game time, so one person covers a
post for the whole month: the month is shorter than a single shift, and there is no rest-day
relief to add. The declared figure is the number of signallers **at the post**, not a weekly
establishment. The derivation is in [time-model](../time-model.md).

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
| 13 | Signalman | small mechanical boxes and one-man cabins |
| 15 | Senior signaller | large mechanical boxes, Westinghouse boxes, power boxes and centres |
| 16 | Signalling supervisor | shift supervisors, relief and leading signalmen, control-room staff |
| 19 | Signalman, higher class | medium mechanical boxes |

The 1897 London, Tilbury & Southend signalmen were paid in four classes: first 23-26s, second
22-25s, third 21-24s and fourth 20-23s a week. As proportions of the first class the midpoints
are 1.000, 0.959, 0.918 and 0.878. Grade 15 holds the measured signalling average and stands for
the first class; grade 13 is 0.878 of it, the fourth class, for a block post; and grade 19 is
0.94, between the third and second class midpoints, for a medium box. The multiple is constant
because the class ladder is a proportion, not an independently measured series.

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

**Every box up to eighty signals carries one signaller on duty.** The measured ratio is roughly
one signaller per fifty to eighty signals: Waterloo's 309-lever frame carried four,
London Bridge's 311 six, and Thirsk's twelve-foot panel replaced a 170-lever frame with one man.
A twenty-lever box is therefore a one-man box, and so is a fifty-six-signal power box.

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

## Concurrency: one signaller per panel or workstation

The declared figure is the number of staff **on duty at one moment**, so the measure is the
number of panels or workstations, not the levers. The measured installations give the ratio
directly:

- Thirsk, 1933: a 12-foot route-relay panel did the work of a 170-lever frame and was "readily
  operated by one signalman". `[LITERATURE]`
- Waterloo, 1962: a 309-lever frame carried "4 signalmen, on early and middle turns, and 3
  signalmen on the late turn". `[LITERATURE]`
- London Bridge, 1928: a 311-lever frame carried six men at the busiest times, "each having his
  own section of the frame". `[LITERATURE]`
- East Midlands Control Centre, 2012: six signallers and one signaller shift manager, one
  workstation each. `[LITERATURE]`
- Thames Valley Signalling Centre, 2011: four signallers and one shift manager over five
  workstations. `[LITERATURE]`
- London Bridge Area Signalling Centre, 2019: "one duty signaller plus one relief on shift",
  15 staff in all. `[LITERATURE]`

So one signaller per panel or workstation, at least one; and one shift manager or leading
signalman where the box had more than a handful of signals, which every measured centre did.
In pakset terms that is one signaller per 80 signals and a supervisor from 40 signals upwards.
The counts are small because concurrency is small: a modern centre of 75 signals has one
signaller and one shift manager on duty, which is what London Bridge's centre reports.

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
