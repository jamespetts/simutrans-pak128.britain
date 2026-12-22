---
status: draft
verified: New ex-15 working tree, 2026-12-22
---
# Staff work hours and the hourly pay basis

**Covers**: the hourly-rate basis for every grade in `New/config/staff.tab`, the era and grade
working-time evidence, and the conversion from annual pay to the engine's stored monthly
Simucents. Read before setting or critically checking any `staff[N]` value, any vehicle crew
complement or any building staff declaration.

Parent: [staff-wages](../staff-wages.md). Engine charging paths:
[time-model](../time-model.md), [conversion-chains](../conversion-chains.md). Building and
vehicle declarations: [building-staff](building-staff.md),
[crew-complements](crew-complements.md).

## The rule

**For every grade, `staff.tab` stores a monthly charge built from an hourly wage multiplied by the
6.4 game hours of one game month, converted on the revenue timescale. It is never the employee's
monthly salary.** There is one conceptual model for every grade; the grade's era working pattern
enters through its actual annual hours (A).

The engine charges `staff.tab` per game month. A game month is 6.4 game hours on the short
timescale; one game hour represents 76.0917 active hours of the simulated world, and the active
day is 16 hours (no night is modelled). The full month therefore represents
\(16 \times 365.24 / 12 = 487.0\) active hours of a post that is manned through the active day.
The hourly wage is the annual nominal pay divided by the hours one employee actually works in a
year under the working pattern of the grade and era; it is not the annual pay divided by the
5,843.84 active hours of the year.

The reason is shift cover. A station, signal box, depot, harbour or vehicle crew is manned for
longer than one person's working week. The declared `staff[N]` and `crew` figures count the
people at work at one moment (the post), not every employee who covers the post over a week.
Charging one employee's monthly salary per post pays for one shift only. The hourly wage
multiplied by the full game-month hours pays for every shift needed to cover that post across
the modelled active day.

## Terms and units

- **Active Day**: the 16 economic hours of a day after the unmodelled 8 hours of night. The
  active year is \(16 \times 365.24 = 5,843.84\) hours; the game year is 76.8 game hours; the
  time compression is \(5,843.84 / 76.8 = 76.0917\). See [time-model](../time-model.md).
- **Game Month**: 6.4 game hours (6:24). It represents a calendar month, 487.0 active hours,
  compressed by 76.0917.
- **Annual Pay (\(W\))**: the nominal annual gross pay in pounds from the measured wage series in
  `New/config/staff.tab`, held in [staff-wages](../staff-wages.md) and its children.
- **Actual Annual Hours (\(A\))**: the hours one employee is actually at work in a year under
  the grade's and era's working pattern: hours per day × days per week × worked weeks per year,
  after the treatment of paid holidays and rest days recorded in
  [the research section](#research-and-applied-working-hours).
- **Hourly Wage (\(H\))**: \(H = W / A\), in nominal pounds per actual working hour.
- **Coverage Factor (\(N\))**: the number of employees needed to keep one post manned for the
  whole active year: \(N = 5,843.84 / A\). For the Victorian pattern of 12 hours a day, 6 days
  a week (\(72 \text{ h/week} \times 52 = 3,744\) h/year) \(N \approx 1.56\). For the modern
  pattern of 8 hours a day, 5 days a week (\(40 \text{ h/week} \times 52 = 2,080\) h/year)
  \(N \approx 2.81\).
- **Grade working hour pattern**: the hours per day, days per week and weeks per year actually
  worked by an employee of that grade and era. Operational shift grades use the shift patterns
  researched in [work-hours-research](work-hours-research.md). Headquarters grades 14 (station
  and office staff), 17 (foreman and supervisor), 18 (operational manager) and 21 (senior manager
  and company officer) use business-hours-only patterns. No new staff grades are introduced.

## The conversion

The engine stores half the monthly salary in Simucents and applies
`calc_adjusted_monthly_figure` (×2 at `bits_per_month = 22` and `meters_per_tile = 125`):

- `karte_t::get_staff_salary` returns the stored integer;
- the building path `finance_t::get_staff_costs_with_bits` and the vehicle path
  `convoi_t::get_salaries_for_ticks` both multiply it by the monthly factor.

For every grade the monthly charge in nominal pounds is \(H \times 6.4\), the hourly wage times
the game month's 6.4 game hours, converted on the **revenue** timescale (1 Simucredit = £0.005208,
so £1 = 19,200 Simucents). The stored value is half the monthly charge:

\[
\text{stored Simucents} = \frac{H \times 6.4 \times 19{,}200}{2}
= H \times 61{,}440.
\]

With \(H = W / A = (\text{annual old pence} / 240) / A\), where A is the grade's actual annual
working hours, this is:

\[
\text{stored Simucents} = \text{annual old pence} \times \frac{256}{A}.
\]

For headquarters grades whose monthly salary in the revenue scale is \(W / 12\), this is
equivalently \((W / 12) / (A / 12) \times 6.4\): divide the revenue-scale monthly salary by
hours per month to obtain the hourly wage, then multiply by the 6.4 game hours of a month. The
full-month charge received by the engine equals \(H \times 487.0\) nominal pounds in
capital-scale terms, which is \(N \times W / 12\), the wages of every employee needed to cover
the post. A monthly salary \(W / 12\) paid per post would instead fund only one employee's
shift-year, \(1/N\) of the cover.

## Research and applied working hours

The working-time research and the applied hours per grade and era are recorded in
[work-hours-research](work-hours-research.md).

## Grade and building treatment

The grade list is fixed; no new staff grades are added. Every existing grade uses the hourly
game-month charge. The grade's working-hour pattern distinguishes headquarters business-hours
grades (14, 17, 18 and 21) from the operational shift grades (0–13, 15, 16, 19 and 20); the
difference is the A in annual old pence × 256/A, not a separate conversion model.

Headquarters buildings declare grade 4 support labourers as well as grades 14, 17, 18 and 21.
The grades keep their own working-hour patterns wherever they are declared: grade 4 uses its
operational pattern and the headquarters/administrative grades use their business-hours pattern.

## Open questions

- The exact weeks worked per year and paid-holiday treatment for each era are recorded from the
  research; where evidence is fragmentary the applied value is marked ESTIMATE.
- The present vehicle `convoi_t::book_salaries` prorates a declared crew by the fraction of the
  month in active service. With the hourly-derived operational rate this charges the crew's
  share of the active-month post; relief crews beyond the declared crew are represented by the
  hourly conversion, not by extra declared heads.
