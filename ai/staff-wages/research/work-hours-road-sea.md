# Working hours for British road transport and merchant navy staff, 1750-2026

**Scope**: Actual hours at work for the staff grades used by the Pak128.Britain-Ex
staff-wage model: tram and bus drivers (grade 5), tram and bus conductors (grade 6),
van and light goods drivers (grade 20), general road labour (grade 4 comparator),
horse-transport workers, ship's officers (grade 7), ship's ratings (grade 8) and
ship's catering staff (grade 9). The maritime scope is the British merchant marine
(the Merchant Navy); Royal Navy watchkeeping is mentioned only as background. Read
with [staff-wages/work-hours](../work-hours.md), which defines
the Active Day, the Game Month and the conversion from annual pay to the stored
monthly charge.

**Purpose**: Supply the Actual Annual Hours (A) for each grade and era so that an
annual gross pay figure (W) can be converted to an hourly wage (H = W / A) without
assuming a modern 40-hour week. All values are nominal calendar-year hours actually
worked by one full-time employee, not hours paid for and not a 16-hour Active Day
percentage.

## Terms and method

- **Actual annual hours (A)**: hours one full-time employee is actually at work in
  a calendar year: hours per day x days per week x weeks worked per year. Paid annual
  leave, public holidays and rest days are excluded from "weeks worked"; paid holiday
  pay is part of annual gross pay and therefore raises the hourly rate of actual work.
- **Paid hours**: hours for which the employer pays the worker, including basic time
  and overtime but excluding holiday pay; the Annual Survey of Hours and Earnings
  (ASHE) publishes "paid hours worked - basic", "- overtime" and "- total".
- **Gross pay (W)**: earnings before tax and National Insurance, including overtime,
  shift pay and bonuses, excluding employer on-costs. Weekly pay converted to annual
  pay at x52 includes pay for paid holidays and is consistent with dividing by actual
  hours at work.
- **Band**: the lowest to highest values supported by the evidence; the central value
  is the mid-point used where the wage model needs one number.
- **Confidence**:
  - **High**: a primary or official source states the hours for the exact occupation
    and period, or two independent sources agree.
  - **Medium**: an authoritative secondary source, or one primary source for a closely
    related occupation or adjacent period.
  - **Low**: one weak or indirect source.
  - **ESTIMATE**: a value computed by the author for the exact group and period from
    related evidence, with the basis stated.
- **Abbreviations**: **NES** is the New Earnings Survey (to 1996); **ASHE** is its
  successor, the Annual Survey of Hours and Earnings; **ONS** is the Office for
  National Statistics; **DfT** is the Department for Transport; **APS** is the ONS
  Annual Population Survey; **SOC** is the Standard Occupational Classification;
  **NJIC** is a National Joint Industrial Council; **TGWU** is the Transport and
  General Workers Union; **NMB** is the National Maritime Board; **STCW** is the
  International Convention on Standards of Training, Certification and Watchkeeping;
  **MLC** is the Maritime Labour Convention 2006.
- **Hours basis for road workers**: historical weekly rates usually paid for a
  "full ordinary week"; overtime was paid in addition. "Hours of duty" for tram,
  omnibus and bus crews include intervals between journeys and meal breaks spent on
  duty (a "spreadover"), because the weekly guarantee covered that spread. Modern
  ASHE paid hours exclude unpaid breaks and unpaid waiting between jobs, so modern
  paid hours understate the time a worker is away from home on duty.
- **Hours basis for seafarers**: at sea a ship is manned continuously; watchkeeping
  hours count as ordinary working time up to the contract standard, and hours above
  the standard are overtime. "Weeks on board" below means weeks under Articles
  (the seafarer's contract) or under a modern rotational contract, not calendar weeks.
  A "rating" is a non-officer deck or engine crew member (able seaman, ordinary
  seaman, fireman, trimmer, greaser, bosun, etc.). "Catering staff" means cooks,
  stewards, waiters, galley and hotel crew. "Watch-and-watch" means two watches of
  four hours on and four hours off with two two-hour dog watches, producing
  12 hours of watch duty in every 24 hours. A "roster" is a repeating cycle of weeks
  on board and weeks ashore (for example 4 weeks on, 4 weeks off).

## Summary of the recommended values

Two tables give the recommended inputs; the evidence for each row follows in later
sections. Rows are deliberately broad where evidence is thin. Where a single value is
needed, use the **central A** column, which is the mid-point of the supported range
unless a measured value is stated.

### Road transport

| Era | Group (grade) | Hours/day | Days/week | Weeks worked/yr | Weekly hours | Actual annual hours (A) | Confidence and key source |
|---|---|---|---|---|---|---|---|
| 1860-1894 | Tram/bus crew (5, 6), horse and early electric | 12-16 | 6-7 | 52 | 84-105 | 4,370-5,460 (central 4,850) | Medium: Imperial Tramways 1889, London omnibus 1853, Greenwood 1880s [S1-S3] |
| 1895-1914 | Tram/bus crew (5, 6) | 10-11 | 6 | 52 | 54-64 (mean 59 in 1914) | 2,810-3,330 (central 3,070) | High for 1914 mean 59 h/week [S7]; Medium for 1890s [S5] |
| 1919-1934 | Tram/bus crew (5, 6) | 8 | 6 | 52 | 48 (range 46-53 from 1935) | 2,500 | High: 48 h/week standard in 1928 [S7] |
| 1935-1946 | Tram/bus crew (5, 6) | 8 | 6 | 50.7 | 48 | 2,430 (band 2,330-2,550) | High: 1935 NJIC agreement, 8 days paid holiday [S8] |
| 1947-1964 | Tram/bus crew (5, 6) | 7.3 | 6 | 49 | 42-48 (44 guaranteed 1947; 42 from 1964) | 2,060-2,350 (central 2,160 at 44 h) | High: 1947 NJIC 44 h six days [S9]; 1964 42 h [S13] |
| 1965-1980 | Bus crew (5, 6) | 8 | 5 | 49 | 44-49 (measured 48.8 in 1970) | 2,160-2,400 (central 2,390) | Medium: 40 h basic from 1965-67 [S14-S16]; 1970 NES actual 48.8 h [S17] |
| 1981-1996 | Bus crew (5, 6) | 8-9 | 5 | 48 | 45-51 (measured 51.3 in 1980) | 2,160-2,450 (central 2,260) | Medium: 1980 NES 51.3 h total [S18]; 1997 DfT median 45.9 h [S19] |
| 1997-2026 | Bus crew (5, 6) | 8-9 | 5 | 46.4 | 41.5-44.0 full-time (median 40.0 all employees) | 1,930-2,040 (central 1,980) | High: DfT BUS07e 1997-2026 [S19]; ASHE 2026 [S20] |
| 1900-1914 | Van/light goods driver (20), horse van or motor van | 10-12 | 6 | 52 | 60-72 | 3,120-3,740 (central 3,430) | Medium: Board of Trade 1894, Booth 1903, 1914 one-horse drivers [S5, S36, S7] |
| 1919-1946 | Van/light goods driver (20) | 8 | 6 | 52 (50.7 after 1935) | 48 | 2,430-2,500 | High: 1928 48 h [S7]; 1935 holiday [S8] |
| 1947-1979 | Van/light goods driver (20) | 8-9 | 5-6 | 49 | 52-53 (1955 52; 1970 road haulage 53.2) | 2,550-2,610 | Medium: 1947 44 h guarantee; 1955 52 h; 1970 NES 53.2 h [S11, S12, S17] |
| 1980-1996 | Van/light goods driver (20) | 8-9 | 5 | 48 | 44-47 (measured 46.9 in 1980) | 2,110-2,260 (central 2,160) | Medium: 1980 NES other goods drivers 46.9 h [S18]; ESTIMATE for 1981-96 |
| 1997-2026 | Van/light goods driver (20) | 8-9 | 5 | 46.4 | 42-45 full-time (2019 mean 44.5; 2026 mean 42.7) | 1,950-2,090 (central 2,020) | High: ASHE 2019, 2026 [S20, S21]; RHA 2025 45 h [S27] |
| 1900-1914 | General road labour (4) | 8-9 | 6 | 52 | 50-54 | 2,600-2,810 | Medium: skilled/unskilled full ordinary week about 49.5 h in 1914 [S7] |
| 1919-1946 | General road labour (4) | 8 | 6 | 52 | 44.5-48 | 2,310-2,500 | High/Medium: 1928 44.5-48 h; 1935 holiday [S7, S8] |
| 1947-1979 | General road labour (4) | 8 | 5-6 | 49 | 44-48 | 2,160-2,350 | Medium: 1947 44 h; 1980 NES labourers 44.9 h [S9, S18] |
| 1980-2026 | General road labour (4) | 8 | 5 | 47-48 | 41.3-44.9 | 1,920-2,180 (central 2,020) | High for 1980 44.9 h [S18] and 2026 41.3 h [S20]; ESTIMATE between |
| 1750-1850 | Urban horse transport/stable worker | 12-15 (mean 14) | 6-7 | 52 | 84-105 | 4,370-5,460 (central 4,730) | Medium: 13 Old Bailey stablemen 1750-1810, mean 14 h/day [S33] |
| 1850-1900 | Urban horse transport (omnibus, tram, cab, carman) | 12-16 | 6-7 | 52 | 84-110 | 4,370-5,720 (central 4,990) | High/Medium: 1853, 1879, 1880s, 1889, 1894, 1903 sources [S1-S5, S36] |
| 1750-1900 | Rural carter, ploughman and horsekeeper | 10-13 | 6 | 52 | 60-78 | 3,120-4,060 (central 3,740) | Medium: 1892 Woburn and 1893-94 Ayrshire evidence [S31, S32] |
| 1750-1900 | Drover (cattle and sheep, on foot) | 10-12 on drove days | seasonal | 100-200 days/yr | 60-72 on drove days | 1,200-2,000 (ESTIMATE) | Low/ESTIMATE: 12-15 miles/day, 28-day drove; paid 3-4 s/day early 19th c [S34, S35] |

Notes to the road table:

1. For tram and bus **conductors** (grade 6), use the same hours as the driver of the
   same era: platform crews worked the same duty schedules and the 1906, 1914, 1928
   and 1980 sources give near-identical or identical weekly hours. The 1980 NES gives
   bus conductors 48.9 h/week total (40.9 basic plus 8.0 overtime) against bus and
   coach drivers 51.3 h/week total (40.9 basic plus 10.3 overtime) [S18]. From the
   1970s the conductor grade declines and the surviving duty is the driver's.
2. For the 1947-1964 road passenger rows the 1947 national agreement was **44 hours
   in six days**, not a five-day week. The 40-hour week came to municipal bus crews
   at the end of 1965, to company bus crews in April 1966 and to London Transport
   platform staff as a **five-day 40-hour week in January 1967** [S14-S16]. A 1967
   TGWU "Busman's Charter" still demanded a 40-hour five-day week, a daily ceiling of
   eight hours and spreadovers limited to 12 hours [S16 note].
3. The 1970 New Earnings Survey gives a normal basic week of 40 hours in road
   passenger transport and road haulage, but average weekly hours of 48.8 for road
   passenger transport manual men and 53.2 for road haulage manual men [S17]. The
   1970 figures include overtime and are the correct hours basis for the 1970 gross
   weekly pay series.
4. The 1980 New Earnings Survey (full-time men aged 21 and over, April 1980) gives:
   bus and coach drivers 51.3 h total (40.9 basic, 10.3 overtime); bus conductors
   48.9 h total (40.9 basic, 8.0 overtime); heavy goods drivers 51.2 h total;
   other goods drivers 46.9 h total (40.2 basic, 6.7 overtime); general labourers
   44.9 h total (39.8 basic, 5.0 overtime) [S18]. The 1980 values are about 9-11
   hours above the basic week and must not be replaced by the basic 40 hours.
5. From 1997 DfT BUS07e gives median total paid hours for bus and coach drivers
   each year (including overtime): 45.9 in 1997, 45.5 in 2000, 43.6 in 2005, 42.7 in
   2010, 43.1 in 2015, 40.4 in 2018-2019, 39.0 in 2020, 40.0 in 2021-2023, 40.5 in
   2024 and 40.0 in 2025-2026; the mean was 48.4 in 1997 and 39.0 in 2026 [S19].
   The ASHE 2026 full-time bus and coach driver row gives basic median 39.0 h, mean
   40.2 h and total paid hours median 41.5 h, mean 44.0 h; all employees including
   part-time give median 40.0 h and mean 39.0 h [S20]. Use the full-time row for a
   full-time wage series and note that part-time work lowers the all-employee mean.
6. For van and light goods drivers the 2019 ASHE row (SOC 8212 "Van drivers")
   gives full-time basic median 40.0 h, mean 41.9 h, overtime mean 2.7 h, total
   median 43.5 h and mean 44.5 h; all employees give total mean 38.3 h [S21]. The
   2026 ASHE successor row (SOC 8214 "Delivery drivers and couriers") gives full-time
   basic median 40.0 h, mean 41.0 h, overtime mean 1.8 h, total median 41.8 h and
   mean 42.7 h; all employees give total mean 33.5 h [S20]. The Road Haulage
   Association's 2026 pay survey reports an average gross weekly figure at 45 hours
   for a Class B van (up to 3.5 tonnes) driver and 48-55 hours for heavier rigid and
   articulated lorries [S27].
7. Self-employment caveat for van and delivery drivers: ASHE covers employee jobs
   only and excludes the self-employed [S29]. The ONS Annual Population Survey for
   2023 estimates 194,636 employees and 70,296 self-employed people in "delivery
   drivers and couriers" in the United Kingdom, so 26.5 per cent of that occupation
   is outside the ASHE hours and pay data [S28]. Platform gig work also has unpaid
   time between jobs and income that is not captured by paid-hours statistics
   [S30]. A game wage based on ASHE is therefore an employee-rate wage; it excludes
   self-employed couriers whose gross receipts cover vehicle and waiting costs.
8. For 1750-1850 the Old Bailey evidence is a sample of 13 stable workers who gave
   start and finish times: modal start 6:30 am, modal end 8:30 pm, 14-hour day,
   two hours longer than the average metropolitan worker, with a quarter at work on
   Sundays [S33]. This is evidence of stable staff/coachmen, not of all carters.
   For 1850-1900 the London omnibus and tram evidence (105 h/week in 1853,
   104-110 h/week in the 1880s, about 92-93 h/week in the 1889 Imperial Tramways
   ledger) is higher than the 1894 Board of Trade carters' ordinary week of 60-70
   hours, because the London passenger trade worked seven days and very long days.
   Rural carters and horsekeepers worked about 10-12 hours plus stable chores, closer
   to 60-72 hours per week [S31, S32]. The combined horse row in the table is a band,
   not a single uniform pattern.
9. Drovers were not wage employees working a fixed week. They contracted to drive
   cattle, paid their own lodging and expenses, and were on the road for weeks at a
   time (12-15 miles a day, 28 days for 340 miles from Dumfriesshire to Norfolk;
   paid 3-4 shillings a day in the early 19th century, about twice a farm labourer's
   daily wage) [S34, S35]. The annual-hours value is an ESTIMATE for a seasonal
   drove season of 100-200 days, not a measured wage-hours record.

### Merchant navy

| Era | Group (grade) | Hours/day on board | Days/week on board | Weeks on board/yr | Weekly hours on board | Actual annual hours (A) | Confidence and key source |
|---|---|---|---|---|---|---|---|
| 1750-1912 | Ship's officer (7) | 12 at sea; 15 in port/two-watch | 7 | 44-48 | 84-105 | 3,700-5,000 (central 4,030 at 84 h) | Medium: watch-and-watch 84 h/week; 1912-14 two-watch officers 15 h/day, about 100 h/week [S37, S41-S43] |
| 1750-1912 | Ship's ratings (8) | 12 (firemen in some liners 8) | 7 | 44-48 | 56-84 (deck 84) | 3,700-4,030 (central 4,030) | High/Medium: 84 h/week commonplace, no overtime unless specially agreed [S37, S38, S40] |
| 1750-1912 | Ship's catering staff (9) | 12-14 | 7 | 44-48 | 84-98 | 3,700-4,700 (central 4,200) | Medium: catering day 12-16 h in 1920-21, longer than deck/engine; 19th c evidence indirect [S45] |
| 1912-1939 | Ship's officer (7) | 12-15 | 7 | 48 | 84-105 (two-watch about 100) | 4,030-5,000 (central 4,500) | Medium/High: Hansard 1912 and 1914 [S41, S42]; three-watch ships about 8 h watch [S37] |
| 1912-1939 | Ship's ratings (8) | 12 deck; 8 engine in large liners | 7 | 48 | 56-84 (deck 84) | 2,690-4,030 (central 4,030 deck) | High: 84 h/week still reported in 1930s [S37]; Hansard 1908 [S40] |
| 1912-1939 | Ship's catering staff (9) | 12-14 (some grades 15-16) | 7 | 48 | 84-98 | 4,030-4,700 (central 4,300) | High: NMB 1919 port 47 h/week; 1921 8 h within 16 h spread; 1936 overtime after 12 h [S45] |
| 1940-1964 | Ship's officer (7) | 8-10 nominal; 60-70 actual | 7 | 44.4 | 60-70 | 2,660-3,110 (central 2,900) | Medium/ESTIMATE: 56 h basic week for ratings to early 1960s; leave about 53 days incl Sundays by 1965 [S47, S51] |
| 1940-1964 | Ship's ratings (8) | 8 nominal; 60-70 actual | 7 | 44.4 | 60-70 | 2,660-3,110 (central 3,000) | Medium: basic 56 h/week until early 1960s; 1965 census averages 66 foreign-going, 73.6 home trade [S47] |
| 1940-1964 | Ship's catering staff (9) | 10 (1943 agreement) | 7 | 44.4 | 60-70 | 2,660-3,110 (central 2,900) | Medium: 1943 10 h/day with 8 h consecutive rest [S45]; ESTIMATE for annual spread |
| 1965-1990 | Ship's officer (7) | 9-10 nominal; 60-66 actual | 7 | 44 | 60-66 | 2,640-2,900 (central 2,800) | Medium/ESTIMATE: based on all-seafarer 1965 census; officers not separately measured [S47] |
| 1965-1990 | Ship's ratings (8) | 9-10 nominal; 66-74 actual | 7 | 44 | 66-73.6 (1978: 40 basic + 32 overtime) | 2,900-3,240 (central 3,100) | High: 1965 census 66 h foreign-going, 73.6 h home trade; 1978 NMB survey 32.02 h overtime/week [S47] |
| 1965-1990 | Ship's catering staff (9) | 12 | 7 | 44 | 66-84 | 2,900-3,700 (central 3,200) | Medium: included in all-ratings overtime survey; catering had longest days historically [S45, S47] |
| 1991-2026 | Ship's officer (7) | 12 | 7 | 26 (4 weeks on/4 off) | 84 | 2,184 (band 2,000-2,900 for 24-34.7 weeks) | Medium: DfT 2023 most work 12 h/day; SIRC senior Western officers 3-4 month contracts and 4:4 rotation [S54, S55] |
| 1991-2026 | Ship's ratings (8) | 12 | 7 | 26-34.7 (1:1 to 2:1) | 84 | 2,184-2,915 (central 2,550) | Medium/ESTIMATE: DfT 2023 12 h/day; 1:1, 2:2 and 1:1 month rosters common; 9-month international contracts reach 3,360-3,640 h [S54, S55] |
| 1991-2026 | Ship's catering staff (9) | 12 | 7 | 41.6-43.3 (4:1 to 5:1) | 84 | 3,300-3,640 (central 3,500) | Medium: DfT 2023 kitchen staff longer rosters up to 5 months; 12 h/day typical [S54] |

Notes to the merchant navy table:

1. **Pay coverage, 1750-1912**: a merchant seaman's monthly wage was paid for the
   whole time under Articles, covering watchkeeping, day work, port work, Sundays
   and time in foreign ports. There was normally no overtime payment unless the
   engagement form specially provided for it (the case of Harrison v. Dodd (1914)
   confirmed that overtime was not payable without a special arrangement). Food was
   included; wages were low cash pay. There was no paid annual leave; seamen were
   employed voyage by voyage and had unpaid gaps between voyages. The monthly wage
   is therefore pay for all hours on board while the voyage lasted; the annual hours
   depend on how many weeks of the year the seaman was actually under Articles.
   The 1912 rates in the staff-wage evidence (for example an able seaman's monthly
   rate) are monthly wages of this kind, not hourly rates for a 40-hour week
   [S37, S38, S39, S46].
2. **Pay coverage, 1912-1964**: the National Maritime Board (NMB), formed in 1917
   and made permanent in 1919, set national basic rates and standard hours. Before
   the early 1960s the ratings' basic week was 56 hours; the 1961-65 changes reduced
   the standard to 44 hours in 1964 and 42 hours on 1 April 1965, with a 40-hour
   week in port from 1965; a 40-hour week at sea was not achieved until 1967
   [S46, S47]. Basic pay covered the standard week; overtime was paid at NMB hourly
   rates for hours above the standard, with extra leave for Sundays at sea from 1947
   (half a day per Sunday, raised to one day per Sunday from 1 March 1951, and for
   catering six half-days per five Sundays in 1947-51). From June 1961 overtime rates
   applied to all work after noon on Saturday and all day Sunday [S50]. Leave was
   paid at the rate received on Articles plus a food allowance; it was accrued from
   time on Articles and Sundays at sea, not as a fixed modern holiday entitlement.
   In 1965 leave and overtime together made up 21.9 per cent of average earnings;
   by 1980 they were 51.8 per cent, which shows that basic pay alone was not the
   full annual wage [S47].
3. **The 1966 strike settlement**: on 1 July 1966 the National Union of Seamen
   accepted the shipowners' improved offer of a 48-hour week immediately, 40 hours
   a year later, and 48 days' leave (a loss of up to 16 days in the tanker trade
   against the previous average of 53 days including Sundays at sea). The Court of
   Inquiry under Lord Pearson had proposed 48 hours now, 40 hours in a year, and
   39 days' leave, from a pre-strike average of 37 days paid annual leave plus 16
   Sundays at sea. The strike began on 16 May 1966 and ended on 1 July 1966
   [S47, S48, S49, S51]. The "40-hour week" was a basic standard week; actual hours
   remained far higher because of overtime: the 1965 census measured 66 hours a
   week for foreign-going seamen and 73.6 hours for home trade; the NMB 1978 survey
   found all ratings averaged 32.02 hours of overtime a week, 61 per cent at least
   30 hours, and foreign-going able seamen 24.9 hours of overtime a week [S47].
   The annual A should therefore use the actual 66-74 hours a week, not 40.
4. **Pay coverage, 1965-1990**: ratings' gross earnings reported by the NMB and
   McConville include basic pay, overtime and leave pay, paid partly as a lump sum
   at the end of Articles; net/gross figures are not comparable to a shore weekly
   wage. For officers, NMB rates were minimum rates and company starting rates were
   generally above them; officers' pay often consolidated weekend and watch duty and
   officers did not receive the ratings' overtime in the same way. The officer rows
   are therefore marked ESTIMATE where actual hours are inferred from the all-rating
   census. Leave for ratings was around 7-8 weeks a year by 1965-66, hence about
   44 weeks on board; the table uses 44 weeks.
5. **Modern statutory limits, 1991-2026**: the Maritime Labour Convention 2006
   (MLC) and the International Convention on Standards of Training, Certification
   and Watchkeeping (STCW, 2010 Manila amendments) allow either a maximum of 14
   hours of work in any 24 hours and 72 hours in any 7 days, or a minimum of 10
   hours of rest in any 24 hours and 77 hours of rest in any 7 days [S52]. The
   United Kingdom applies the rest standard through the Merchant Shipping (Maritime
   Labour Convention) (Hours of Work) Regulations 2018: at least 77 hours of rest
   in any 7 days and 10 hours of rest in any 24 hours, which permits up to 91 hours
   of work in a 7-day period on the rest-based calculation, and requires 2.5 days
   of paid annual leave per month of employment (30 days a year) plus 8 days of
   paid public holiday leave [S53]. The legal limit is therefore not the normal
   pattern: the Department for Transport's 2023 qualitative study of Ro-Ro and
   Ro-Pax ferries found most seafarers work up to 12 hours a day (a trade union
   representative estimated 80-85 per cent do a 12-hour day), in shifts of 12 hours
   on/12 off, 6 on/6 off or 4 on/8 off, with rosters of 1 week on/1 week off,
   2 weeks/2 weeks, 1 month/1 month, 16 weeks/4 weeks and 5 months/1 month.
   Kitchen staff had the longest rosters, up to 5 months; senior staff sometimes
   worked overtime beyond their shift [S54].
6. **Modern contracts and leave**: the Seafarers International Research Centre
   reported in 2003 that senior Western officers (including British officers)
   typically worked contracts of 3-4 months and might work "back to back" four
   months on and four months off; junior officers had work-to-leave ratios of about
   4:3; ratings from the Philippines typically contracted for 9 months; coastal
   seafarers might work two weeks on and two weeks off [S55]. A rotational contract
   may pay only for time on board plus accrued statutory leave, with no income during
   the rest of the roster period; another employer may pay a consolidated annual
   salary. This matters for converting an annual pay figure: if the pay figure is
   for an employee who works 4 months on/4 months off, the annual pay covers about
   26 weeks of work; dividing that pay by 52 weeks of assumed hours would halve the
   true hourly rate.
7. **Modern compliance caveat**: 36 per cent of respondents to the Nautilus
   International 2022 social conditions survey said they had felt pressure to alter
   or adjust hours-of-work and rest records, and only 33 per cent were confident the
   records were always accurate [S56]. Recorded rest hours may therefore understate
   actual work. The 2025 post-implementation review of the UK Hours of Work
   Regulations also notes that incomplete records make actual compliance unclear
   [S57]. The modern A values are based on the 12-hour day and roster evidence,
   not on assumed full compliance with the 77-hour rest minimum.

## Road transport evidence by group

### Tram and bus drivers and conductors, 1860-1914

The earliest tram and omnibus evidence is consistent: long days, usually seven days
a week, with meal intervals inside the duty spread.

- **1889, Imperial Tramways Company (Middlesbrough, Stockton, Gloucester, Reading,
  Dublin)**: the directors recorded that the men "worked an average 15 hours on
  weekdays & 10 hours on Sundays. They were allowed 40 min for dinner & a day off
  every fortnight" [S1]. Six 15-hour weekdays plus a 10-hour Sunday, less a day off
  every fortnight, is about 92-93 hours a week.
- **1853, London omnibus servants**: Garwood's *The Million-Peopled City* quotes
  evidence that "numbers work on an average rather more than sixteen hours a-day",
  some 14, 16, and "some nearly 20 hours"; railway omnibus men worked "twenty hours
  each third day, and fourteen on alternate ones"; the average was about 15 hours,
  with only minutes for meals, and horse-keepers worked from 6 am to after midnight,
  15-16 hours, every day [S2]. The same book's clerical evidence gives a driver
  starting at 10 am and finishing at 12 midnight and a horse-keeper working
  15-16 hours with no day off [S2].
- **1879, London cabs**: Edmund Yates describes cabs out for a stretch of fifteen
  hours in the season, from 9-10 am to midnight or 1 am [S4].
- **1880s, London omnibus men**: James Greenwood's *Low-Life Deeps* reports men
  working "from a hundred and four to a hundred and ten hours a week - that's
  fourteen to fifteen hours a day", with one driver and one conductor per bus
  from 8 am to midnight [S3].
- **1893-1898, Board of Trade returns**: the 1894 report records tramway reductions
  of 8.5 hours a week (81 to 72.5) and 6 hours a week (78 to 72); for carters and
  lurrymen, "60 hours to be reckoned a full week's work, beyond that overtime to be
  paid", with ordinary hours formerly ranging from 60 to 70, and one change reducing
  84 to 78 hours a week for a six-day week [S5]. The pakset's already-cited 64-hour
  week for a late-1890s tram driver sits within this range, and its note that hours
  were up to 91 before 1894 is consistent with the 1880s-1890s evidence above.
- **1906-1914**: the Board of Trade 1906 tramway return (recorded in
  [staff-wages/evidence-1700-1913](../evidence-1700-1913.md),
  section 5) reports average net earnings for a full-time week of 31s 7d for a tram
  car driver and 29s 0d for a conductor, but does not state the hours in that table.
  The Ministry of Labour Gazette for October 1928 states that tramway weekly hours
  were reduced "from an average of about 59 in 1914 to 48 in 1928" [S7]. The 1928
  article also states one-horse drivers' weekly hours were 48 in 1928 compared with
  "55 1/2 and upwards, usually, in 1914" [S7].
- **1911, London omnibus conductors**: the Home Secretary told the Commons that some
  horsed omnibus conductors had a 15 1/2-hour day, including "liberal intervals
  for meals and resting between journeys", and the longest motor omnibus conductor
  day was 14 hours, also with intervals [S6]. This confirms that the duty spread
  included unpaid or partly paid waiting; the full spread was the working day.

### 1919-1964: 48 hours to 44 hours, and the 40-hour week

- **1919-1928**: the Ministry of Labour Gazette records the 1919 reduction of
  weekly hours to 48 in railways and other industries without reduction in weekly
  rates, and gives 48 hours as the 1928 tramway and one-horse driver week [S7].
  In 1927 the Minister of Labour said there were no statutory regulations for
  omnibus crews and hours were governed by collective agreement; in 1928 the
  normal hours of "the great majority of omnibus drivers" were 48 a week, with
  longer hours in some cases [S59].
- **1935 national municipal bus agreement**: the Municipal Tramways and Transport
  Association and the Transport and General Workers Union agreed that not less than
  90 per cent of the staff should have a guaranteed 48-hour week of six days, with
  variation between a minimum of 46 and a maximum of 53 hours, no daily duty under
  seven hours, and at least eight days' paid annual holiday after 12 months'
  continuous service, excluding rest days. Garage day staff had 47-48 hours and
  night staff 48 hours. Spreadover duties were left to local negotiation [S8].
- **1947 national agreement**: the National Joint Industrial Council for the Road
  Passenger Transport Industry agreed "that the guaranteed week should be 44 hours
  in six days each week, without reduction in the weekly rates of pay"; schedule
  averaging was discontinued and overtime up to the existing 48-hour week was
  obligatory until labour improved. Six holidays with pay were added to the
  existing 12-day annual holiday and Sunday work became time-and-a-half [S9, S10].
  London Transport agreed a reduction of its standard week from 47 or 48 hours to
  44 hours in July 1947 [S10]. The 1947 reform was therefore a 44-hour six-day
  week; it was not a five-day week.
- **1964-1967**: in July 1964 the provincial busmen's standard week was 42 hours
  and the unions claimed 40 hours [S13]. The National Joint Industrial Council
  agreed a 40-hour week for 72,000 municipal busmen from the end of 1965
  [S14, S15], and the National Council for the Omnibus Industry agreed a 40-hour
  week for more than 100,000 company busmen from April 1966 [S15]. London
  Transport's drivers and conductors moved to a five-day 40-hour week in January
  1967 (recorded in an Industrial Court report of 1968) [S16]. A 1967 TGWU
  "Busman's Charter" still demanded a 40-hour five-day week, an eight-hour daily
  ceiling and a 12-hour maximum spreadover, which shows that the 40-hour week and
  the five-day week did not arrive simultaneously in every undertaking [S16].
- **1970 measured hours**: the New Earnings Survey for April 1970, answered in
  Hansard, gives a normal basic week of 40 hours in road passenger transport and
  road haulage, average weekly hours of 48.8 for full-time manual men in road
  passenger transport and 53.2 in road haulage, with average gross weekly earnings
  of GBP 26 8s and GBP 28 8s respectively [S17]. The 48.8 hours include overtime
  and are the actual hours at work figure to use with the 1970 gross weekly
  earnings.

### 1980-2026: measured weekly hours

- **1980 New Earnings Survey (Table 86, full-time men aged 21 and over, April
  1980)**: the scanned NES table gives average weekly hours as total, normal basic
  and overtime:
  - bus and coach drivers: 51.3 total, 40.9 basic, 10.3 overtime;
  - bus conductors: 48.9 total, 40.9 basic, 8.0 overtime;
  - heavy goods drivers (over 3 tons): 51.2 total, 40.6 basic, 10.6 overtime;
  - other goods drivers: 46.9 total, 40.2 basic, 6.7 overtime;
  - other motor drivers: 47.0 total, 39.5 basic, 7.6 overtime;
  - general labourers (including engineering and shipbuilding): 44.9 total,
    39.8 basic, 5.0 overtime [S18].
  The contrast between the 40-hour basic week and the 46-51 hour actual week is the
  main reason not to use the basic week when converting gross pay to an hourly rate.
- **1980 general manual comparator**: all full-time manual men in all industries
  averaged 45.4 hours a week in 1980 and 44.2 in 1981 (NES, Hansard 1982) [S18b].
- **1997-2026 bus and coach drivers**: DfT BUS07e uses ASHE to publish median and
  mean total hours worked including overtime for all bus and coach drivers. The
  median falls from 45.9 hours in the year ending March 1997 to 40.0 hours in 2026;
  the mean falls from 48.4 to 39.0 hours. The 2026 ASHE full-time row gives a basic
  median of 39.0 hours, mean 40.2 hours, and total paid hours median 41.5, mean
  44.0 [S19, S20]. Part-time work is significant in the occupation: the all-employee
  total mean in 2026 is 39.0 hours, while the full-time mean is 44.0 hours. For a
  full-time annual pay series use 41.5-44.0 hours; for a headcount average including
  part-timers use 39-40 hours.
- **2019 and 2026 ASHE van and delivery drivers**: in 2019 the SOC2010 van driver
  occupation (code 8212) had full-time basic median 40.0 hours, mean 41.9 hours,
  mean overtime 2.7 hours, total median 43.5 hours and mean 44.5 hours; all
  employees had total mean 38.3 hours [S21]. In 2026 the SOC2020 successor
  "delivery drivers and couriers" (code 8214) had full-time basic median 40.0 hours,
  mean 41.0 hours, mean overtime 1.8 hours, total median 41.8 hours and mean
  42.7 hours; all employees had total mean 33.5 hours [S20]. Large goods vehicle
  drivers worked much longer: full-time total median 47.8 hours and mean 49.0 hours
  in 2026; bus and coach drivers 41.5/44.0; road transport drivers n.e.c. 41.2/43.0
  [S20]. The RHA 2026 survey's own members report average gross weekly hours of 45
  for a Class B van, 48 for Class C1, 49 for Class C rigid and 55 for Class C+E
  articulated [S27].
- **Self-employment**: ASHE and NES are surveys of employee jobs based on the
  HMRC PAYE register; they exclude the self-employed [S29]. The ONS Annual
  Population Survey for January-December 2023 estimates 194,636 employees and
  70,296 self-employed people in "delivery drivers and couriers" in the United
  Kingdom (264,932 in total), so 26.5 per cent are self-employed and outside ASHE
  [S28]. In platform delivery work, time between jobs is generally unpaid, and
  gross receipts must cover vehicle and other costs, so neither the pay nor the
  paid-hours series represents the self-employed courier [S30]. The van driver
  grade's annual pay series should therefore be read as an employee wage, and its
  hourly rate should use the employee-paid-hours range 42-45 hours, not the
  lower all-employee mean (which includes part-timers).
- **Drivers' hours law and normal hours**: for local bus services in Great Britain
  with a route not exceeding 50 km, the GB domestic rules normally apply rather
  than the assimilated EU rules: maximum 10 hours driving in a working day,
  maximum 16-hour spreadover from start to finish, a 10-hour rest between working
  days reducible to 8.5 hours up to three times a week, and at least 24 hours off
  in every two weeks [S22, S23, S25]. For coaches and longer-distance passenger
  work the assimilated Regulation (EC) 561/2006 rules apply: 9 hours daily driving
  extendable to 10 hours twice a week, 56 hours weekly driving and 90 hours
  fortnightly driving, a 45-minute break after 4.5 hours driving, 11 hours daily
  rest reducible to 9 hours up to three times between weekly rests, and a regular
  weekly rest of 45 hours (reduced to 24 hours with compensation) [S22]. The Road
  Transport (Working Time) Regulations 2005 cap mobile workers' average working
  time at 48 hours a week over 17-26 weeks with a maximum 60 hours in any week,
  limit night work to 10 hours in 24 unless a workforce agreement permits more,
  and provide 5.6 weeks' paid annual leave [S22, S24, S26]. The 48-hour average is
  an upper limit, not the typical measured week: bus and coach drivers averaged
  41.5-44.0 paid hours for full-time jobs in 2026 [S20].

## Horse transport and stable work, 1750-1920

The horse-transport group covers several very different occupations. It is not one
grade in the pakset, and the evidence ranges from about 60 to 110 hours a week.

- **1750-1810 London stablemen and coachmen**: Almeroth-Williams's study of horses
  in Hanoverian London uses 13 Old Bailey witnesses who stated start and finish
  times: modal start 6:30 am, modal end 8:30 pm, a 14-hour working day, two hours
  longer than the average metropolitan worker; a quarter were at work on Sundays.
  Coachmen and grooms often slept above the stables and were on call at night; a
  1782 coachman started at 6:30 am and finished at 8:30 pm; a coachman in 1818
  returned from a club at 2 am and resumed duties less than four hours later
  [S33]. The live-in nature of the service means the documented 14 hours understate
  the on-call span.
- **1850-1900 urban horse transport**: the omnibus, tram and cab evidence quoted
  above (15-hour days in 1853 and 1879; 104-110 hours a week in the 1880s; 15 hours
  on weekdays and 10 on Sundays in 1889) is the high end. The 1894 Board of Trade
  report gives carters and lurrymen ordinary hours of 60-70 a week, reduced to 60
  with overtime beyond, and one firm reducing 84 to 78 hours a week for a six-day
  week [S5]. Charles Booth's 1903 survey of London carmen (quoted in a secondary
  transcription) found a week's work "inclusive of time occupied in the stable"
  averaging 96 to 100 hours, no systematic overtime, and about three hours a day
  standing or waiting including meal times [S36]. The difference between the
  London carman's 96-100 hours and the Board of Trade's 60-70 hours reflects the
  seven-day London trade and the inclusion of stable time and standing in Booth's
  figure.
- **Rural carters and horsekeepers, 1892-1894**: the Royal Commission on Labour's
  Woburn report records ordinary labourers working 6 am to 6 pm in summer with
  1.5 hours off for meals (about 10 hours of actual work), and about 8-8.5 hours
  in winter; horsekeepers and stockmen were expected at the animals by 5-5:30 am
  and left at 6 pm; a milk-cart driver left at 4:45 am and returned at 7:45 pm.
  Ploughmen and carters made the same hours as ordinary labourers except that they
  attended the stable before breakfast and after work [S31]. Ayrshire evidence
  from the same commission describes ploughmen starting in the stable at 5-5:30 am,
  working in the fields from 7 am to 6 pm, doing 30-45 minutes of stable work after
  6 pm and taking turns to check horses at 8 pm; cattlemen worked 5 am to 6 pm or
  later [S32]. These rural patterns are 10-13 hours a day, six days a week, with
  Sunday stable duty shared.
- **Drovers**: drovers moved cattle and sheep on foot for weeks, typically 12-15
  miles a day. A 1790s drove from Dumfriesshire to Norfolk took 28 days for 340
  miles; drovers received 3-4 shillings a day in the early 19th century, about twice
  a farm labourer's day wage, and paid their own lodging (9d a night in winter, 5d
  in summer) [S34]. Scottish drovers set off about 8 am, stopped for dinner at
  midday and continued in the afternoon, and herds were attended by 4-8 drovers
  and dogs at a pace of about 2 miles an hour [S35]. A drover was a contractor or
  dealer's agent, not an employee working a fixed weekly wage; hours on the road
  were dawn-to-dusk for the duration of the drove and the work was seasonal.
  The annual hours in the summary table are an ESTIMATE for 100-200 drove days.

## Merchant navy evidence by era

### 1750-1912: monthly wage for all work on board

- **Watch system and hours**: at sea the crew kept watch-and-watch: four hours on,
  four hours off, with two two-hour dog watches, giving 12 hours of watch duty in
  every 24 hours and 84 hours a week. Dixon's study of merchant seamen quotes a
  seaman's recollection that "four-hours-on-and-four-hours-off ... made up the
  rhythm of our days and nights" and that a seaman could never sleep more than
  about three and three-quarter hours at a stretch; many masters also called hands
  out of their afternoon watch below to clear holds, and chief engineers held
  "field days" that ignored watches [S37]. The 84-hour week was "a commonplace" in
  the mid-1880s and was still reported in the 1930s [S37].
- **Officers**: in ships carrying only two watchkeeping officers besides the master,
  the two-watch system gave the officers about 12 hours of bridge duty in every
  24, and much more in port: loading and unloading was supervised day and night.
  In 1912 the Commons was told that the two-watch system entailed daily duty of at
  least fifteen hours "on each and every day of the week", with no more than three
  consecutive hours of sleep [S41]. A 1912 Lords debate said seamen and firemen
  must work 12 hours a day at sea, Saturdays and Sundays included, and merchant
  officers roughly 15 hours a day [S40]. The 1914 Commons debate on the Board of
  Trade vote said the two-watch system brought officers' hours to about fifteen a
  day, "in all about 100 hours a week" [S42]. A 1912 Lords speech on mercantile
  marine grievances described a 12-hour day for seamen and officers on two-watch
  ships, with sleep in snatches of three and a half hours [S43]. In ships with
  three watches, watchkeepers had about eight hours of watch in 24.
- **Ratings**: deck ratings and firemen on article worked what the ship required.
  In the late 19th century the large liners' firemen and trimmers had won an
  eight-hour day in some ships because of the heat and physical labour, but deck
  crews remained on watch-and-watch and daymen worked at whatever hours the master
  set: a cabin boy in 1899 worked from 5 am to 10 pm; an under-steward in 1897 rose
  at 5 am, worked until after lunch, took a brief rest and worked again until 9 pm
  [S37]. The 1908 Lords debate stated that "under ordinary conditions when at sea
  our seamen and firemen must work twelve hours per day, Saturdays and Sundays
  included" [S40].
- **Catering**: stewards, cooks, waiters and galley staff worked at least as long
  as deck crews and often longer, because passenger demands set their day. In
  1920-21, on Cunard's North Atlantic ships, saloon waiters worked 12 hours a day,
  bedroom stewards 13.5 hours and galley crews 13.5 hours; on other trades waiters
  and bedroom stewards worked 14 hours. A 1921 Cunard catering department table
  ranges from 7.5 hours for night watchmen to 15-16 hours for barkeepers, deck
  stewards and lounge stewards, with an average of 12-14 hours a day [S45]. The
  1919 NMB agreement for catering in port set Monday-Friday 7 am to 5 pm with one
  hour for breakfast and one hour for dinner (eight hours' work) and Saturday
  6 am to 1 pm (seven hours), with overtime paid by rank; the 1921 agreement
  changed this to "8 hours within 16 hours" (an eight-hour day spread over a
  16-hour period), which in practice removed port overtime for many messroom and
  kitchen staff [S45].
- **Pay coverage**: the monthly wage (for example 25-30 shillings a month for an
  able seaman in the 18th century, 5-10 pounds a month in wartime, and about 5
  pounds 10 shillings to 6 pounds for a fireman in 1914 according to the Ministry
  of Labour Gazette) was paid for the voyage under Articles and covered all watch
  and day work, Sundays, port work and time in foreign ports. There was no
  overtime unless specially agreed, no paid annual leave, and seamen were paid
  off at the end of the voyage and might wait weeks or months for another ship
  [S37, S38, S39, S46]. Blakemore notes that searmen worked continuous shifts at
  sea and were usually paid for time the ship spent in foreign ports, but probably
  spent time unemployed between voyages [S38]. The annual hours therefore depend
  on weeks under Articles per year; 44-48 weeks is a reasonable full-time band for
  a seaman in regular employ, with a lower actual figure for casual deep-sea
  employment.

### 1912-1939: NMB standards and continued 84-hour weeks

- **National Maritime Board**: formed in November 1917 to settle wages and avoid
  unrest, with national pay scales; the permanent NMB was constituted at the end of
  1919 with panels for masters, navigating officers, engineer officers, sailors
  and firemen, and catering [S46]. NMB 1919 standard rates set out rates of pay,
  hours of labour and overtime determinations for all these departments [S44].
  The Sailors' and Firemen's Panel ruled in 1919 that
  ash dumping should be done in the watch if possible, otherwise paid overtime at
  1s 6d an hour (2s on Sundays); in 1920 it ruled that standing by while fires
  were cleaned counted as overtime [S46]. The Board also set a maximum working
  day, one day's rest in seven at sea, and annual leave of one day per month served
  [S46].
- **Hours at sea**: despite the NMB, officers and ratings continued to work a
  12-hour day and in the tramping trades officers worked below in the holds with
  the crew; overtime was not paid in many tramp companies, and Dixon states
  seafarers were still working an 84-hour week in the 1930s [S37]. The 1920 fleet
  table in the Mäenpää thesis shows, for a North Atlantic liner, able seamen 12
  hours, carpenters 8, quartermasters 12; firemen, trimmers and greasers 8;
  catering saloon waiters 12, bedroom stewards 13.5 and galley crew 13.5; on
  other trades waiters 14, bedroom stewards 14 and galley crew 10-14 [S45].
- **Catering improvements**: the NMB Catering Department Panel agreed on 16
  September 1936 that catering staff on British passenger liners should be paid
  overtime after 12 hours of work, with overtime payable if off-duty time was less
  than seven consecutive hours or less than 12 hours in 24. At the same time
  deck ratings were guaranteed an eight-hour day and overtime, and catering staff
  on cargo liners a ten-hour day and overtime. Hours on departure and arrival days
  remained unrestricted until 1943, when a new agreement set hours in port and at
  sea at 10 hours a day with 8 hours consecutive rest instead of 12 hours with
  7 hours consecutive rest, and regulated arrival and sailing days [S45].
- **Pay coverage**: NMB basic monthly rates covered the standard week/hours;
  overtime above the NMB standard was paid at the NMB hourly rate where the
  agreement applied, and leave accrued under NMB rules. In the tramp trade,
  overtime was often unpaid and the basic wage covered the long day [S37]. The
  annual hours in the table (48 weeks) assume one day per month leave plus the
  Sundays-at-sea leave accruing from the late 1930s; a rating with no leave and 52
  weeks would be at the top of the band (84 hours x 52 = 4,368).

### 1940-1964: 56-hour basic week

- **Basic week**: McConville states that the ratings worked a basic week of 56
  hours until the early 1960s and did not achieve a 40-hour week until 1967
  [S47]. The standard was reduced to 44 hours in 1964 and to 42 hours on 1 April
  1965; the 1965 agreement limited hours in port to 40 (the five-day week
  principle) but at sea the standard remained 56 hours, which the union said was
  widely ignored [S47].
- **Catering**: the 1943 agreement's 10-hour day with 8 hours consecutive rest
  applied to catering on foreign-going passenger vessels [S45]. The 1950s NMB
  panel still dealt with individual overtime disputes (for example a trimmer's
  claim for 30 hours overtime over three weekends in 1950) [S46].
- **Leave**: before 1966 the leave system combined a small annual allowance with
  days off for Sundays spent at sea; from 1947 to 1951 a half-day per Sunday
  (catering six half-days per five Sundays), from 1 March 1951 one day per Sunday,
  and from 1960 to 1961 a half-day for every Saturday afternoon at sea. Leave was
  paid at the rate received on Articles plus a food allowance [S47, S50].
  By 1966 the average was 37 days of paid annual leave plus 16 Sundays at sea,
  a total of 53 days, or about 7.5 weeks, leaving about 44.5 weeks on board [S47].
- **Actual hours**: the 1965 census found seamen on foreign-going ships averaged 66
  hours of work a week and those on home trade 73.6 hours, equivalent to 15.5 and
  26 hours of overtime above a 56-hour week [S47]. The pre-1965 period is less well
  measured, but the 56-hour basic week plus overtime implies a 60-70 hour actual
  week; the table uses that band with the 44.4-week year.

### 1965-1990: 40-hour standard and heavy overtime

- **The 1966 dispute**: the National Union of Seamen claimed a 40-hour week at
  sea with overtime above 40 and a 12s 6d monthly increase for an able seaman;
  the Shipping Federation offered a three-stage reduction to 40 hours with revised
  leave; the union rejected it and struck from 16 May 1966 [S48]. The Court of
  Inquiry under Lord Pearson proposed on 8 June 1966 a 48-hour week now and a
  40-hour week in a year, annual leave of 39 days, and a cut of two hours overtime
  over the next year; the union rejected the report at first, and the strike
  continued until 1 July 1966, when the Executive Council accepted the shipowners'
  improved offer of a 48-hour week immediately, 40 hours a year later, and 48
  days' leave [S49, S51, S47].
- **Actual hours after the strike**: the 40-hour week was a standard, not the actual
  week. In 1965 the census average was 66 hours foreign-going and 73.6 home trade;
  in 1978 the NMB survey of all ratings found an average of 32.02 hours of overtime
  a week, with 61 per cent working at least 30 hours; foreign-going able seamen
  averaged 24.9 hours of overtime a week (about 65 hours total on a 40-hour basic
  week) [S47]. The annual hours table uses 66-73.6 hours a week and 44 weeks on
  board (about 8 weeks leave), giving 2,900-3,240 hours a year. The 1965 and 1980
  earnings figures in the staff-wage evidence include overtime and leave pay in
  much larger proportions than earlier basic rates: leave and overtime were 21.9
  per cent of average earnings in 1965 and 51.8 per cent in 1980 [S47].
- **Officers and catering**: officers were not included in the ratings' overtime
  survey. NMB officer rates were minimum rates, often exceeded by company rates;
  officers' pay frequently consolidated watchkeeping, weekend duty and leave, and
  senior officers received compensatory leave or overtime by agreement [S47].
  The officer annual hours are therefore an ESTIMATE from the all-seafarer 66-hour
  average and a 44-week year. Catering staff were included in the all-ratings
  survey and had the longest traditional days, so their band runs from the 66-hour
  average to an 84-hour 12-hour day.

### 1991-2026: modern STCW/MLC limits, 12-hour days and rotational contracts

- **Statutory limits**: MLC 2006 Standard A2.3 sets a normal working standard of
  eight hours a day with one day of rest per week and public holidays, but permits
  either maximum work of 14 hours in any 24 and 72 hours in any 7 days, or minimum
  rest of 10 hours in any 24 and 77 hours in any 7 days. Rest may be divided into
  at most two periods, one at least six hours long, with no more than 14 hours
  between rest periods [S52]. The UK Merchant Shipping Notice MSN 1877
  (Amendment 2) implements the rest standard: at least 10 hours' rest in any
  24 hours and 77 hours' rest in any 7 days, with exceptions allowing up to three
  rest periods and at least 70 hours' rest in a 7-day period for up to two 24-hour
  periods a week under an agreement. It also provides 2.5 days' paid annual leave
  per month (30 days a year) plus 8 days' paid public holiday leave for employed
  seafarers, and covers contractors engaged under a contract for services [S53].
  On the rest standard, 77 hours' rest in 168 hours permits 91 hours of work a
  week; the 10-hour daily rest permits 14 hours of work in 24. These are legal
  maxima, not typical hours.
- **Actual modern hours**: the DfT's 2023 study of Ro-Ro and Ro-Pax vessels found
  that most seafarers work up to 12 hours a day, commonly as 12 hours on/12 off,
  6 on/6 off or 4 on/8 off; a trade union representative estimated 80-85 per cent
  do a 12-hour day. Rosters varied from one week on/one week off and two weeks/
  two weeks on short intensive routes to one month on/one month off, 16 weeks on/
  4 weeks off and 5 months on/1 month off on longer routes; internationally
  recruited crew tended to longer rosters; kitchen staff worked rosters of up to
  five months and senior staff sometimes worked overtime beyond their shift [S54].
  Twelve hours a day for seven days is 84 hours a week.
- **Contracts and leave**: the SIRC study of UK seafaring families reports that
  senior Western officers (including British officers) typically worked contracts
  of 3-4 months and could work back-to-back four months on and four months off;
  junior officers reported work-to-leave ratios of about 4:3; ratings from the
  Philippines typically contracted for 9 months and took up to 2 months' leave;
  coastal seafarers might work two weeks on/two weeks off. Some contracts were
  permanent with paid leave; others were single contracts with no income during
  leave and no assurance of re-employment [S55]. The table therefore gives annual
  hours by roster: a 1:1 roster (1 week/1 week, 2 weeks/2 weeks or 4 months/4
  months) gives 26 weeks on board and 26 x 84 = 2,184 hours; a 2:1 roster gives
  34.7 weeks and 2,915 hours; a 4:1 roster gives 41.6 weeks and 3,494 hours; a 5:1
  roster gives 43.3 weeks and 3,640 hours. A 9-month-on/3-month-off international
  rating contract is about 39 weeks on board and 3,276 hours.
- **Pay coverage**: modern pay practice is not uniform. A seafarer on a 4-week-on/
  4-week-off contract may be paid a day rate only for the weeks on board plus
  accrued statutory leave, or may receive a consolidated annual salary covering the
  roster; overtime may be consolidated in the salary or paid separately; the
  statutory 30 days + 8 public holidays is a minimum for employed seafarers, and
  contractors may receive pay in lieu only on termination under the regulations
  [S53, S55]. ASHE's annual gross pay for "ship and hovercraft officers" is
  employee pay for the tax year and excludes self-employed contractors; ASHE's
  weekly paid hours for ship officers (full-time total median 38.9 hours and mean
  41.2 hours in 2019) reflect employee-reported paid hours in the survey week and
  do not capture the 12-hour day x rotational roster pattern of deep-sea or ferry
  officers on a 12-hour shift [S21]. Divide annual pay by actual annual hours at
  work for the roster, not by a 52-week 40-hour year.
- **Compliance caveat**: Nautilus International's 2022 survey found that 36 per
  cent of respondents had felt pressure to alter or adjust hours-of-work and rest
  records, and only 33 per cent were always confident in the accuracy of those
  records [S56]; the UK Government's 2025 post-implementation review of the Hours
  of Work Regulations notes that incomplete records make actual compliance unclear
  [S57]. The 12-hour-day figure is therefore the best practical estimate of actual
  modern hours, not the 77-hour rest minimum.

## Source register

- **S1**. National Tramway Museum, "Imperial Tramways Company Ledger" (2016),
  https://tramway.co.uk/curators-choice/imperial-tramways-company-ledger/ .
  Quoted 1889 record of 15-hour weekdays, 10-hour Sundays, 40-minute dinner and
  a day off every fortnight.
- **S2**. John Garwood, *The Million-Peopled City* (1853), Tufts Digital Library,
  chapters 18 and 19: https://dl.tufts.edu/teiviewer/parent/ks65hp537/chapter/c4s18
  and https://dl.tufts.edu/teiviewer/parent/ks65hp537/chapter/c4s19 . Evidence on
  London omnibus drivers, conductors and horse-keepers.
- **S3**. James Greenwood, *Low-Life Deeps* (1880s), chapter 14, Wikisource:
  https://en.wikisource.org/wiki/Low-Life_Deeps/Chapter_14 . Omnibus men working
  104-110 hours a week.
- **S4**. Edmund Yates, *The Business of Pleasure* (1879), chapter 5, Victorian
  London: https://www.victorianlondon.org/publications5/business-05.htm . London
  cabs out for 15 hours a day.
- **S5**. Board of Trade, *Report on Changes in Rates of Wages and Hours of Labour
  in the United Kingdom in 1894* (with preliminary figures for 1895), archive.org:
  https://archive.org/stream/wagesandhoursla00tradgoog/wagesandhoursla00tradgoog_djvu.txt .
  Tramway reductions of 78 to 72 and 81 to 72.5 hours; carters and lurrymen ordinary
  60-70 hours, 60 hours full week with overtime beyond, 84 to 78 hours for six days.
- **S6**. Hansard, HC Deb 6 December 1911, vol. 32, cc. 1401-2, "London Omnibus
  Conductors":
  https://api.parliament.uk/historic-hansard/commons/1911/dec/06/london-omnibus-conductors .
  15.5-hour day for horsed omnibus conductors and 14 hours for motor omnibus
  conductors, including meal and rest intervals.
- **S7**. Ministry of Labour, *The Ministry of Labour Gazette*, vol. XXXVI, no. 10,
  October 1928, "Relative Levels of Rates of Wages at August, 1914, and September,
  1928", pp. 352-354:
  https://escoe-website.s3.amazonaws.com/wp-content/uploads/2019/11/29190813/The-Ministry-of-Labour-Gazette-Oct-1928.pdf .
  1914 tramway hours about 59 a week, 1928 48; one-horse drivers 55.5 and upwards
  in 1914, 48 in 1928; railway hours reduced to 48 in 1919; seamen's standard rates
  and pre-war comparators.
- **S8**. *The Commercial Motor*, 20 December 1935, p. 48, "National Agreement for
  Municipal Bus Workers":
  https://archive.commercialmotor.com/article/20th-december-1935/48/national--agreement-for-municipal-bus-workers .
  48-hour six-day guarantee, 46-53 range, minimum daily duty seven hours, eight days
  paid holiday.
- **S9**. *The Commercial Motor*, 31 January 1947, p. 45, "Improved Conditions for
  Municipal Workers":
  https://archive.commercialmotor.com/article/31st-january-1947/46/improved-conditions-for .
  44-hour week in six days, overtime to 48, six extra holidays plus existing 12-day
  holiday.
- **S10**. *The Commercial Motor*, 4 July 1947, p. 29, "Reduced Week for L.P.T.B.
  Men":
  https://archive.commercialmotor.com/article/4th-july-1947/29/reduced-week-for-lptb-men .
  London Transport standard week reduced from 47 or 48 to 44 hours.
- **S11**. *The Commercial Motor*, 14 February 1947, p. 50, "How the 44 hour Week
  Will Affect Costs":
  https://archive.commercialmotor.com/article/14th-february-1947/53/how-the-44-hour-week-will-affect-costs .
  Reduction of drivers' working hours from 48 to 44 per guaranteed week.
- **S12**. *The Commercial Motor*, 22 July 1955, p. 42, "40-hour Week Would be
  Costly":
  https://archive.commercialmotor.com/article/22nd-july-1955/42/40-hour-week-would-be-costly .
  Haulage driver working an average of 52 hours a week on a 44-hour basic week.
- **S13**. *The Commercial Motor*, 31 July 1964, p. 24, "Three-Point Claim for
  Provincial Busmen":
  https://archive.commercialmotor.com/article/31st-july-1964/24/three-point-claim-for-provincial-busmen .
  Provincial standard week of 42 hours; claim for 40 hours.
- **S14**. *The Commercial Motor*, 22 October 1965, p. 41, "40-hour Week for
  Municipal Platform Staff":
  https://archive.commercialmotor.com/article/22nd-october-1965/41/40-hour-week-for-municipal-platform-staff .
  72,000 municipal busmen to get 40-hour week from end of 1965.
- **S15**. *The Commercial Motor*, 18 February 1966, p. 36, "40-hr. week for
  company busmen":
  https://archive.commercialmotor.com/article/18th-february-1966/36/40-hr-week-for-company-busmen .
  More than 100,000 company busmen to get 40-hour week from April 1966; London
  busmen granted theirs in 1964; municipal at beginning of 1966.
- **S16**. *The Commercial Motor*, 5 July 1968, p. 54, "Industrial court's no to
  LT inspectors' claim":
  https://archive.commercialmotor.com/article/5th-july-1968/54/industrial-courts-no-to-lt-inspectors-claim .
  Records the introduction in January 1967 of a five-day forty-hour week for London
  Transport drivers and conductors. The 1967 charter is *The Commercial Motor*,
  26 May 1967, p. 37, "Now TGWU Draws Up Busman's Charter":
  https://archive.commercialmotor.com/article/26th-may-1967/37/now-tgwu-draws-up-busmans-charter .
- **S17**. Hansard, HC Deb 27 November 1970, vol. 807, cc. 231-3W, "Earnings":
  https://api.parliament.uk/historic-hansard/written-answers/1970/nov/27/earnings .
  New Earnings Survey April 1970: normal basic week 40 hours in road passenger
  transport and road haulage; average weekly hours 48.8 and 53.2; gross weekly
  earnings GBP 26 8s and GBP 28 8s.
- **S18**. New Earnings Survey 1980, Table 86, "Average gross weekly earnings,
  hourly earnings and weekly hours, full-time men aged 21 and over, April 1980",
  ONS adhoc 005457 scanned PDF archive:
  https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/adhocs/005457newearningssurveynesgrossweeklyandgrosshourlymeanandweeklyhoursforgreatbritainbyoccupationfortheyears1970to1996 .
  Page D8 (PDF page 3) rows read from the scan: bus and coach drivers 51.3 h total
  (40.9 basic, 10.3 overtime); heavy goods drivers 51.2 (40.6, 10.6); other goods
  drivers 46.9 (40.2, 6.7); other motor drivers 47.0 (39.5, 7.6); bus conductors
  48.9 (40.9, 8.0); general labourers 44.9 (39.8, 5.0). **S18b**: Hansard, HC Deb
  28 July 1982, vol. 28, cc. 591-2W, "Working Week":
  https://api.parliament.uk/historic-hansard/written-answers/1982/jul/28/working-week .
  NES 1972-1981 average weekly hours of full-time manual men; all industries and
  services 45.4 in 1980 and 44.2 in 1981.
- **S19**. Department for Transport, "Staff employed by local bus operators",
  bus07.ods, table BUS07e, "Total hours worked (including overtime) per week, all
  occupations and for bus and coach drivers: United Kingdom, annual from the year
  ending March 1997", updated November 2026:
  https://assets.publishing.service.gov.uk/media/6b0057695c66964971d168f4/bus07.ods .
- **S20**. Office for National Statistics, *Annual Survey of Hours and Earnings,
  Table 14.10a Paid hours worked - Basic, Table 14.11a - Overtime, Table 14.9a -
  Total*, 2026 provisional edition:
  https://www.ons.gov.uk/file?uri=/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14/2026provisional/ashetable142026provisional.zip .
  Full-time 2026 rows used: bus and coach drivers 8212 basic median 39.0, mean 40.2,
  total median 41.5, mean 44.0; delivery drivers and couriers 8214 basic median
  40.0, mean 41.0, overtime mean 1.8, total median 41.8, mean 42.7; large goods
  vehicle drivers 8211 total median 47.8, mean 49.0; road transport drivers n.e.c.
  8219 total median 41.2, mean 43.0; elementary occupations full-time total median
  40.0, mean 41.3; marine and waterways transport operatives 8232 total mean 47.3.
- **S21**. Office for National Statistics, *Annual Survey of Hours and Earnings,
  Table 14*, 2019 revised edition (SOC2010):
  https://www.ons.gov.uk/file?uri=/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation4digitsoc2010ashetable14/2019revised/table142019revised.zip .
  Full-time 2019: van drivers 8212 basic median 40.0, mean 41.9, overtime mean 2.7,
  total median 43.5, mean 44.5; bus and coach drivers 8213 basic median 39.0, mean
  40.8, overtime mean 3.5, total median 41.9, mean 44.3; ship and hovercraft
  officers 3513 basic median 37.5, mean 40.2, total median 38.9, mean 41.2.
- **S22**. Driver and Vehicle Standards Agency, "Drivers' hours and tachographs:
  buses and coaches - 1. Assimilated and AETR rules on drivers' hours", GOV.UK,
  updated 4 December 2025:
  https://www.gov.uk/guidance/drivers-hours-passenger-vehicles/1-assimilated-and-aetr-rules-on-drivers-hours .
- **S23**. Driver and Vehicle Standards Agency, "Drivers' hours and tachographs:
  buses and coaches - 2. Great Britain domestic rules on drivers' hours", GOV.UK,
  updated 4 December 2025:
  https://www.gov.uk/guidance/drivers-hours-passenger-vehicles/2-great-britain-domestic-rules-on-drivers-hours .
- **S24**. Driver and Vehicle Standards Agency, "Drivers' hours and tachographs:
  buses and coaches - Annex 2: Working time rules", GOV.UK:
  https://www.gov.uk/guidance/drivers-hours-passenger-vehicles/annex-2-working-time-rules .
- **S25**. GOV.UK, "Drivers' hours: GB domestic rules":
  https://www.gov.uk/drivers-hours/gb-domestic-rules .
- **S26**. *The Road Transport (Working Time) Regulations 2005*, SI 2005/639:
  https://www.legislation.gov.uk/uksi/2005/639/body ; GOV.UK, "Working time
  rules: lorry, bus and coach drivers and crew":
  https://www.gov.uk/government/publications/working-time-regulations-for-mobile-workers/working-time-rules-lorry-bus-and-coach-drivers-and-crew .
- **S27**. Road Haulage Association, *Pay Report 2026*:
  https://www.rha.uk.net/Portals/0/Membership/Annual%20Cost%20and%20Pay%20Surveys/RHA_Pay%20Report%202026.pdf .
  National 2026 survey: Class B van average gross weekly GBP 607 at 45 hours;
  Class C1 48 hours; Class C 49 hours; Class C+E 55 hours.
- **S28**. Office for National Statistics, "Number of people employed in transport
  related occupations, 2023", adhoc 2207, APS January-December 2023:
  https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/adhocs/2207numberofpeopleemployedintransportrelatedoccupations2023 .
  Delivery drivers and couriers: 194,636 employees and 70,296 self-employed in the
  United Kingdom.
- **S29**. Office for National Statistics, "A guide to labour market statistics",
  section on ASHE:
  https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/methodologies/aguidetolabourmarketstatistics .
  ASHE measures employee jobs on the PAYE register and excludes the self-employed.
- **S30**. Financial Fairness Trust, "Pay and conditions in gig work" (19 August
  2024):
  https://www.financialfairness.org.uk/en-gb/what-we-publish/all-articles/pay-and-conditions-in-gig-work .
  464,000 platform gig workers in 2022; unpaid time between deliveries and
  self-employed contract status.
- **S31**. William E. Bear, report to the Royal Commission on Labour on the Woburn
  Union, Bedfordshire (1892), transcribed by Woburn Sands Collection:
  https://www.mkheritage.org.uk/wsc/people/1892-agricultural-labourers/ .
  Hours of ordinary labourers, horsekeepers, stockmen, ploughmen and carters, and
  the milk-cart driver.
- **S32**. Jean Aitchison, *Servants in Ayrshire 1750-1914* (Ayrshire Archaeological
  and Natural History Society, 2001), PDF:
  http://www.ayrshirehistory.org.uk/Bibliography/monos/servants.pdf .
  Ploughmen, cattlemen and dairywomen hours from the Royal Commission on Labour
  evidence.
- **S33**. Thomas Almeroth-Williams, *Horses and Livestock in Hanoverian London*
  (PhD thesis, University of Leeds, 2013):
  https://etheses.whiterose.ac.uk/19496/1/AlmerothWilliams_Horses%20%26%20Livestock%20in%20Hanoverian%20London.pdf .
  Thirteen Old Bailey stable workers 1750-1810, modal 6:30 am to 8:30 pm, 14-hour
  day; coachmen and grooms on call; 25 per cent at work on Sunday.
- **S34**. Cynthia Brown, "Drovers, Cattle and Dung: The Long Trail from Scotland to
  London", *Proceedings of the Suffolk Institute of Archaeology and History*, vol.
  XXXVIII, part 4 (1996), pp. 428-441:
  https://suffolkinstitute.pdfsrv.co.uk/customers/Suffolk%20Institute/2014/01/10/Volume%20XXXVIII%20Part%204%20(1996)_Drovers%20cattle%20dung%20the%20long%20trail%20from%20Scotland%20to%20London%20Brown_428%20to%20441.pdf .
  12-15 miles a day; 340 miles in 28 days; 3-4 shillings a day early 19th century.
- **S35**. Richard Edward Lowdon, *To Travel by Older Ways: A Historical Cultural
  Geography of Droving in Scotland* (PhD thesis, University of Glasgow, 2014):
  https://theses.gla.ac.uk/5444/1/2014Lowdonphd.pdf . Daily stages of 10-12
  miles; 8 am start, midday dinner; drove sizes and drovers.
- **S36**. Charles Booth, *Life and Labour of the People of London* (1903), carmen
  passage transcribed by the Gander one-name study:
  https://gander.one-name.net/misc/carmen.shtml . London carmen 96-100 hours a
  week inclusive of stable time; about three hours standing.
- **S37**. Conrad Hepworth Dixon, *Seamen and the Law: An Examination of the Impact
  of Legislation on the British Merchant Seaman's Lot, 1588-1918* (PhD thesis,
  University College London, 1981): https://discovery.ucl.ac.uk/id/eprint/1317735/1/282305.pdf .
  84-hour week from four-on/four-off watch; no overtime unless specially agreed;
  1930s still 84 hours; 1920s-30s tramp officers working below in holds; daymen's
  hours; firemen's eight-hour day.
- **S38**. Richard J. Blakemore, "Pieces of eight, pieces of eight: seafarers'
  earnings and the venture economy of early modern seafaring", *Economic History
  Review* 70(4) (2017), pp. 1153-1184, accepted version:
  https://centaur.reading.ac.uk/66967/3/Pieces%20of%20Eight%20ACCEPTED.pdf .
  Monthly wages for the voyage; continuous shifts at sea; paid for time in foreign
  ports; unemployment between voyages.
- **S39**. *The Merchant Seamen of Bristol 1747-1789*, Bristol Historical
  Association pamphlet:
  https://bristolha.org/wp-content/uploads/2019/09/bha038.pdf . Methods of payment
  by voyage or month; able seamen 25-30 shillings a month in the 18th century.
- **S40**. Hansard, HL Deb 30 November 1908, "Sunday Labour in the Mercantile
  Marine":
  https://api.parliament.uk/historic-hansard/lords/1908/nov/30/sunday-labour-in-the-mercantile-marine .
  Seamen and firemen 12 hours a day at sea, Saturdays and Sundays included;
  officers roughly 15 hours a day.
- **S41**. Hansard, HC Deb 13 May 1912, vol. 38, cc. 798-9, "Two-Watch System":
  https://api.parliament.uk/historic-hansard/commons/1912/may/13/two-watch-system .
  Majority of foreign-going vessels carry two officers besides the master; daily
  duty at least 15 hours every day, no more than three consecutive hours' sleep.
- **S42**. Hansard, HC Deb 9 July 1914, "Board of Trade - Class II":
  https://api.parliament.uk/historic-hansard/commons/1914/jul/09/board-of-trade-class-ii .
  Two-watch officers about 15 hours a day, about 100 hours a week.
- **S43**. Hansard, HL Deb 7 November 1912, vol. 12, cc. 879-95, "Mercantile Marine
  Grievances":
  https://api.parliament.uk/historic-hansard/lords/1912/nov/07/mercantile-marine-grievances .
  Twelve-hour day with two watchkeeping officers; sleep in snatches of three and
  a half hours.
- **S44**. United States Bureau of Labor Statistics, *Monthly Labor Review*,
  September 1919, "Rates of Pay, etc., Fixed by National Maritime Board, Great
  Britain", pp. 231-234:
  https://fraser.stlouisfed.org/title/monthly-labor-review-6130/september-1919-604875/fulltext .
  NMB standard rates, hours of labor and determinations for officers, firemen,
  sailors and catering.
- **S45**. Sari Anita Mäenpää, *New Maritime Labour? Catering Personnel on British
  Passenger Liners, 1860-1938* (PhD thesis, University of Liverpool, 2002):
  https://livrepository.liverpool.ac.uk/3176164/1/DX224453.pdf . 1920 table of
  hours by department; 1921 Cunard catering table 7.5-16 hours; NMB 1919 port hours;
  1921 "8 hours within 16 hours"; 1936 overtime after 12 hours; 1943 10-hour day
  with 8 hours consecutive rest.
- **S46**. Alston Kennerley, "The Seamen's Union, the National Maritime Board and
  Firemen: Labour Management in the British Mercantile Marine", *The Northern
  Mariner* 7(4) (1997), pp. 15-28:
  https://cnrs-scrn.org/northern_mariner/vol07/tnm_7_4_15-28.pdf . NMB 1917 and
  1919; ash-dumping overtime rulings; one day's rest in seven at sea and one day
  per month annual leave; 1950 overtime claim.
- **S47**. James McConville, *Industrial Relations in the UK Shipping Industry
  since the Second World War* (PhD thesis, University of Warwick, 1982):
  https://wrap.warwick.ac.uk/id/eprint/110067/1/WRAP_Theses_MCConville_1982.pdf .
  Ratings' 56-hour basic week until the early 1960s; 44 hours in 1964, 42 hours on
  1 April 1965, 40 hours in port from 1965, 40 hours at sea from 1967; 1965 census
  66 hours foreign-going and 73.6 home trade; 1966 strike and Pearson report;
  pre-strike leave 37 days plus 16 Sundays at sea; 48-hour week immediate and 40
  hours a year later, 48 days' leave; 1978 NMB survey 32.02 hours overtime a week;
  leave and overtime 21.9 per cent of average earnings in 1965 and 51.8 per cent in
  1980; leave pay at Articles rate plus food allowance.
- **S48**. Hansard, HC Deb 16 May 1966, vol. 728, cc. 935-40, "Shipping (Seamen's
  Strike)":
  https://api.parliament.uk/historic-hansard/commons/1966/may/16/shipping-seamens-strike .
  Union claim for 40-hour week at sea with overtime above 40, and 12s 6d monthly
  increase for able seamen; strike from 16 May 1966.
- **S49**. Hansard, HC Deb 13 June 1966, vol. 729, cc. 1044-9, "Seamen's Dispute
  (Report of Inquiry)":
  https://api.parliament.uk/historic-hansard/commons/1966/jun/13/seamens-dispute-report-of-inquiry .
  Pearson report: 48-hour week now, 40-hour week in a year, annual leave 39 days,
  cut of two hours overtime over the year.
- **S50**. Hansard, HC Deb 17 June 1966, vol. 729, cc. 354-5W, "Seamen (Rates of
  Pay)":
  https://api.parliament.uk/historic-hansard/written-answers/1966/jun/17/seamen-rates-of-pay .
  Table of seamen's pay and leave, including extra leave for Sundays at sea
  (half-day 1947-51, one day from 1 March 1951; catering six half-days per five
  Sundays 1947-51; half-day per Saturday afternoon 1960-61); overtime after noon
  Saturday and all day Sunday from 12 June 1961.
- **S51**. Hansard, HC Deb 20 June 1966, vol. 730, cc. 38-54, "Seamen's Strike":
  https://api.parliament.uk/historic-hansard/commons/1966/jun/20/seamens-strike .
  Government statement on leave and the strike; pre-strike leave of 51 days
  including Sundays at sea (Prime Minister's figure) and Pearson's 39 days.
- **S52**. International Labour Organization, *Maritime Labour Convention, 2006,
  as amended*, Regulation 2.3 and Standard A2.3 (hours of work and rest), Standard
  A2.4 (leave):
  https://www.ilo.org/sites/default/files/wcmsp5/groups/public/@ed_norm/@normes/documents/normativeinstrument/wcms_763684.pdf .
- **S53**. Maritime and Coastguard Agency, *MSN 1877 (M) Amendment 2: MLC 2006 -
  hours of work and entitlement to leave; application of the Hours of Work
  Regulations 2018*, GOV.UK, 4 October 2022:
  https://www.gov.uk/government/publications/msn-1877-m-maritime-labour-convention-2006-hours-of-work-and-entitlement-to-leave/msn-1877-m-amendment-2-mlc-2006-hours-of-work-and-entitlement-to-leave-application-of-the-hours-of-work-regulations-2018 .
  UK minimum 10 hours' rest in 24 and 77 hours' rest in 7 days; exceptions; 2.5
  days annual leave per month plus 8 public holidays; employed seafarers include
  contractors.
- **S54**. Department for Transport, Behavioural Insights Team and Transport
  Research Laboratory, *Understanding Seafarer Roster Patterns and Fatigue on
  Vessels*, June 2023:
  https://assets.publishing.service.gov.uk/media/65687723cc1ec500138eef95/understanding-seafarer-roster-patterns-and-fatigue-on-vessels.pdf .
  Roster patterns 1 week/1 week to 5 months/1 month; most seafarers up to 12 hours
  a day; 80-85 per cent doing 12-hour days per union representative; kitchen staff
  longer rosters up to 5 months; senior staff overtime.
- **S55**. Michelle Thomas, *Lost at Sea and Lost at Home: The Predicament of
  Seafaring Families* (Seafarers International Research Centre, Cardiff University,
  2003):
  https://orca.cardiff.ac.uk/id/eprint/167442/1/Lost%20at%20Sea%20and%20Lost%20at%20Home.pdf .
  Senior Western officers 3-4 month contracts and 4 months on/4 months off;
  junior officers work-to-leave ratio about 4:3; Filipino ratings 9-month contracts;
  coastal 2 weeks on/2 weeks off; single contracts with no income during leave.
- **S56**. Nautilus International, *Social Conditions Report 2022*:
  https://nautilusint.org/sites/default/files/2026-07/nautilus-social-conditions-report-2022__nautilus_social_conditions_report_2022.pdf .
  36 per cent of respondents felt pressure to alter or adjust hours-of-work and rest
  records; 33 per cent always confident in record accuracy; 20 per cent never
  confident.
- **S57**. Department for Transport, *Post Implementation Review: The Merchant
  Shipping (Maritime Labour Convention) (Hours of Work) Regulations 2018*, 2025:
  https://www.legislation.gov.uk/ukia/2025/175/pdfs/ukia_20250175_en.pdf .
  Incomplete records make actual compliance with work and rest hour requirements
  unclear.
- **S58**. Royal Museums Greenwich, "What are watches on board ship?":
  https://www.rmg.co.uk/stories/maritime-history/what-are-watches-on-board-ship .
  Background on the four-hour watch system and dog watches (Royal Navy example).
- **S59**. Hansard, HC Deb 5 December 1928, vol. 223, cc. 1201-2, "Motor Drivers
  (Working Hours)":
  https://api.parliament.uk/historic-hansard/commons/1928/dec/05/motor-drivers-working-hours .
  Minister of Labour: normal hours of the great majority of omnibus drivers were
  48 a week in 1928, with longer hours in some cases; no statutory regulation.

## Open questions and limits

1. **Road passenger crew before 1890.** The 1853, 1879 and 1880s sources are London
   and Middlesbrough/Reading/Dublin evidence; no national return of tramway hours
   was found for 1860-1894. The 84-105 hour band is therefore a documented urban
   band, not a national average. Earlier horse-tram operation outside London may
   have worked shorter or longer days; no source was found that measures it.
2. **Tram and bus conductors after 1970.** The grade disappears from ASHE after
   1982. The recommendation uses the bus driver's hours for the surviving platform
   grade and the 1980 NES conductor ratio (48.9 against 51.3 hours) only where a
   separate conductor figure is needed.
3. **1981-1996 bus and van hours.** The 1980 NES scan and the 1997 DfT series are
   measured; the intervening years were not transcribed. The values in the table
   are interpolated (ESTIMATE) between those two measured reference points. The
   full NES 1970-1996
   scanned archive exists at source S18 and could be read with OCR if exact annual
   values are needed.
4. **Horse transport before 1850.** The 14-hour stable worker day comes from a
   small Old Bailey sample of 13 witnesses in London; it is not a national average
   and covers stable staff rather than all drivers. Rural carters before 1892 are
   not directly measured; the 1892-94 Royal Commission evidence is used as the
   closest proxy.
5. **Drover annual hours.** Drovers were contractors; the 1,200-2,000 hour annual
   range is an ESTIMATE for 100-200 drove days and should be treated as low
   confidence.
6. **Seafarers' annual weeks.** Historical records measure hours per week on
   articles well, but weeks under articles per year are poorly measured. The
   44-48 week band assumes regular employment; casual tramp seamen had unpaid
   waiting time between voyages. Modern rotational contracts make annual hours
   depend entirely on the roster, which ranges from 1:1 to 5:1; the table gives
   roster-based values rather than a single number.
7. **Officers' actual hours, 1965-1990.** The 1965 census and 1978 overtime survey
   cover ratings; officer hours are inferred from the all-seafarer average and
   marked ESTIMATE. Modern ASHE ship officer paid hours (41.2 in 2019) conflict
   with the 12-hour day x 7 days found in ferry rosters because ASHE reports
   employee paid hours in the survey week and does not capture rotational sea time.
8. **Modern maritime pay basis.** Whether a given annual pay figure covers all
   hours on board (consolidated salary) or only time on board plus statutory leave
   (day-rate contract) is not visible in ASHE or in the wage series. The conversion
   to an hourly rate for a rotational contract should use the roster's actual annual
   hours; a figure that covers only 26 weeks of work must not be divided by a
   52-week year.
9. **Royal Navy.** The pakset's sea grades are merchant marine grades. Royal Navy
   pay and watchkeeping (four-hour watches in three watches at sea) are outside this
   report; if a naval grade were ever added, its hours and leave basis would need
   separate research.
