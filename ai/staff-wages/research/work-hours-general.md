# British employee working hours, 1750–2050: evidence report

**Prepared**: 22 December 2026, for the pakset staff-wage model (`New/config/staff.tab`).
**Status**: scratch evidence report (not a knowledge-base page). All URLs were fetched or searched on
22 December 2026; where a figure is quoted from a source that itself quotes a primary record, both
are named.

**Purpose.** To establish actual and normal hours at work per day and week, days per week, weeks
worked per year, paid leave, shift patterns and overtime for British employees from 1750 to 2050,
so that annual salaries and weekly wage rates can be converted into hourly rates and then into
the game's monthly staff charge. The game is Simutrans-Extended running the pak128.Britain-Ex
pakset; the staff wage and grade file is `New/config/staff.tab`. The game has no night: its
active day is 16 hours. That 16-hour period is the operating day of a facility, not the daily
working time of an employee; section 5 sets out the correct arithmetic.

## 0. Terms, measures and confidence

- **Normal (standard, basic) hours**: hours for which the basic weekly or hourly rate is paid,
  before overtime. Published collective agreements and statutes normally fix a normal week.
- **Actual hours at work**: hours actually worked, excluding meal breaks, including overtime
  (paid and unpaid where the source includes both). The Labour Force Survey (LFS) "average actual
  weekly hours" includes paid and unpaid overtime and counts absent workers (including those on
  holiday) as working zero hours in the reference week. Average actual weekly hours multiplied
  by 52 therefore approximates annual hours actually worked; weeks containing holidays are
  included in the average as zero-hour weeks.
- **Paid hours (ASHE)**: hours on which pay was calculated in the April pay period; includes basic
  hours and paid overtime, but excludes unpaid overtime. ASHE estimates are for employees whose
  pay was unaffected by absence.
- **Weeks per year worked**: the Bank of England's `A54` series `AJ`, "average weeks per year
  worked", after holidays, sickness and strikes (source: Matthews, Feinstein and Odling-Smee,
  *British Economic Growth 1856–1973*, appendix D). It fell from 49.0 (1856–1900) to 45.3 (1971).
- **Weeks lost to holidays**: Bank of England `A54` column `AF`, "average weeks per year lost due
  to holidays". This measures time not worked, paid or unpaid: 1.3 weeks in 1856–1910 (mostly
  unpaid public holidays), 2.1 weeks in 1924, 2.3 in 1937, 3.1 in 1950, 4.2 in 1970 and 4.5 in
  1972. It is not the same as statutory paid annual leave.
- **Paid annual hours** = normal weekly hours × 52. This is the salary-to-hourly equivalence
  basis where annual leave is paid (for example £30,000 ÷ (37.5 × 52) = £15.38 per hour).
- **Annual normal hours at work** = normal weekly hours × weeks actually worked (`AJ`). This is
  lower because it removes holiday weeks; it is the right basis where leave is unpaid or where
  the question is hours actually spent at work at normal rates.
- **Grades** (as in `New/config/staff.tab`): grade 4 general labourer (cleaners, porters, shed
  labourers, stablemen, dockers, baggage handlers); grade 12 workshop and maintenance staff
  (fitters, turners, boilermakers, electricians, aircraft engineers, farriers); grade 14 station
  and office staff (booking and goods clerks, ticket collectors, checkers, office clerks); grade
  17 foreman and supervisor (chargehands, running foremen, station inspectors, office section
  heads, dock foremen); grade 18 operational manager (shedmasters, depot managers, large-station
  stationmasters, harbour masters, small-company managers); grade 21 senior manager and company
  officer (heads of department, general managers, company secretaries, chief accountants,
  executive directors).
- **Confidence**: **High** = official measured series with a stated basis, or primary statute;
  **Medium** = measured but partial, single-employer, occupational proxy, or cross-checked from
  two secondary sources; **Low** = fragmentary evidence or inference; **ESTIMATE** = a value
  chosen by the author because no measurement exists, not a measured figure; **Projection** = no
  evidence exists for the period (post-2026).
- **Abbreviations**: BoE = Bank of England; ONS = Office for National Statistics; LFS = Labour
  Force Survey; ASHE = Annual Survey of Hours and Earnings; BLS = United States Bureau of Labor
  Statistics; ORR = Office of Rail and Road; ASLEF = Associated Society of Locomotive Engineers
  and Firemen; TfL = Transport for London; DfT = Department for Transport; TOC = train operating
  company; WTR = Working Time Regulations 1998; FTE = full-time equivalent.
- **A "turn"** is one rostered period of railway duty (a shift). A **spreadover** or **split
  duty** is a day's work divided into two or more periods with a long unpaid or paid gap between
  them. A **relay** in a textile mill was a system of staggered child labour sets that extended
  the machinery's operating day; the 1850 Factory Act ended it by fixing common starting and
  finishing times.

## Executive summary

1. **The long-run fall is real but later and smaller than the Victorian fallback assumes.** The
   normal week of manual workers was about 62.5 hours in 1860, 56.9 in 1880, 54.9 in 1913, 48
   in 1920, 44.6 in 1950, 40 in 1970 and 39 in 1980. Actual full-time manual hours were higher
   than normal hours in most years (65.0 in 1856, 57.7 in 1900, 49.5 in 1937, 46.8 in 1960,
   44.1 in 1970) because of overtime.
2. **The Victorian 12 hours × 6 days = 72 hours pattern is an upper bound, not the national
   average.** It existed in some trades and factories, especially before 1850, and in shops and
   some transport work. The measured average for full-time manual workers was 65.0 hours in 1856
   and 57.7 in 1900; Voth's estimates for 1800 are about 3,328 annual hours (about 64 hours per
   week averaged over 52 weeks). A general labourer's normal week was about 60–63 hours in
   1860–70 and 56–58 hours in 1880–1900.
3. **The proposed "1920–1950 = 10 hours × 6 days = 60 hours" pattern is contradicted by the
   evidence.** The established normal week was 48 hours (8 hours × 6 days or equivalent) from
   1919, and 44 hours from 1947 for engineering and railway wages grades. Average actual hours
   were about 46–50. Sixty-hour weeks appear only in exceptional cases: early-1920s railway
   running turns of 12–15 hours, 1930s bus "spreadover" duties of 70–75 hours *on duty* for 48
   hours' pay, and wartime munitions (engineering 54.1 hours in 1943). The correct interwar
   normal pattern is 8h × 6d (48h), and the post-1947 pattern 8.5–9h × 5–5.5d (44h).
4. **The modern 8h × 5d = 40h pattern is broadly supported for general manual and workshop staff,
   with two corrections.** The average full-time worker actually works 36.5 hours per week
   (2025), and paid hours average 38.6 for full-time employees. Rail employees are contracted
   to about 35 hours per week, with managerial and head-office staff commonly on 37; office
   clerical staff average 37.7 paid hours. Modern general manual/workshop normal hours are
   37.5–40; transport operational staff are 35 (rail) to 40 (bus median).
5. **Clerks, managers and senior officers were salaried (annual/monthly), not hourly paid.**
   Railway clerks were on annual salary scales by 1907–1920; British Railways reported salaried
   staff separately in 1958; the 1960 Guillebaud settlement gave salaried staff +10% against
   +8% for wages grades. Headquarters staff (grades 14, 17 office, 18 and 21) should remain
   annual/12 monthly. Hours are needed only to express a salary as an hourly equivalent, not to
   determine the monthly charge. Works foremen and supervisors (grade 17 in depots) were
   weekly-paid wages grades with overtime into the 1960s–70s, so their annual figure is built
   from the weekly rate.
6. **The 16-hour active day enters only through shift cover.** A post staffed for every active
   hour is 16 × 7 = 112 post-hours per week. Dividing 112 by the employee's normal weekly hours
   gives the number of whole-time equivalents (FTE): 1.56 at 72h, 1.87 at 60h, 2.33 at 48h,
   2.55 at 44h, 2.80 at 40h, 2.99 at 37.5h and 3.20 at 35h. Declaring the establishment directly
   overstates the wage bill by that factor.

## 1. Chronology

### 1.1 1750–1830

- **Measured pattern.** Voth (2001) estimates male labour input in England from six sets of court
  witness statements: a working day of about **11 hours** (a 12-hour span from 7am to 7pm less
  about 1.5 hours for meals); in the 1750s, about **208 working days a year** (Sundays, Saint
  Monday — the custom of taking Monday as an extra day off — and 53 holy days) giving a
  lower-bound 2,288 annual hours (2,631 upper bound); by
  1800/03, about **306 working days** (52 Sundays and 7 holidays) giving 3,366 hours (3,538
  upper bound). His preferred estimates (Table 5) are **2,576 hours in 1760, 3,328 in 1800 and
  3,356 in 1830**. The day length was roughly constant; the increase came from more days worked
  as Saint Monday and religious holidays declined. A 66-hour nominal six-day week (11 × 6) is a
  reasonable normal-week description; averaged over 52 weeks the actual figure rose from about
  49.5 to 64 hours.
- **Days and weeks.** Six days was the normal working week; Sunday rest was general. Saturday
  was a full working day. Annual holidays were numerous in 1750 but declining; by 1800 largely
  reduced to Sundays and about seven days at Christmas, Easter and Whitsun.
- **Class and occupation.** The 11-hour estimate is an average over many occupations, not every
  trade; some London trades worked closer to 12 hours. Clerks in the Bank of England had public
  hours of 9am–5pm, Monday to Saturday; with about 1.5 hours for dinner this is about 7 hours
  of work per day for established clerks, 7–7.5 for senior men, but junior clerks often worked
  10–12 hours with evening ledger work and Saturday work. This is a single large employer, not a
  national average, but it shows the white-collar/manual gap.
- **Transport staff.** Stagecoach crews, wagoners, canal boatmen and dock labourers had irregular
  and often very long days, with no annual-hours guarantee; dock work was casual. No measured
  weekly-hours series exists for these groups before the railway era. Confidence in any
  transport-specific figure for this period is **Low**.
- **Women.** Voth's estimates are for males only. Women's paid work was lower-paid, often
  casual or seasonal, and women were largely excluded from skilled transport and heavy trades.
  There was no general statutory limit on hours (the 1802 Health and Morals of Apprentices Act
  covered only parish apprentices in mills).
- **Sources**: Voth (2001), *Journal of Economic History* 61(4), 1065–1082, and Voth (1998),
  *Journal of Economic History* 58(1); Voth discussion paper, table 4 and footnotes 37–40;
  Murphy (2017), *Past & Present* 236, 99–132; BoE `A54` composite columns `AV`/`AW`.

### 1.2 1830–1870

- **Normal week.** Adult male manual workers commonly worked a **10–12 hour day, six days a
  week**. The Bank of England's normal-hours series for all manual workers is **62.5 hours in
  1860** and **60.7 in 1870**; actual weekly hours of full-time manual workers were **64.5 in
  1860** and **62.7 in 1870**. At about 49 weeks worked per year this is roughly 3,060–3,180
  annual normal hours. The 12h × 6d = 72h pattern was the top of the range, not the average.
- **Engineering fitters and turners** (grade 12 proxy): normal week **58.5 hours in London**
  (1851, 1861, 1866, 1871), **57.5 in Manchester** (1866, 1871) and **59 in Liverpool** (1866);
  the 1871–72 Nine Hours movement won **54 hours** in Newcastle and elsewhere, with shipbuilding
  on the Clyde at 51 hours and building trades following. *British Labour Statistics:
  Historical Abstract 1886–1968* (hereafter *BLS Historical Abstract*), Table 1; Webb and Webb,
  *History of Trade Unionism*, ch. 6.
  Building labourers worked **60 hours in summer and 53 in winter** (London, 1839) and **58.5
  hours** (1851); *BLS Historical Abstract*, Table 3.
- **Days, holidays, overtime.** Six days a week; Saturday half-day was not yet general in
  engineering (a 54-hour week could be nine hours on six days, or nine hours on five days and
  shorter Saturday). Paid holidays for manual workers were almost unknown; the 1.3 weeks a year
  lost to holidays in the Bank series for 1856–1910 were mainly unpaid. Systematic overtime in
  booms was a trade-union grievance in engineering; premium overtime rates became common by the
  1860s.
- **Statutes (women, young persons and children only).**
  - **1833** (3 & 4 Will. 4 c.103): no night work for under-18s in textile mills; under-18s no
    more than **12 hours a day / 69 a week**; children under 9 not employed; under-13s in mills
    limited to 9 hours a day / 48 a week; two hours' schooling for children.
  - **1844**: children aged 8–13 to work **6.5 hours a day with 3 hours' schooling**; women and
    young persons (13–18) limited to **12 hours a day**.
  - **1847** (10 & 11 Vict. c.29, the Ten Hours Act): women and young persons in textile
    factories limited to **11 hours a day / 63 a week from 1 July 1847**, and **10 hours a day /
    58 a week from 1 July 1848**.
  - **1850** (13 & 14 Vict. c.54, the "Compromise Act"): spread limited to 6am–6pm (7am–7pm in
    winter), Saturday to 2pm; **10.5 hours on five days and 7.5 on Saturday = 60 hours**, with
    fixed common meal times, ending the relay system. Adult men were not covered, but in textile
    mills they largely worked the same machinery hours as the protected women and young persons.
  - **1867**: Factory Acts Extension Act and Workshops Regulation Act extended protection to
    non-textile factories and smaller workshops (women and young persons).
- **Sources**: *BLS Historical Abstract* Tables 1–3; Bank of England `A54` columns `R`, `X`,
  `AF`, `AJ`; legislation.gov.uk texts for 1833, 1847, 1850; Hansard 3 May 1850; Burgess,
  *The Origins of British Industrial Relations*; US Bureau of Labor Statistics Bulletin No. 80
  (1909) table of Factory Acts.

### 1.3 1870–1900

- **Normal and actual hours.** Normal weekly hours of all manual workers fell from **60.7 (1870)
  to 56.9 (1880), 56.7 (1890) and 55.7 (1900)**; actual full-time manual hours fell from
  **62.7 to 58.9, 58.7 and 57.7**. With about 49 weeks worked, annual normal hours at work were
  about **2,790 in 1880 and 2,730 in 1900**. The normal day was becoming **9–10 hours**; the
  Saturday half-day spread in organised trades.
- **Engineering and building.** Engineering fitters were on **54 hours** in London, Manchester,
  Liverpool and Birmingham from 1880 to 1900; London engineering remained 54 until 1900, other
  centres 53. Building: bricklayers and labourers were on **52.5 hours in summer / 47 in winter**
  in London in 1880, and commonly **50 / 47.5** or **54 / 49** in the provinces by 1900–1914;
  *BLS Historical Abstract* Tables 1–3.
- **Railways.** Railway running staff worked long hours: an 1894 Board of Trade return recorded
  reductions for 540 men in **signalmen 69→50, guards 72→60, porters 77→65.5, shunters
  65→56 and others 74→63**, an average from **71 to 59 hours**. The 1892 Select Committee
  recommended that booked time of drivers, firemen and guards should not exceed **66 hours a
  week or 12 hours a day**, but expressly rejected a legal limit. The Regulation of Railways Act
  1889 s.4 required returns of excessive hours; the 1893 Act gave the Board of Trade powers.
  By 1909 the Board's administrative norms were 10 hours/day and 60 hours/week on average for
  enginemen and goods guards, with a 12-hour daily maximum; 10 hours maximum for signalmen
  (8 hours at junctions); 12 hours for porters. These were not statutes.
- **Railway clerks.** Salaried; office clerks generally **48 hours a week**, sometimes with
  Saturday as a half-day and normally no Sunday work. Operating/station clerks worked
  **10 hours a day**, often longer unpaid overtime, and alternate Sundays; they had 12 days'
  paid holiday a year, Clearing House clerks a fortnight.
- **Statutes.**
  - **1874** (37 & 38 Vict. c.44): women and young persons in textile factories limited to
    **56.5 hours a week** (10 hours Monday–Friday plus 6 on Saturday plus half an hour for
    cleaning), period 6am–6pm or 7am–7pm.
  - **1878** (41 & 42 Vict. c.16): consolidation; **56.5 hours** in textile factories and
    **60 hours** in non-textile factories/workshops for women and young persons; children under
    10 excluded; Saturday half-day.
  - **1901** (1 Edw. 7 c.22): **10 hours/day and 55.5 hours/week** in textile factories;
    **10.5 hours/day and 60 hours/week** in non-textile factories and workshops for women and
    young persons. Adult men outside mines and railways remained without a general statutory
    limit.
  - **1871 Bank Holidays Act**: four bank holidays in England and Wales (Easter Monday, Whit
    Monday, first Monday in August, 26 December), in addition to the common-law holidays
    Christmas Day and Good Friday.
- **Sources**: Board of Trade, *Second Annual Report on Changes in Rates of Wages and Hours of
  Labour* (1894 report, pub. 1895), railway section; Hansard 22 Feb 1907 and 2 Aug 1909;
  McMahon (1993), pp. 28–9; *BLS Historical Abstract* Tables 1–3; legislation.gov.uk 1874, 1878,
  1901; UK Parliament 1874 second-reading debates; Bank of England `A54`.

### 1.4 1900–1914

- **Normal hours.** All manual workers: **55.7 (1900), 55.1 (1910), 54.9 (1913)**; actual
  full-time manual workers **57.7 (1900), 57.1 (1910), 56.9 (1913)**. Weeks worked 48.8 in
  1913; holiday time lost 1.3–1.4 weeks (largely unpaid). Annual normal hours at work about
  **2,680**.
- **By trade.** Engineering fitters: **53 hours** in Manchester, Liverpool and Birmingham and
  **48 or 54** in London (1906–1914); building labourers/bricklayers 49.5–54 in summer and
  46.5–49.5 in winter; agriculture **58 hours basic** (1914); railway engine drivers: Board of
  Trade 1907 inquiry covering **18,354 drivers**, of whom the majority worked **60–62 hours a
  week** and **3,689 worked more than 66 hours**; in July 1906, 1 shift in 22 exceeded 13 hours.
  A 1907 union census covering about 243,000 men recorded average nominal weekly rates of 23s
  11d (drivers 38s 10d, guards 26–27s, foremen checkers 27s 7d), with about half paid time rates
  for overtime and most of the rest time and a quarter.
- **Clerks.** Office clerks 48 hours; railway passenger/station clerks 10 hours a day plus
  alternate Sundays (about 60–66 hours in a week with Sunday duty), no statutory half-holiday;
  Post Office assistant clerks 42 hours (1908); salaried monthly or annual.
- **Statute.** **Coal Mines Regulation Act 1908**: workers not below ground more than **8 hours**
  in 24 (plus manager's power to extend by one hour on not more than 60 days a year); partly in
  force 1 July 1909, wholly 1 January 1910. No general limit for adult men elsewhere.
- **Sources**: Bank of England `A54`; *BLS Historical Abstract* Tables 1–3, 8; Phillips,
  *Civilian Specialists at War*, citing Cd. 6053, pp. 188–9; Hansard 15 Feb 1907; Anderson
  (2017); *Journal of the Royal Statistical Society* review of the ASRS census (1908);
  McMahon (1993); Hansard 3 Jul 1908; Coal Mines Regulation Act 1908.

### 1.5 1914–1918

- **The normal week stayed on paper at 54.7 hours (1914), but actual hours rose sharply.** The
  pre-war protective limits were suspended in war industries. Pencavel (2014), citing the
  Health of Munition Workers Committee, records that in 1914–15 a 70–90 hour week was common
  for men, over 90 not infrequent and cases over 100 occurred; an early-1916 survey of over
  3,000 men in eight armaments factories found more than a third of men aged 41 and over working
  70–100 hours, 58% of boys aged 18 and under over 60 hours, and a majority of 1,326 women over
  60 hours a week. Women munition workers averaged about **64.7 hours** a week in September
  1916–July 1917, often on two shifts of 13.5 hours plus a Saturday.
- **Official wartime limits.** The Health of Munition Workers Committee (January 1916)
  recommended for men **65–67 hours** a week including overtime, and for women and girls
  **60 hours**, with Sunday work avoided. The Home Office General Order of September 1916
  allowed women and boys over 16 **12-hour shifts up to 60 hours a week**; by January 1918 the
  recommendation was reduced to **55 hours** for women and a 13-hour daily maximum. General
  Orders and extra hours required Home Office sanction.
- **Railways.** ASLEF recorded turns of **15 and 16 hours** being very common in January 1918,
  up to **29 hours** without relief, and weekly hours ranging from **70 to 121** affecting nearly
  200 depots. The 1919 eight-hour settlement was a direct reaction to these conditions.
- **Productivity evidence.** In the 1917 House of Lords debate on munition workers, Dr Vernon's
  figures were quoted: men on heavy work produced 100 in 66.7 nominal hours and 122 in 56.5
  working hours; women on heavy lathe work produced as much in 50 hours as in 66, and better than
  in 77.
- **General pattern.** Six or seven days, Sunday work reintroduced; holidays curtailed. Women
  entered munitions, buses, trams and railways in large numbers; 77.6% of employees in the
  ammunition and explosives industry were women by December 1918.
- **Sources**: Pencavel (2014), *Economic Journal*, "The Productivity of Working Hours";
  Hansard 16 May 1916, 5 Jul 1916, 30 Mar 1916 and 5 Dec 1917; FRASER reprints of HMWC
  memoranda (US BLS Bulletins 221 and 230); Raynes, *Engines and Men*, ch. 19; BoE `A54`
  column `O`/`X` (the Bank series repeats 56.7 for 1918, essentially the 1914 level, and does
  not capture the wartime peak).

### 1.6 1919–1939

- **The 1919 eight-hour day and 48-hour week.** The ILO Hours of Work (Industry) Convention
  (No. 1) was adopted at Washington on 28 November 1919, limiting industrial hours to **8 in
  the day and 48 in the week**. The United Kingdom **never ratified it** (still listed as
  unratified in 2003), because British hours were set by collective bargaining rather than
  statute. The ILO's own history records that more than **4 million of the 12 million** British
  workforce had their working day reduced to eight hours in 1918–19. The 1919 railway agreement
  fixed a guaranteed **48-hour standard week** from 1 February 1919 (railway workshops **47
  hours**), with overtime at time-and-a-quarter, Sunday duty at time-and-a-half, night duty
  (10pm–4am) at time-and-a-quarter, 12 hours' rest between turns (minimum 9 away from home) and
  **one week's paid holiday after 12 months**. Daily hours could exceed 8 if the weekly total
  did not exceed 48; regular Sunday duty remained outside the 48 hours every second or third
  Sunday in some grades.
- **Manual hours in the interwar years.** Normal weekly hours of all manual workers:
  **47.9 (1919), 47.6 (1920), 48.4 (1926), 48.1 (1929), 48.0 (1937)**. Actual weekly hours of
  full-time manual workers: **51.3 (1919), 49.2 (1920), 47.6 (1921), 46.7 (1924), 48.1 (1926),
  48.2 (1929), 49.5 (1937), 47.4 (1938)**. Short-time in the Depression produced the lower
  1931–32 figures; overtime produced the higher late-1930s figures. Weeks worked were 47.6;
  holiday time lost 2.1 weeks (1924) rising to 2.3 (1937).
- **Engineering fitters.** Standard **47 hours** from 1919 (down from 54); timeworking fitters
  actually worked **49.2 hours in 1929, 45.8 in 1931, 46.2 in 1932, 50.3 in 1938, 53.0 in 1939
  and 58.4 in 1940**; the 1926–38 mean was about 49–50, with short-time below 47 in the slump.
- **Clerks.** The 8-hour day was introduced for station clerks on 1 February 1919; a Railway
  Clearing House/companies agreement of 1 March 1920 set a **48-hour rostered week** for
  day-workers (five long days and one half-day), **8 hours a day and 48 hours a week** for
  station clerks with a quota of Sundays, and one day off in ten for continuous night clerks.
  Other railway clerks remained on 48 hours until **1947**. Salaried; overtime generally not
  paid or paid only by favour; 1919 railway agreement gave one week's paid holiday.
- **Buses and road transport.** The great majority of omnibus drivers had a normal **48-hour
  week** (1928), but some worked longer. The Road Traffic Act 1930 s.19 (maximum 5.5 hours'
  continuous driving, 11 hours' driving in 24, 10 hours' rest) produced "split" or "spreadover"
  duties (a day divided into separated spells with a long gap between): a 1934 Hansard debate
  described men on duty **70–75 hours a week** to earn a 48-hour
  week's pay, leaving home at 5am and returning at 10–11pm, and women affected too. The 1935
  municipal bus national agreement set a **48-hour week of six days** (local variation 46–53
  hours, minimum daily duty 7 hours), left spreadovers to local negotiation, and gave **8 days'
  paid annual holiday** after 12 months (garage day staff 47–48 hours, night staff 48). The 1937
  London bus strike reduced the maximum permanent duty from **8.5 to 8 hours a day**; the men
  had claimed 7.5 hours.
- **Factory hours.** The **Factories Act 1937** (1 Edw. 8 & 1 Geo. 6 c.67) limited women and
  young persons to **9 hours a day and 48 hours a week** from **1 July 1938**, with 44 hours for
  under-16s from 1939; overtime was capped at 100 hours a year and 6 hours a week. This replaced
  the 1901 limits (55.5 hours in textiles, 60 in other factories).
- **Paid holidays.** The **Holidays with Pay Act 1938** empowered trade boards, agricultural
  wages committees and the Road Haulage Central Wages Board to require **one week's** paid
  holiday a year (a maximum, not a general statutory right for all workers). The Amulree
  Committee estimated in March 1938 that **7.75 million of 18.5 million** workpeople (about 40%)
  had some paid holiday; by February 1939 the Ministry of Labour estimated **9 million**; by
  July 1941 about 2.3 million covered by the Act (virtually all of them) plus about 5 million
  under voluntary agreements. Salaried workers had had paid holidays for many years.
- **Sources**: ILO C1 text and ILO history article; Hansard 1 Jul 1921 (MacNamara), 16 Feb
  1920, 23 Feb 1926 and 28 Feb 1927; 1922 *Encyclopædia Britannica*, "Hours of Labour"; Raynes,
  *Engines and Men*, ch. 21; McMahon (1993), pp. 31–3; Hansard 4 Apr 1911 and 14 Jul 1913;
  1928 omnibus hours Hansard; Hansard 28 Jun 1934 (spreadovers); *Commercial Motor* 20 Dec 1935
  (municipal bus agreement); Hayward (2016) on the 1937 London bus strike; *Commercial Motor*
  31 Jan 1947 and 4 Jul 1947; Hart (2001); BoE `A54`;
  Factories Act 1937; Holidays with Pay Act 1938 and Hansard 14 Jul 1938, 23 Feb 1939, 14 Mar
  1940, 10 Jul 1941.

### 1.7 1939–1945

- **Hours lengthened.** The normal week remained 48 hours in most industries, but actual hours
  rose. The US Bureau of Labor Statistics, using Ministry of Labour Gazette figures, reports
  that the UK weekly average reached **50 hours in July 1943**, fell to **45.8 in January 1946**,
  and was 46.2 in October 1946 against 46.5 in October 1938. Male manual workers in engineering
  worked **54.1 total hours (47.2 basic + 6.9 overtime) in 1943**, 51.3 in 1944 and 49.3 in 1945;
  timeworking fitters averaged 58.4 in 1940. Wartime holidays were curtailed: the Bank series
  puts holiday weeks lost at 2.78 in 1945, against 2.31 in 1937.
- **Rail, buses and war work.** Railway and bus staff remained on 48-hour standard weeks with
  heavy overtime and Sunday work; long turns returned. The Bank's normal-hours series is fixed
  at 47.9 in 1945, so it does not capture the wartime peak; the engineering series and the BLS
  average are better measures of actual wartime hours.
- **Industrial relations.** No new statutory hours limit was introduced for adult men. The
  **Conditions of Employment and National Arbitration Order 1940 (No. 1305)** was made on 18
  July 1940 under the Defence (General) Regulations (not in 1939 as sometimes stated); it
  established the National Arbitration Tribunal, made strikes and lock-outs unlawful unless the
  dispute had first been reported to the Minister and not referred within 21 days, and required
  employers to observe recognised terms and conditions. It came into operation in July 1940.
- **Women.** War production drew large numbers of women into engineering, transport,
  agriculture and the forces; protective hours were relaxed by emergency orders, as in 1914–18.
- **Sources**: US BLS Bulletin No. 934 (1948), "Wage Trends and Wage Policies: Various Foreign
  Countries", pp. 50–51; Rubin (1995) appendix table A7.1; Hart (2001) appendix table A2.1;
  Hansard 22 Apr 1947 (five-day week in coal from 4 May 1947); Cornell Law Review, McKelvey
  (1952) on Order 1305; Hansard 4 Feb 1943; BoE `A54`.

### 1.8 1946–1960

- **Post-war reductions.** After VE/VJ day hours fell quickly. Hansard (3 July 1947) recorded
  that since V-J day about **5.5 million workers** had their hours reduced by about 3 hours a
  week, to a level of **about 44 hours**; in 1946 two million workers had reductions averaging
  2.75 hours and between January and May 1947 a further 3.37 million averaging 3.5 hours.
  The **engineering** employers agreed in November 1946 a reduction from **47 to 44 hours** with
  a **five-day week**, in exchange for no pay increase; it took effect in 1947. The **coal
  mines** moved to a five-day week on **4 May 1947**. The **Guillebaud Court of Inquiry**
  (report 26 June 1947) reduced the **railway wages-grade standard week from 48 to 44 hours**,
  and **clerical staff to 42 hours**; London Transport traffic and maintenance staff moved from
  48/47 to **44 hours** in July 1947, and municipal bus workers from April 1947 had a **44-hour
  guaranteed week in six days** (with overtime up to 48 hours obligatory pending recruitment).
- **Measured hours.** All manual workers' normal week: **44.6 (1950) to 43.3 (1960)**; actual
  full-time manual: **46.1 (1950) to 46.8 (1960)**, with overtime of 2–5 hours a week.
  Engineering fitters: basic **44.2 (1950), 44.0 (1955), 42.2 (1960)**; actual **46.7, 48.8 and
  47.0**; overtime **2.5, 4.8 and 4.8** hours. Agriculture: **47 hours basic** from 1950/51 to
  1958/59, 46 in 1960/61. Weeks worked fell from 46.5 (1950) to 46.1 (1960); holiday weeks lost
  rose from 3.07 to 3.56 (roughly two weeks' annual leave plus public holidays). Paid holidays
  of two weeks became common for manual workers; the 1947 London Transport agreement gave two
  weeks plus a day for each of six public holidays worked.
- **Days.** The five-day week became normal in engineering and much of manufacturing from 1947;
  coal mining from 1947. Buses remained on a **six-day** 44-hour week in 1947. Many offices
  already worked five long days plus a half-day Saturday; the five-day office week spread in the
  1950s–60s.
- **Sources**: Hansard 3 Jul 1947; Tribune 17 Jan 1947 ("40 Hours by Instalments"); Tribune 26
  Sep 1947 (railway settlement 48→44, 42 clerical); RCHS *Modern Transport Chronology* (26 Jun
  1947; 1962); *Commercial Motor* 4 Jul 1947 and 31 Jan 1947; *Commercial Motor* 30 May 1947;
  *BLS Historical Abstract* Tables 1, 8; Rubin (1995) table A7.1; BoE `A54`; BLS Bulletin 934.

### 1.9 1960–1975

- **Engineering.** The national engineering agreement reduced the week from **44 to 42 hours**
  from **March 1960**; a **41-hour** week from **December 1964**; the 1964 package deal reduced
  it to **40 hours from July 1965**. Male manual engineering workers worked **47.0 actual hours
  in 1960, 46.4 in 1965, 44.9 in 1970, 45.8 in 1974 and 44.8 in 1975**, with overtime of
  about 4.5–6 hours a week and basic hours around 40.
- **All manual workers.** Normal week **43.3 (1960), 42.1 (1962), 40.1 (1967), 39.9 (1975)**;
  actual hours **46.8 (1960), 45.1 (1962), 44.3 (1967)** (Hansard, 10 May 1968). The Bank's
  all-manual normal series is 43.3 (1960), 40.3 (1970) and 39.9 (1980); actual including net
  overtime 46.2 (1960) and 43.9 (1970).
- **Railways.** British Railways reduced the standard week for conciliation (traffic wages)
  grades to **42 hours in 1962**; basic hours were **39** by 1984. Claims for 40 hours were
  pressed from 1963. Office/clerical hours fell from 42 (1947) to about 38–40 in the 1960s
  (British Road Services supervisory staff moved to a **38-hour week in February 1967**);
  exact railway clerical dates after 1947 are not securely evidenced here.
- **Holidays.** Weeks lost to holidays rose from 3.6 (1960) to 4.2 (1970) and 4.5 (1972);
  paid annual leave of 3–4 weeks became common; the agreement returning to 39 hours in
  engineering (1979, effective November 1981) also provided for holidays rising to five weeks
  by the mid-1980s.
- **Sources**: *BLS Historical Abstract* Table 1 (fitters 42 in 1960, 41 in 1965, 40 in 1968) and
  Table 20 (index of normal hours, 1956 = 44.6h); Hansard 10 May 1968; RCHS chronology (1962);
  Rubin (1995) text and table A7.1; *Commercial Motor* 4 Nov 1966; BoE `A54`.

### 1.10 1975–2000

- **Manual hours.** Normal weekly hours were **39.9 (1975), 39.7 (1980)**, then **39** after
  the 1979 engineering agreement took effect in November 1981; engineering basic hours were
  39.8 (1980), 38.9 (1990) and 38.4 (1994). Actual engineering hours including overtime were
  **44.5 (1980), 45.4 (1990) and 43.8 (1994)**, with 4.7–6.5 hours' overtime.
- **Whole-economy averages.** Average actual weekly hours of all in employment fell from
  **34.9 (1975) to 34.3 (1980), 33.6 (1990) and 33.0 (1998)**; full-time actual hours fell from
  **39.4 (1980) to 38.8 (1990) and 37.9 (2000)**. The all-worker average is pulled down by the
  rising part-time share, much of it women; the Bank's part-time share series rises from 0.4% in
  1920 and 8.6% in 1960 to 13.9% in 1970.
- **Railways in the 1980s.** Despite a 39-hour basic week, a 1985 Hansard debate on low pay
  reported **average hours worked in the rail industry in 1984 at 51 hours a week**, a six-day
  week; British Rail's 1984 census showed 10,500 staff working over 60 hours in a week, 3,000
  over 70 and 700 over 80. A railman example worked 39 basic + 20 overtime = 59 hours. All
  British Rail manual workers had less than four weeks' annual leave. This is the clearest
  evidence that low basic pay can coexist with very long actual hours; the game should use
  normal hours for the basic wage and treat overtime as a separate pay element.
- **Statute: Working Time Regulations 1998** (SI 1998/1833, in force **1 October 1998**):
  average working time including overtime not to exceed **48 hours per seven days** over a
  17-week reference period, unless the worker agrees in writing to opt out; 11 consecutive hours'
  daily rest; 24 hours' weekly rest (or 48 in 14 days); a 20-minute rest break after six hours;
  8 hours' average night-work limit; **four weeks' paid annual leave** (initially three weeks,
  rising to four in November 1999). The 1998 Regulations initially excluded air, rail, road, sea
  and inland waterway transport; the **Working Time (Amendment) Regulations 2003** brought rail
  and other previously excluded sectors in from **1 August 2003** (with special derogations for
  rail operations, and "adequate rest" for mobile workers). Mobile road transport workers were
  covered separately by the **Road Transport (Working Time) Regulations 2005** (maximum 60 hours
  in a week and average 48 over a reference period, from 4 April 2005).
- **Continuity.** Before the 1998 Regulations there was no general statutory limit on the weekly
  hours of adult men; the protective Factory Acts had been confined to women, young persons and
  children, and most remaining limits were repealed in the 1980s–90s. The 1998 Regulations were
  therefore the first general working-time limit for adult workers in Great Britain.
- **Sources**: Rubin (1995) text and table A7.1; BoE `A54` columns `AV`, `AW`, `AC`, `BA`;
  Hansard 5 Mar 1985; Working Time Regulations 1998; House of Commons Library RP 98/82;
  Working Time (Amendment) Regulations 2003; Road Transport (Working Time) Regulations 2005;
  BIS Analysis Paper 5 (2014); House of Commons Library RP 96/106 annex 2; HSE guidance.

### 1.11 2000–2026

- **Whole-economy averages.** LFS average actual weekly hours of **full-time workers**: **37.9
  (2000), 37.2 (2008), 37.2 (2019), 36.6 (2024) and 36.5 (2025)**. All workers: **32.6 (2000)
  to 31.8 (2025)**; part-time workers average about **16.5 hours**. The 2020 pandemic low was
  28.9 hours (all workers); by 2022 the all-worker average was 31.8 and full-time 36.4. Men
  averaged **35.3** hours and women **27.9** in 2022 across all jobs; the gap is mainly the
  part-time share. Average weekly total paid hours in ASHE (all employee jobs) was **32.8 in
  April 2025**, with part-time jobs 28.0% of the total.
- **Occupation differences (ASHE 2026 provisional, full-time employees, total paid hours)**:
  all **mean 38.6 / median 37.5**; managers, directors and senior officials **38.6 / 37.5**
  (corporate managers 38.3 / 37.5; other managers 39.5 / 38.9); administrative and secretarial
  **37.7 / 37.3**; skilled trades **41.4 / 40.0**; transport and mobile machine drivers and
  operatives **45.4 / 43.7**; elementary occupations **40.7 / 39.8**. These are paid hours,
  including paid overtime but excluding unpaid overtime; the all-employee ASHE mean (including
  part-time) is 32.7.
- **Rail.** The ORR/IDR review (October 2022) reports that rail employees "largely work a
  **35-hour week**"; the typical TOC standard week is 35 hours, with some managerial and head
  office staff on **37 hours**; Network Rail staff are mostly on 35 hours (some bands 40).
  Shifts range from 7 hours to 8 hours 45 minutes by day, with nights and weekends commonly
  longer up to 12 hours, and Sunday working often treated as an overtime shift. ASLEF's January
  2026 guidance asks for a maximum of 44 rostered hours in any seven-day period and a maximum
  average of **35 rostered hours per week over 52 weeks**. London Underground full-time train
  operators are scheduled to work a **36-hour week** averaged over the rota (TfL FOI, 2022), and
  a 2025 agreement reduces average working hours from 38.5 to 34 hours per week through a
  four-day week on the Bakerloo line.
- **Buses.** DfT BUS07e (Accredited Official Statistics) gives median actual weekly hours for
  bus and coach drivers of **45.9 in 1997, 43.6 in 2005, 42.7 in 2010, 41.6 in 2014, and 40.0 in
  2025–26**; mean hours were **48.4 in 1997 and 39.2 in 2025**. The all-occupation mean in
  2025 was 32.8. The fall reflects both shorter scheduled hours and the shift from high-overtime
  schedules; bus drivers still work longer than the average employee.
- **Statutory leave and holidays.** The Working Time (Amendment) Regulations 2007 raised annual
  leave from four weeks to **5.6 weeks** in two stages: **4.8 weeks from 1 October 2007** and
  **5.6 weeks (28 days) from 1 April 2009**. In England and Wales there are **8 bank holidays**
  a year (New Year's Day, Good Friday, Easter Monday, Early May, Spring, Summer, Christmas,
  Boxing Day); bank holidays need not be given as paid leave and may be counted within the 5.6
  weeks. The 48-hour week remains subject to the individual opt-out; the average full-time
  worker's actual 36.5 hours is well below the statutory ceiling.
- **Sources**: ONS series YBUY and YBUV; ONS 22 Jan 2024 article; ASHE 2026 provisional Table
  2.9a; ASHE 2025 bulletin; ORR/IDR October 2022; TfL FOI and contract; ASLEF January 2026
  guidance; ASLEF District 8 November 2025; DfT BUS07e; Working Time (Amendment) Regulations
  2007; gov.uk holiday entitlement; House of Commons Library briefing SN06170; BoE `A54`.

### 1.12 2026–2050 (projection)

There is no measured evidence for hours after 2026. The recommended treatment in the game is to
hold the 2025 normal weekly hours constant to 2050, since no official series projects working
time half a century ahead. The only evidenced downward pressure is the four-day-week campaign
in rail: London Underground's 2025 agreement reduces its average from 38.5 to 34 hours and
ASLEF's policy is a 32-hour four-day week, but national rail contracts remain at 35 hours and
there is no economy-wide statutory change. Any trend beyond 2026 is a **Projection**, not a
measurement.

## 2. Statutory and customary limits: consolidated table

| Year | Statute or agreement | Coverage | Limit / effect | Source |
|---:|---|---|---|---|
| 1802 | Health and Morals of Apprentices Act | Parish apprentices in mills | 12-hour day; no night work (apprentices only) | UK Parliament / academic summaries |
| 1833 | Factory Act (3 & 4 Will. 4 c.103) | Textile mills, children and young persons | Under-18: 12h/day, 69h/wk, no night work; under-13 in mills 9h/day, 48h/wk; under-9 excluded | legislation.gov.uk |
| 1844 | Factory Act | Textile factories; women and young persons | 12h/day for women and young persons 13–18; children 8–13: 6.5h/day plus 3h school | UK Parliament; BLS Bulletin 80 |
| 1847 | Ten Hours Act (10 & 11 Vict. c.29) | Textile factories; women and young persons | 11h/day, 63h/wk from Jul 1847; 10h/day, 58h/wk from Jul 1848 | 1847 Act; BLS Bulletin 80 |
| 1850 | Factory Act (13 & 14 Vict. c.54) | Textile factories; women and young persons | 10.5h Mon–Fri + 7.5h Sat = 60h/wk; fixed 6am–6pm (7–7 winter); common meal times | 1850 Act; Hansard 3 May 1850 |
| 1867 | Factory Acts Extension and Workshops Regulation Acts | Non-textile factories and workshops | Extension of women/young-person limits | legislation summaries |
| 1874 | Factory Act (37 & 38 Vict. c.44) | Textile factories; women, young persons, children | 56.5h/wk (10h Mon–Fri + 6h Sat + 0.5h cleaning) | 1874 Act; Hansard 9 Jul 1874 |
| 1878 | Factory and Workshop Act (41 & 42 Vict. c.16) | Textile and non-textile factories/workshops | Textile 56.5h/wk; non-textile 60h/wk; women and young persons; children under 10 excluded | 1878 Act |
| 1901 | Factory and Workshop Act (1 Edw. 7 c.22) | Textile and non-textile factories/workshops | Textile 10h/day, 55.5h/wk; non-textile 10.5h/day, 60h/wk for women and young persons | 1901 Act; House of Commons Library RP 96/106 |
| 1908 | Coal Mines Regulation Act (8 Edw. 7 c.57) | Coal miners below ground | 8h/day including winding; up to 60 extra hours a year by extension | 1908 Act |
| 1919 | Coal Mines Act (9 & 10 Geo. 5 c.48) | Coal miners below ground | 7h/day from 16 Jul 1919 (later 8h in 1926, 7.5h in 1930) | 1919 Act; Hansard 30 May 1932 |
| 1919 | ILO Hours of Work (Industry) Convention (No. 1) | Industrial undertakings (international) | 8h/day and 48h/week; UK never ratified | ILO text; Hansard 15 Sep 2003 |
| 1919–20 | Collective agreements (rail, engineering, etc.) | Most organised British industry | 48h normal week; railway 48h (47h workshops); engineering 47h | Raynes ch. 21; Britannica 1922; BLS Table 1 |
| 1937 | Factories Act (1 Edw. 8 & 1 Geo. 6 c.67) | Factories, women and young persons | 9h/day, 48h/wk from 1 Jul 1938; 44h for under-16 from 1939; overtime max 100h/yr, 6h/wk | 1937 Act; Hansard 21 Jul 1939 |
| 1938 | Holidays with Pay Act (1 & 2 Geo. 6 c.70) | Trade-board, agricultural and road-haulage workers | Power to require up to 1 week's paid holiday; not universal | 1938 Act; Hansard 14 Jul 1938 |
| 1940 | Conditions of Employment and National Arbitration Order 1940 (No. 1305) | All industry | Compulsory arbitration; strikes/lock-outs restricted; no hours limit | Hansard 4 Feb 1943; Cornell Law Review |
| 1946–47 | Collective agreements | Engineering, coal, railways, buses, London Transport | Engineering 47→44h five-day week; railway wages grades 48→44h (clerical 42h); buses 44h in six days; coal five-day week | Tribune 17 Jan 1947; Tribune 26 Sep 1947; Commercial Motor 1947 |
| 1960–65 | Engineering agreements | Engineering | 42h (Mar 1960), 41h (Dec 1964), 40h (Jul 1965) | Rubin (1995) |
| 1962 | British Railways agreement | Railway conciliation grades | 42h week | RCHS chronology |
| 1979–81 | Engineering agreement | Engineering | 40→39h from Nov 1981; holidays to five weeks | Rubin (1995) |
| 1998 | Working Time Regulations 1998 (SI 1998/1833) | Great Britain workers (with exclusions) | 48h average week (17 weeks) subject to written opt-out; 11h daily rest; 24h weekly rest; 20-min break; 4 weeks' leave (3 weeks initially, 4 from Nov 1999) | SI 1998/1833; RP 98/82 |
| 2003 | Working Time (Amendment) Regulations 2003 | Rail and other previously excluded sectors | Extension of WTR to rail from 1 Aug 2003, with rail derogations | SI 2003/1684; HSE |
| 2005 | Road Transport (Working Time) Regulations 2005 | Mobile road transport workers | 60h max week, 48h average; breaks/night limits; from 4 Apr 2005 | SI 2005/639 |
| 2007–09 | Working Time (Amendment) Regulations 2007 | All workers | Leave 4→4.8 weeks (Oct 2007)→5.6 weeks (Apr 2009), max 28 days | SI 2007/2079; gov.uk |

## 3. Grade-specific evidence

### 3.1 General labourer (grade 4)

- **Victorian pattern.** The "12h × 6d = 72h" pattern is plausible for some general labourers
  before 1850 and in particular trades later (building labourers 60h in summer 1839; factory
  labourers often on the same 12-hour day as protected workers pre-1847), but it is **not the
  measured average**. The national normal manual week was 62.5h in 1860, 60.7 in 1870, 56.9 in
  1880 and 55.7 in 1900; actual full-time manual hours were 64.5, 62.7, 58.9 and 57.7. General
  labourers in engineering were on the same normal hours as fitters/labourers in the engineering
  table: 47h in 1920–38, 44h in 1950–55, 42h in 1960, 41h in 1965, 40h in 1968 (labourers'
  row, *BLS Historical Abstract* Table 1). Agricultural labourers: 58h basic in 1914, 50–51h in
  the 1920s–30s, 47h in 1950–58, 46h in 1960–61, 44h in 1966–67.
- **1919 8-hour day.** Adopted; standard **48 hours** (8h × 6 days or equivalent), actual about
  47–49 hours in the 1920s and 47–50 in the 1930s. The 8-hour day is strongly supported.
- **1940s–1960s.** Not 10h × 6d. Wartime and post-war actual hours 46–50; normal week 48 until
  1947 in most engineering/rail agreements, then 44 (1947–59), 42 (1960), 41 (1964–65), 40
  (1965 onward). Actual hours including overtime stayed around 44–47.
- **Modern.** Normal 37.5–40 hours, five days; full-time actual average 36.5 hours (LFS 2025);
  elementary occupations' paid hours average 40.7 for full-time men and women combined (ASHE
  2026). The 8h × 5d = 40h pattern is a good round general-manual figure.
- **Source basis**: BoE `A54` columns `R`, `X`, `AF`, `AJ`; *BLS Historical Abstract* Tables 1,
  3 and 8; Voth (2001); ONS LFS and ASHE.

### 3.2 Workshop and maintenance fitters (grade 12)

Measured normal weekly hours for fitters and turners in *British Labour Statistics: Historical
Abstract 1886–1968*, Table 1:

| Year | London | Manchester / Liverpool / Birmingham | Actual (other evidence) |
|---:|---:|---:|---|
| 1851–1871 | 58.5 | 57.5 (Manchester), 59 (Liverpool) | about 60–65 (ESTIMATE) |
| 1880 | 54 | 54 | about 57–59 (manual average) |
| 1890–1900 | 54 | 53 | about 57–58 (manual average) |
| 1906–1914 | 48 or 54 | 53 (48 in Birmingham 1910) | about 56–58 |
| 1920–1938 | 47 | 47 | 47.7 (1926), 49.1 (1929), 45.7 (1931), 50.3 (1938), 53.0 (1939) |
| 1945 | 47 | 47 | 54.1 (1943 total, 47.2 basic), 51.3 (1944), 49.3 (1945), 47.6 (1946) |
| 1950–1955 | 44 | 44 | 46.7 (1950), 48.8 (1955); overtime 2.5–4.8 |
| 1960 | 42 | 42 | 47.0; overtime 4.8 |
| 1965 | 41 | 41 | 46.4; overtime 5.3 |
| 1968 | 40 | 40 | 45.2; overtime 5.2 |
| 1980 | 39.8 | 39.8 | 44.5; overtime 4.7 |
| 1990 | 38.9 | 38.9 | 45.4; overtime 6.5 |
| 1994 | 38.4 | 38.4 | 43.8; overtime 5.4 |

Sources: *BLS Historical Abstract* Table 1; Hart (2001) for 1926–40 fitters; Rubin (1995),
appendix table A7.1 for 1943–94; Rubin's text for the agreements (1919: 47h; Nov 1946: 47→44h
and five-day week; Mar 1960: 44→42h; Dec 1964: 41h; Jul 1965: 40h; Nov 1981: 39h). Modern rail
engineering staff are contracted to about **35 hours** (ORR 2022); general engineering skilled
trades average **41.4 paid hours** for full-time employees in ASHE 2026 (including overtime).
The workshop grade therefore has a clear normal-hours path: 58.5 → 54 → 53/54 → 47 → 44 → 42
→ 41 → 40 → 39 → 35–39 modern. Confidence: **High** for normal hours 1851–1994; Medium for
modern rail 35h versus general engineering 37.5–39h.

### 3.3 Railway and transport operational staff

- **Pre-1919.** Long turns were normal. The 1894 return showed signalmen, guards and porters on
  nominal weeks of 65–77 hours before local reductions (signalmen 69→50, guards 72→60, porters
  77→65.5, shunters 65→56). The 1892 Select Committee recommended a **66-hour weekly / 12-hour
  daily** maximum for drivers, firemen and guards; the 1907 Board of Trade inquiry found a
  majority of **18,354 engine drivers at 60–62 hours**, with **3,689 over 66 hours**; 1 shift
  in 22 exceeded 13 hours in July 1906; Board of Trade norms by 1909 were 10 hours/day and 60
  hours/week for enginemen and goods guards (12-hour maximum), 10 hours for signalmen (8 at
  junctions) and 12 for porters. These were administrative, not statutory.
- **1919–1939.** Standard **48-hour week**, guaranteed from 1 February 1919; workshops 47 hours;
  daily hours could exceed 8 if the week did not exceed 48. Regular Sunday duty every second or
  third Sunday in some grades was outside the 48 hours and paid at time-and-a-half. Complaints of
  12–15 hour turns continued in Lancashire in 1920. Signalmen generally worked 8-hour turns
  after 1919; 12-hour single-manning continued in small boxes. Railway clerks: operating/station
  clerks 8h/day, 48h week after 1920; other clerks 48h.
- **Buses and coaches.** 48-hour normal week in 1928; 1930s spreadover duties of 70–75 hours on
  duty for 48 hours' pay; 1935 municipal agreement 48h over six days (46–53 variation); 1937
  London bus strike won 8h maximum permanent duty. The 1947 municipal agreement reduced the
  guaranteed week to **44h in six days**; London Transport traffic staff moved to 44h in July
  1947. Spreadovers remained a grievance (Glasgow men "in uniform for more than 98 hours" for a
  44-hour week, 1947).
- **1947–1980s.** Railway wages grades **44h from 1947** and **42h from 1962**; basic **39h by
  1984**. In 1984 rail industry average actual hours were **51h/week** on a six-day week, with
  10,500 staff over 60h, 3,000 over 70h and 700 over 80h in a week. National manual actual hours
  were 45.3 (1947), 46.1 (1952), 46.4 (1957), 45.1 (1962), 44.3 (1967). Bus crews remained on
  six-day rotas with spreadovers and Sunday work.
- **Modern.** Rail contracts are about **35 hours** (TOC standard 35, head office/managerial
  37, Network Rail 35 with some 40); TfL tube drivers 36h rota (35h contract) and a 2025
  agreement reducing average hours from 38.5 to 34 through a four-day week; ASLEF guidance
  max 44 rostered hours in 7 days and 35 average over 52 weeks; shifts 7–8h45 day, nights and
  weekends up to 12h, Sundays often overtime. Bus and coach drivers' median actual weekly hours
  were **40.0** in 2025–26 (mean 39.2), down from 45.9 (mean 48.4) in 1997. Confidence: **High**
  for 1919–1939 normal 48h and for modern contracted rail/bus; **Medium** for pre-1919 averages
  and for 1940s–80s actual rail hours.
- **Sources**: Board of Trade 1894 report; Hansard 22 Feb 1907, 15 Feb 1907, 2 Aug 1909;
  Phillips, *Civilian Specialists at War*, citing Cd. 6053; Raynes ch. 21; 1922 *Britannica*;
  Hansard 1 Jul 1921, 16 Feb 1920; McMahon (1993); Hansard 28 Jun 1934; *Commercial Motor* 20
  Dec 1935, 31 Jan 1947, 4 Jul 1947, 30 May 1947; Hayward (2016); RCHS chronology; Hansard 5
  Mar 1985; ORR 2022; TfL FOI 2022; ASLEF 2026; DfT BUS07e.

### 3.4 Station and office clerks (grade 14)

- **18th century.** Bank of England clerks: public hours 9am–5pm Monday–Saturday; about 7 hours
  actual after 1.5 hours' dinner; senior men about 7–7.5 hours; junior clerks 10–12 hours when
  evening ledger work was required. Six days. Salaried.
- **19th century to 1914.** Railway office clerks generally worked a **48-hour week**, sometimes
  with Saturday as a half-day, normally no Sundays. Operating/station clerks worked **10 hours
  a day**, often longer unpaid overtime, and alternate Sundays (an 11-hour-40-minute Sunday
  every other week in one 1911 example); 12 days' paid holiday (operating clerks) or a
  fortnight (Clearing House). Clerical hours were **not regulated by statute** (Hansard 1913).
  Post Office assistant clerks worked 42 hours (1908); civil service clerical staff 7 hours a
  day in London and 8 in the provinces with Saturday half-holiday (1926, temporary clerks
  42–44 hours). Salaried, monthly or annual.
- **1919–1947.** 8-hour day from 1 February 1919 (station clerks); 1 March 1920 agreement: 48
  hours over five long days plus a half-day for office clerks, **8h/day and 48h/week** for
  station clerks with a Sunday quota; continuous night clerks one day off in ten. Standard week
  still **48 hours in 1937**; reduced to **42 hours in 1947**. Overtime generally unpaid or paid
  by favour; Sunday duty paid at a premium after 1920.
- **1947–2000.** **42h** from 1947; about 38–40h in the 1960s (British Road Services supervisors
  38h from Feb 1967); **37.5–38h** standard by the 1970s–90s (ESTIMATE for the date of change).
  Salaried throughout.
- **Modern.** Rail office/ticket roles are typically **35–37h** contracted (ORR: TOC standard
  35h, managerial/head office 37h); ASHE 2026 full-time administrative and secretarial staff
  average **37.7 paid hours** (median 37.3). Salaried monthly. Confidence: **High** for 1870–
  1947 and modern; **Medium** for 1947–2000 intermediate dates.
- **Sources**: Murphy (2017); McMahon (1993), pp. 28–33; Hansard 4 Apr 1911, 14 Jul 1913, 3 Jul
  1908, 4 Feb 1926; 1922 *Britannica*; ORR 2022; ASHE 2026 Table 2.9a; *Commercial Motor* 4 Nov
  1966.

### 3.5 Foremen and supervisors (grade 17)

- **Status.** Two different groups sit in this grade:
  - **Works and traffic foremen** were normally **weekly-paid wages grades** with overtime. The
    1907 Board of Trade railway table gives railway foremen a rate of **33s 11d a week** and
    actual earnings **35s 9d** (a small overtime/earnings margin); the 1907 ASRS census gives
    foremen checkers 27s 7d. NES tables from 1975 to 1995 continued to publish "foremen and
    supervisors" as weekly earnings; a 1985 Hansard example is a British Rail chargeman
    (foreman) on a weekly wage. Works foremen followed the engineering manual-hours pattern
    (47h 1920–38, 44h 1950, 42h 1960, 41h 1965, 40h 1968).
  - **Office supervisors and section heads** were salaried; traffic supervisors were placed on
    a **48-hour week** in 1920; clerical supervisors moved to **42 hours in 1947** and to 38
    hours by 1967 (British Road Services supervisory staff, Feb 1967).
- **Hours.** 1920s–30s: 47–48h normal (works 47, traffic 48), actual 48–52 with overtime.
  1950s: 44h normal, actual 47–49. 1960s: 42h (1962), 41h (1965), 40h (1968); office
  supervisors 38h by 1967. Modern: ASHE 2026 full-time managers/directors average **38.6 paid
  hours** (median 37.5); rail supervisors are contracted to 35–37h (ORR), with overtime and
  unpaid extra. Confidence: **Medium**; the grade is genuinely mixed.
- **Implication.** For works foremen, derive the annual figure from the weekly rate × weeks
  worked (49 in the late 19th century, 47.6 in 1937, 46.5 in 1950, 46.1 in 1960); for office
  supervisors use the annual salary/12. In the game both are stored monthly.

### 3.6 Operational managers (grade 18)

- **Status.** Stationmasters, shedmasters, depot managers and harbour masters were **salaried**
  (annual) by the late 19th century: a small London, Brighton & South Coast stationmaster earned
  £84.50–£170 a year plus free uniform and housing in the 1870s–1910s; the 1905 North Eastern
  Railway had 62% of salaried staff below £100 and 95% below £200 (McMahon, citing 1915 White
  Paper). The 1911 Hansard debate on railway clerks noted that stationmasters were "on duty the
  whole year round, week-days and Sundays", could not leave the locality, and had annual leave
  only. No measured weekly hours exist; the job carried an expectation of unlimited availability
  rather than a fixed overtime rate.
- **Hours.** No direct measurement. A reasonable **ESTIMATE** is 48–55 hours a week pre-1945,
  44–48 in the 1950s–60s, 40–44 in the 1970s–90s and 37–40 contracted today. Modern evidence:
  ORR (2022) says TOC managerial and head office staff are commonly contracted to **37 hours**;
  ASHE 2026 full-time managers/directors average 38.6 paid hours; the ONS APS 2022 regression
  finds managers and directors work **2.81 hours more** than the reference male professional
  employee (constant 41.55 actual hours), implying about **44 hours** of actual weekly hours
  before compositional adjustment. Confidence: **Low** for historical hours, **Medium** for
  modern contract hours, **High** that the grade was salaried monthly/annual throughout.

### 3.7 Senior managers and company officers (grade 21)

- **Status.** Salaried annual officers: in 1879 a railway company secretary earned £500–£1,300,
  general manager £600–£700+, traffic manager £500–£1,200, goods manager £300–£800, accountant
  £300–£900, district manager £300+; British Railways Board members in 1963 were on £7,500–
  £12,000 (Chairman £24,000); TSRB reports 1978–80 set board ranges of £21,000–£32,750 (Chairman
  £40,000–£48,000). No overtime; pay is an annual salary, paid monthly. Working hours were not
  recorded and were not the basis of pay.
- **Hours.** Treat any hours figure as **ESTIMATE**: 50–55 hours a week in the 19th century,
  48–55 to 1945, 42–48 in the 1950s–80s, 37.5–42 today (ORR contract 37h for TOC head
  office/managerial; actual likely 42–48 with unpaid extra). Do not use hours to derive the
  monthly charge; keep annual/12. Confidence in the **salaried basis High**; in hours **Low**.

## 4. Monthly salaried or weekly/hourly paid?

The evidence distinguishes three payment bases:

1. **Salaried annual/monthly**: railway company officers and stationmasters (1879, 1905, 1920
   clerical scales, 1958 British Railways salaried bands); railway office clerks (annual scales
   £78–£108 in 1907; £90–£200 Clearing House); civil service clerks; bank clerks. Monthly or
   annual pay covered the whole year, including paid holidays; overtime was unpaid or
   discretionary. The railway negotiating machinery agreed in February 1935, described by the
   National Archives under the Railway Staff National Tribunal, covered "weekly paid traffic
   employees and **salaried staffs** within certain salary limits" — a formal distinction.
   The 1960 Guillebaud settlement gave salaried staff +10% and wages grades +8%.
2. **Weekly-paid wages grades**: general labourers, fitters and workshop staff, railway traffic
   grades, bus crews, dock labourers and works foremen. The weekly rate was for the normal week;
   overtime, Sunday and night premiums were added; holiday pay was absent or limited until the
   mid-20th century. Grade 17 works foremen and the 1907 railway foreman's weekly rate fall
   into this class historically.
3. **Hourly-paid**: some general labourers, dock casuals and building workers were paid hourly
   or daily, especially in casual or district-rate trades; their annual earnings depend on
   weeks and hours worked. The pakset can use weekly or hourly rates converted to an annual
   figure.

**Recommendation for headquarters staff.** Grades 14 (station/office clerks), the office/section
head part of grade 17, grade 18 (operational managers) and grade 21 (senior managers/company
officers) should **stay on annual/12 monthly**. They were salaried by the 19th century, their
hours were not a pay basis, and any hourly equivalent is a descriptive management figure, not
the payment mechanism. Hours should be used only to (a) show historical realism, (b) compute
shift-cover headcounts for buildings that must be manned across the 112-hour active week, and
(c) convert those grades that were actually weekly-paid (manual, workshop, transport operational
and works foremen) from weekly rates to annual figures. For a weekly-paid grade, annual =
weekly rate × weeks paid (not always 52; see the `AJ` series and the leave discussion).

## 5. The 16-hour active day, shift cover and conversion to game-month pay

- **The active day does not shorten or lengthen an employee's working day.** It defines the
  facility's operating day: 16 hours × 7 days = **112 post-hours per week** for a continuously
  manned post. A real employee's normal weekly hours are those in section 6.
- **FTE per continuously manned post** = 112 ÷ normal weekly hours:

| Normal week | Example era/grade | FTE for 112h post |
|---:|---|---:|
| 72h (12h × 6d) | Victorian upper-bound pattern | 1.56 |
| 66h (11h × 6d) | 18th-century nominal / pre-1850 | 1.70 |
| 60h (10h × 6d) | 1880–1900 average labourer | 1.87 |
| 54.7h | 1913 manual average | 2.05 |
| 48h (8h × 6d) | 1919–1946 general/railway | 2.33 |
| 44h (8h × 5.5d) | 1947–1960 | 2.55 |
| 42h | railway 1962, engineering 1960 | 2.67 |
| 40h (8h × 5d) | 1965–modern general manual/workshop | 2.80 |
| 38h | modern clerical | 2.95 |
| 37.5h | modern office/salaried | 2.99 |
| 35h | modern rail operational | 3.20 |

- **One game head is one person at the post for the whole game month**, per
  `New/ai/time-model.md`. The game month is 6.4 hours long but represents a calendar month, so
  the monthly salary is annual/12 and the wage is on the capital timescale. Neither the 16-hour
  active day nor the 6.4-hour month changes the annual salary; they change how many heads cover a
  post and how the monthly figure is scaled by the engine.
- **Conversion chain**:
  1. Establish the annual pay on the source's own basis: annual salary for salaried grades, or
     weekly rate × paid weeks (or hourly rate × annual normal hours) for wages grades. For the
     late 19th century manual grades, use about **49 paid/worked weeks** rather than 52, because
     1.3 weeks of holiday were unpaid and sickness was largely unpaid; using 52 overstates annual
     pay by about 6%.
  2. Hourly equivalent = annual pay ÷ (normal weekly hours × 52) if leave is paid, or ÷
     (normal weekly hours × weeks actually worked) if measuring pay per hour actually worked.
     State which is used; the difference is about 10–12% in the modern 5.6-week-leave era.
  3. Monthly game charge = annual pay ÷ 12. This equals hourly equivalent × monthly credited
     hours only when the monthly credited hours are annual hours ÷ 12; it does **not** equal
     hourly rate × 6.4. Do not multiply the hourly rate by the game's 6.4-hour month.
  4. Building staff: divide the establishment (people employed across the week) by the shift
     cover factor; the declared head is the number at work at one time, one person covering the
     post for the whole game month. The FTE table above is the divisor for a continuously manned
     post; for a post open fewer than 112 hours a week, use actual open hours ÷ normal weekly
     hours.

## 6. Recommended hours table

The tables below give, by grade category and era, the **recommended normal working pattern**
(hours/day, days/week, normal hours/week), **weeks worked per year**, **annual normal hours at
work** (normal weekly hours × weeks worked) and the **measured actual weekly hours** where one
exists. Use the normal week for the basic wage; use actual hours only to judge overtime or
workload. Where weeks are marked ESTIMATE after 1971, they assume 4–5 weeks' annual leave plus
about one week's sickness (46–47 weeks worked); for a modern salaried monthly calculation, use
52 paid weeks for the hourly equivalent.

### 6.1 General manual (grade 4)

| Era | h/day | d/wk | Normal h/wk | Weeks/yr worked | Annual normal h at work | Actual measured (weekly h, or annual h where stated) | Confidence | Source |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 1750–1830 | 11 | 6 | 66 nominal | 35–51 (208–306 days ÷ 6) | 2,288–3,366 (Voth bounds) | annual h: 2,576 (1760), 3,328 (1800), 3,356 (1830) | Medium | Voth 2001 |
| 1830–1870 (1860) | 10.5 | 6 | 62.5 | 49.0 | 3,063 | 64.5 | Medium–High | BoE A54 R, X, AJ |
| 1870–1900 (1880/1900) | 9.5 | 6 | 56.9 / 55.7 | 49.0 | 2,788 / 2,729 | 58.9 / 57.7 | High | BoE A54 |
| 1900–1914 (1913) | 9.2 | 6 | 54.9 | 48.8 | 2,679 | 56.9 | High | BoE A54 |
| 1914–1918 | 10 | 6 | 54.7 (pre-war normal) | 48.3 | 2,642 | 60–70 munitions (ESTIMATE); national average not measured | Medium | BoE; HMWC |
| 1919–1939 (1937) | 8 | 6 | 48.0 | 47.6 | 2,285 | 49.5 (1937); 47.4 (1938) | High | BoE A54; BLS |
| 1939–1945 | 9 | 6 | 48.0 (1945 normal) | 46.9 | 2,251 | ~50 average 1943; eng. 54.1 | Medium | BLS 934; Rubin |
| 1946–1960 (1950/60) | 8.5 | 5.5 | 44.6 / 43.3 | 46.5 / 46.1 | 2,074 / 1,996 | 46.1 / 46.8 | High | BoE; Hansard 1968 |
| 1960–1975 (1967/70) | 8 | 5 | 40.1 / 40.3 | 45.4 / 45.5 | 1,821 / 1,834 | 44.3 (1967), 44.1 (1970) | High | Hansard 1968; BoE |
| 1975–2000 (1980/81) | 7.8 | 5 | 39.7 → 39.0 | ~46 (ESTIMATE) | 1,826 / 1,794 | ~44.5 (engineering 1980; manual ESTIMATE) | Medium | BoE R; Rubin |
| 2000–2026 | 7.5–8 | 5 | 37.5–40.0 | 45.5 (ESTIMATE) | 1,706–1,820 | 36.5 all full-time (2025) | High | ONS LFS; ASHE |
| 2026–2050 | 7.5–8 | 5 | 37.5–40.0 | 45.5 | 1,706–1,820 | Projection | Projection | hold 2025 |

### 6.2 Workshop and maintenance fitters (grade 12)

| Era | h/day | d/wk | Normal h/wk | Weeks/yr worked | Annual normal h at work | Actual h/wk measured | Confidence | Source |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 1750–1830 | 11–12 | 6 | 66 nominal | 35–51 | 2,288–3,366 | general manual proxy | Low | Voth; ESTIMATE |
| 1830–1870 (1851–71) | 9.8 | 6 | 58.5 (London; 57.5–59 provinces) | 49.0 | 2,867 | 60–65 (ESTIMATE) | Medium | BLS Table 1 |
| 1870–1900 (1880–1900) | 9 | 6 | 54.0 | 49.0 | 2,646 | ~57–59 (manual avg) | High normal | BLS Table 1; BoE |
| 1900–1914 (1900–14) | 9 | 6 | 53–54 (London 48 or 54) | 48.8 | 2,588–2,636 | ~56–58 | High normal | BLS Table 1 |
| 1914–1918 | 9 | 6 | 54.7 (1914 normal) | 48.3 | 2,642 | 58–65 (ESTIMATE) | Medium | BoE; ~war |
| 1919–1939 (1920–38) | 8 | 6 | 47.0 | 47.6 | 2,237 | 47.7 (1926), 49.1 (1929), 45.7 (1931), 50.3 (1938) | High | BLS Table 1; Hart |
| 1939–1945 (1943–45) | 8.5–9 | 6 | 47.0–47.2 | 46.9 | 2,204 | 54.1 (1943), 51.3 (1944), 49.3 (1945) | High | Rubin A7.1 |
| 1946–1960 (1950/60) | 8 | 5.5 | 44.2 / 42.2 | 46.5 / 46.1 | 2,055 / 1,945 | 46.7 / 47.0; OT 2.5 / 4.8 | High | Rubin A7.1 |
| 1960–1975 (1965/70) | 8 | 5 | 41.1 / 40.0 | 45.4 / 45.5 | 1,866 / 1,820 | 46.4 / 44.9; OT 5.3 / 4.9 | High | Rubin A7.1 |
| 1975–2000 (1980/90/94) | 7.8 | 5 | 39.8 / 38.9 / 38.4 | ~46 (ESTIMATE) | 1,831 / 1,789 / 1,766 | 44.5 / 45.4 / 43.8 | High | Rubin A7.1 |
| 2000–2026 | 7.5 | 5 | 35.0 rail engineering; 37.5–39 general | 45.5 | 1,593 / 1,706–1,775 | 41.4 paid (skilled trades, ASHE) | Medium–High | ORR 2022; ASHE |
| 2026–2050 | 7.5 | 5 | 35.0–39.0 | 45.5 | same as 2026 | Projection | Projection | hold 2025 |

### 6.3 Railway and transport operational staff

| Era | h/day | d/wk | Normal h/wk | Weeks/yr worked | Annual normal h at work | Actual h/wk measured | Confidence | Source |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 1750–1830 | 11–12 | 6 | 66–72 nominal | 35–51 | 2,300–3,500 | irregular | Low | Voth proxy; ESTIMATE |
| 1830–1870 | 10.5–12 | 6 | 66–72 | 49.0 | 3,234–3,528 | 65–70 (ESTIMATE) | Low–Medium | late-Victorian data backcast |
| 1870–1900 (1894/1907) | 10.5 | 6 | 60–66 (signals 69→50, guards 72→60, porters 77→65.5) | 49.0 | 2,940–3,234 | ~65 | Medium–High | BoT 1894; Cd. 6053 |
| 1900–1914 (1907) | 10 | 6 | 60–62 drivers; 50–60 signalmen | 48.8 | 2,928–3,026 | 60–62 (majority drivers) | High | Cd. 6053; Hansard 1909 |
| 1914–1918 | 10–12 | 6–7 | 60–66 nominal | 48.3 | 2,900–3,190 | 70–121 weekly extremes | Medium | Raynes ch. 19 |
| 1919–1939 | 8 | 6 | 48.0 (workshops 47.0) | 47.6 | 2,285 | 48–51 incl. Sunday/overtime | High | Raynes ch. 21; Britannica |
| 1939–1945 | 9 | 6 | 48.0 + overtime | 46.9 | 2,251 | 50–55 (ESTIMATE) | Medium | BoE; BLS 934 |
| 1946–1960 (1947/50) | 8.5 | 5.5–6 | 44.0 | 46.5 | 2,046 | 46–48 incl. overtime | High normal | Tribune 1947; Commercial Motor |
| 1960–1975 (1962/67) | 8 | 5–6 | 42.0 (1962) → 40.0 | 45.4 | 1,907 / 1,816 | 44–45 (national manual actual) | High normal | RCHS; Hansard 1968 |
| 1975–2000 (1984) | 7.8 | 5 | 39.0 | ~46 (ESTIMATE) | 1,794 | 51.0 rail average (1984) | High | Hansard 5 Mar 1985 |
| 2000–2026 | 7 (rail); 8 (bus) | 4–5 rail; 5–6 bus | 35.0 rail; 40.0 bus median actual | 45.5 | 1,593 rail; 1,820 bus | 35 rail; 40 bus | High | ORR 2022; ASLEF; DfT BUS07e |
| 2026–2050 | 7–8 | 4–5 / 5–6 | 34–35 rail; 40 bus | 45.5 | same | Projection | Projection | hold 2025 |

*Note.* For 1750–1870 the figures are backcasts from late-Victorian railway evidence and the
general manual series; they are weaker than the post-1890 data. For rail in 1919–39 the 48-hour
week excludes regular Sunday duty in grades rostered every second or third Sunday.

### 6.4 Clerical (grade 14, station and office staff)

| Era | h/day | d/wk | Normal h/wk | Weeks/yr worked | Annual normal h at work | Actual h/wk measured | Confidence | Source |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 1750–1830 | 7 | 6 | 42 | 49–52 | 2,058–2,184 | 7–7.5; juniors 10–12 | Medium | Murphy 2017 (Bank of England) |
| 1830–1870 | 8 | 6 | 48 office; 60 station | 49 | 2,352 / 2,940 | station clerks 60 + alternate Sundays | Medium | McMahon (pre-1914 backcast) |
| 1870–1900 | 8; 10 station | 6 | 48 office; 60 station | 49 | 2,352 / 2,940 | station + alternate Sundays | Medium–High | McMahon (1993) |
| 1900–1914 | 8; 10 station | 6 | 48 office; 60 station | 48.8 | 2,342 / 2,928 | no statutory limit; no half-holiday for passenger clerks | Medium–High | McMahon; Hansard 1913 |
| 1914–1918 | 8 | 6 | 48 | 48.3 | 2,318 | 48 | Medium | McMahon |
| 1919–1939 | 8 | 5.5 | 48.0 | 47.6 | 2,285 | 48; night clerks 1 day off in 10 | High | McMahon; 1920 agreement |
| 1939–1945 | 8 | 5.5 | 48.0 | 46.9 | 2,251 | 48 + overtime | Medium | McMahon |
| 1946–1960 (1947) | 8 | 5 | 42.0 | 46.5 | 1,953 | 42 + unpaid overtime | High | McMahon; Tribune 1947 |
| 1960–1975 | 7.5–8 | 5 | 40 → 38 (supervisors 38 in 1967) | 45.4 | 1,816 / 1,725 | ESTIMATE | Medium | Commercial Motor 1966; ESTIMATE |
| 1975–2000 | 7.5 | 5 | 38.0–39.0 | ~46 (ESTIMATE) | 1,748–1,794 | ESTIMATE | Medium | NES/BoE; ESTIMATE |
| 2000–2026 | 7.5 | 5 | 37.5–38.0 (rail office 35–37) | 45.5 | 1,706–1,729 | 37.7 paid (ASHE admin) | High | ASHE 2026; ORR 2022 |
| 2026–2050 | 7.5 | 5 | 37.5 | 45.5 | 1,706 | Projection | Projection | hold 2025 |

### 6.5 Foremen and supervisors (grade 17)

| Era | h/day | d/wk | Normal h/wk | Weeks/yr worked | Annual normal h at work | Actual h/wk measured | Confidence | Source |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 1750–1830 | 10 | 6 | 60 (ESTIMATE) | 45–51 | ~2,700–3,060 | not measured | Low | ESTIMATE |
| 1830–1870 | 10.5 | 6 | 58.5–63 | 49 | 2,867–3,087 | works foremen same as workforce | Medium–Low | BLS Table 1; ESTIMATE |
| 1870–1900 | 9–10 | 6 | 54.0 | 49 | 2,646 | 1907 foreman: 33s 11d rate, 35s 9d earnings | Medium | BLS Table 1; Cd. 6053 |
| 1900–1914 | 9 | 6 | 54.0 | 48.8 | 2,635 | weekly paid, small overtime margin | Medium | Cd. 6053 |
| 1914–1918 | 9 | 6 | 54.0 | 48.3 | 2,608 | not measured | Medium–Low | ESTIMATE |
| 1919–1939 | 8 | 6 | 48.0 traffic; 47.0 works | 47.6 | 2,285 / 2,237 | 48–52 | Medium–High | 1920 agreement; BLS Table 1 |
| 1939–1945 | 8.5 | 6 | 48.0 / 47.0 | 46.9 | 2,251 / 2,204 | 50–55 | Medium | ESTIMATE |
| 1946–1960 | 8 | 5.5 | 44.0 (office supervisors 42.0) | 46.5 | 2,046 / 1,953 | 46–49 | High | engineering/rail agreements |
| 1960–1975 | 8 | 5 | 42.0 (1962) → 38.0 (1967 office) | 45.4 | 1,907 / 1,725 | 42–46 | Medium | RCHS; Commercial Motor |
| 1975–2000 | 7.5 | 5 | 38.0–39.0 | ~46 | 1,748–1,794 | ~40–44 incl. overtime (ESTIMATE) | Medium | NES weekly-paid foremen; ESTIMATE |
| 2000–2026 | 7.5 | 5 | 37.5–38.6 (rail supervisors 35–37) | 45.5 | 1,706–1,756 | 38.6 paid full-time managers | Medium–High | ASHE 2026; ORR 2022 |
| 2026–2050 | 7.5 | 5 | 37.5–38.6 | 45.5 | same | Projection | Projection | hold 2025 |

### 6.6 Operational managers (grade 18)

| Era | h/day | d/wk | Normal h/wk | Weeks/yr worked | Annual normal h at work | Actual h/wk measured | Confidence | Source |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 1750–1830 | not measured | — | 55 (ESTIMATE) | 49–52 | — | salaried | Low | ESTIMATE |
| 1830–1914 | not measured | — | 50–55 (ESTIMATE) | 49–52 | — | salaried; on duty year-round | Low | McMahon; Hansard 1911 |
| 1919–1939 | not measured | — | 48–55 (ESTIMATE) | 48–52 | — | salaried | Low | ESTIMATE |
| 1946–1960 | not measured | — | 44–48 (ESTIMATE) | 46–48 | — | salaried | Low | ESTIMATE |
| 1960–1975 | — | — | 42–44 (ESTIMATE) | — | — | salaried | Low | ESTIMATE |
| 1975–2000 | — | — | 40–44 (ESTIMATE) | — | — | salaried | Low | ESTIMATE |
| 2000–2026 | 7.5 | 5 | 37.0 contract (rail) | 45.5 | 1,684 contract | paid 38.6 (managers); actual ~42–44 (APS model) | Medium | ORR 2022; ASHE 2026; ONS APS 2022 |
| 2026–2050 | 7.5 | 5 | 37.0 | 45.5 | 1,684 | Projection | Projection | hold 2025 |

### 6.7 Senior managers and company officers (grade 21)

| Era | h/day | d/wk | Normal h/wk | Weeks/yr worked | Actual h/wk measured | Confidence | Source |
|---|---:|---:|---:|---:|---:|---|---|
| 1750–1914 | not measured | — | 55 (ESTIMATE) | 49–52 | salaried, unrecorded | Low | salaries only; ESTIMATE |
| 1914–1945 | not measured | — | 50–55 (ESTIMATE) | 48–52 | salaried, unrecorded | Low | ESTIMATE |
| 1946–1975 | not measured | — | 44–48 (ESTIMATE) | 46–48 | salaried, unrecorded | Low | ESTIMATE |
| 1975–2000 | not measured | — | 42–48 (ESTIMATE) | 46–48 | salaried, unrecorded | Low | ESTIMATE |
| 2000–2026 | 7.5 | 5 | 37.0–37.5 contract (rail head office) | 45.5 | actual likely 42–48 (ESTIMATE) | Low–Medium | ORR 2022; ASHE managers |
| 2026–2050 | 7.5 | 5 | 37.5 | 45.5 | Projection | Projection | hold 2025 |

### 6.8 Summary matrix: recommended normal weekly hours

| Era | General manual | Workshop | Rail/transport operational | Clerical | Managerial |
|---|---:|---:|---:|---:|---:|
| 1750–1830 | 66 nominal (11×6) | 66 nominal | 66–72 nominal | 42 (7×6) | unmeasured; 55 nominal |
| 1830–1870 | 62.5 (1860) | 58.5 | 66–72 | 48 office; 60 station | 50–55 |
| 1870–1900 | 56.9 → 55.7 | 54 | 60–66 | 48 office; 60 station | 50–55 |
| 1900–1914 | 54.9 | 53–54 | 60–62 drivers | 48 office; 60 station | 50–55 |
| 1914–1918 | 54.7 normal; actual higher | 54.7 normal; actual higher | 60–66 nominal; long turns | 48 | unmeasured |
| 1919–1939 | 48 | 47 | 48 (workshops 47) | 48 | 48–55 |
| 1939–1945 | 48 normal; actual ~50+ | 47 normal; actual 49–54 | 48 + overtime | 48 | unmeasured |
| 1946–1960 | 44.6 → 43.3 | 44.2 → 42.2 | 44 | 42 | 44–48 |
| 1960–1975 | 40.1 (1967) → 39.9 | 42 → 40 | 42 → 40 | 42 → 38–40 | 42–44 |
| 1975–2000 | 39.7 → 39.0 | 39.8 → 38.4 | 39 basic (actual 51 in rail 1984) | 38–39 | 40–44 |
| 2000–2026 | 37.5–40 | 35 rail; 37.5–39 general | 35 rail; 40 bus | 37.5–38 | 37–38.6 contract |
| 2026–2050 | 37.5–40 | 35–39 | 34–35 rail; 40 bus | 37.5 | 37.5 |

## 7. Assessment of the proposed fallback

**Proposal**: Victorian 12h/day 6 days/week; 1920–1950 "maybe" 10h/day 6 days/week; modern
8h/day 5 days/week.

1. **Victorian 12h × 6d = 72h: partially supported, not the average.** It is a fair description
   of the *upper end* of Victorian working time: before 1850 many adult men in factories, some
   labourers and many shop assistants worked 12 hours or more, six days a week; the 1833 Act
   itself permitted 12h/day/69h for under-18s. But for 1850–1900 the measured average was
   **62.5h (1860), 60.7 (1870), 56.9 (1880), 55.7 (1900) normal**, and **64.5–57.7 actual**.
   Engineering fitters were on 58.5h in 1851–71 and 54h from 1872–80; railway drivers averaged
   60–62h in 1907; a general labourer was more likely to work 10h–10.5h × 6 in 1880 than 12h × 6.
   **Verdict**: use 12h × 6d only for the pre-1850 upper bound or as a stress case; use 60–63h for
   the mid-Victorian average and 56–58h for late Victorian. A blanket 72h for all Victorian
   manual grades would overstate the wage cost and understate the historical fall in hours.

2. **1920–1950 10h × 6d = 60h: contradicted.** The normal week was **48h** (8h × 6d, or 5.5
   days) from 1919 to 1946, then **44h** (1947 onward); actual full-time manual hours were
   46.7–49.5 across 1924–38 and 45.2–47.2 across 1945–50. Sixty hours appears in the evidence
   only as (a) pre-1919/early-1920s long railway running turns, (b) 1930s bus spreadover duties
   where men were *on duty* 70–75h for 48h pay, and (c) wartime munitions. Even in those cases
   the *paid normal week* was 48 or 44. **Verdict**: replace the fallback with 48h (8h × 6d) for
   1919–1946 and 44h (8.5–9h × 5–5.5d) for 1947–1960s. For rail operational staff, model the
   actual long turns/spreadovers as overtime or as a separate on-duty premium, not as a 60-hour
   basic week.

3. **Modern 8h × 5d = 40h: broadly supported.** Full-time paid hours average **38.6** and
   actual hours **36.5**; general manual and workshop normal weeks are **37.5–40**; statutory
   leave is **5.6 weeks**; there are 8 bank holidays in England and Wales, which an employer
   may count within the 5.6 weeks; the statutory maximum is 48h averaged over 17 weeks with an
   opt-out. Two corrections: rail operational staff are on
   about **35h** contracts (34h on London Underground from 2025) and office/clerical staff on
   **37–38h**. **Verdict**: use 8h × 5d = 40h as the general modern round figure, 37.5h for
   clerical/office, 35h for rail operational, and 40h median for bus drivers; record the 48h
   statutory ceiling and 5.6 weeks' paid leave separately.

## 8. Gaps and confidence notes

- **1750–1830 non-agricultural hours**: Voth's court-record estimates are the best quantitative
  evidence, but they cover only London and the North and are for males; they do not give
  occupation-specific transport, clerical or workshop hours. Any pre-1830 transport or workshop
  row is an ESTIMATE from the general series.
- **Railway hours 1830–1890**: there is no continuous measured series before the 1894 Board of
  Trade return; early railway hours are backcast from late-Victorian evidence (medium-low
  confidence). The 1907 report is the first comprehensive grade-level measurement.
- **Railway actual hours 1919–1980**: normal hours are well measured (48h, 44h, 42h, 39h), but
  actual hours including overtime and Sunday duty are fragmentary. The 1984 rail average of 51h
  is a Hansard figure, not an official series; treat it as a high-overtime case.
- **Managerial hours**: annual salaries are well measured; hours were not recorded and were not
  the basis of pay. The figures in sections 6.6–6.7 are ESTIMATES. The evidence strongly
  supports keeping these grades salaried monthly, not introducing an hours-based pay formula.
- **Clerical hours 1947–2000**: the 42h (1947) and 38h (1967 supervisory) points are measured,
  but the exact date of the general railway clerical move to 38h is not proven here; the
  intermediate path is an ESTIMATE.
- **Weeks per year after 1971**: the Bank of England `AJ` series stops in 1971. The 46–47 week
  estimates for 1975–2000 and 45.5 for 2000–2026 are ESTIMATES based on 4–5.6 weeks' leave plus
  sickness; they are not an official series.
- **2026–2050**: no measured data; all values are projections held at 2025 levels.
- **BoE pre-1856 and ONS caveat**: the Bank's pre-1856 estimates are described in its own sheet
  as "highly tentative"; ONS notes that historic estimates lack National Statistics status. The
  post-1971 series are official LFS/ASHE statistics.

## 9. Sources

1. Bank of England, *A millennium of macroeconomic data for the UK*, version 3.1, worksheet
   `A54. Hours worked 1260–2016`, https://www.bankofengland.co.uk/statistics/research-datasets
   (file: https://www.bankofengland.co.uk/-/media/boe/files/statistics/research-datasets/a-millennium-of-macroeconomic-data-for-the-uk.xlsx).
   Columns used: `R`, `U`, `V`, `X`, `AB`, `AE`, `AF`, `AG`, `AJ`, `AK`, `AV`, `AW`, `AY`, `BA`.
2. H.-J. Voth, "The Longest Years: New Estimates of Labor Input in England, 1760–1830", *Journal
   of Economic History* 61(4) (2001), 1065–1082,
   https://www.cambridge.org/core/journals/journal-of-economic-history/article/abs/longest-years-new-estimates-of-labor-input-in-england-17601830/07A376401075C23207E08639F9EA7120
   and PDF https://www.crei.cat/wp-content/uploads/users/pages/voth_longestyears.pdf;
   "Time and Work in Eighteenth-Century London", *Journal of Economic History* 58(1) (1998),
   https://doi.org/10.1017/s0022050700019872;
   working-paper version with the 11-hour-day and 208/306-day calculations:
   https://www.nuffield.ox.ac.uk/economics/history/paper21/21voth.pdf.
3. A. L. Murphy, "Clock-Watching: Work and Working Time at the Late Eighteenth-Century Bank of
   England", *Past & Present* 236 (2017), 99–132, https://academic.oup.com/past/article/236/1/99/3828533;
   CEPR summary https://cepr.org/voxeu/columns/time-and-work-bank-england.
4. Great Britain, Department of Employment and Productivity, *British Labour Statistics:
   Historical Abstract 1886–1968* (HMSO, 1971), PDF
   https://escoe-website.s3.amazonaws.com/wp-content/uploads/2019/06/19120215/British-Labour-Statistics-Historical-Abstract-1886-1968.pdf.
   Tables 1 (engineering fitters/labourers), 2–3 (building bricklayers/labourers), 8
   (agriculture), 20 (normal weekly hours 1920–68).
5. Board of Trade, *Earnings and Hours Enquiry*, vol. VII, *Railway Service in 1907* (Cd. 6053,
   PP 1912–13 CVIII), pp. 188–9, as cited in C. Phillips, *Civilian Specialists at War: Britain's
   Transport Experts and the First World War*, footnote 74,
   https://uolpress.co.uk/wp-content/uploads/wpallimport/files/pdfs/9781909646926.pdf.
6. Board of Trade, *Second Annual Report on Changes in Rates of Wages and Hours of Labour in the
   United Kingdom* (1894, with preliminary figures for 1895), railway section,
   https://archive.org/stream/wagesandhoursla00tradgoog/wagesandhoursla00tradgoog_djvu.txt.
7. Hansard, House of Commons, 22 February 1907, "Hours of Railway Servants",
   https://api.parliament.uk/historic-hansard/commons/1907/feb/22/hours-of-railway-servants.
8. Hansard, House of Commons, 15 February 1907, "Railway Servants' Hours of Working",
   https://api.parliament.uk/historic-hansard/commons/1907/feb/15/railway-servants-hours-of-working.
9. Hansard, House of Commons, 2 August 1909, "Board of Trade",
   https://api.parliament.uk/historic-hansard/commons/1909/aug/02/board-of-trade.
10. P. Anderson, "'Tall and lithe': The wage-height premium in the Victorian and Edwardian
    British railway industry", *Explorations in Economic History* (2017),
    https://doi.org/10.1016/j.eeh.2017.12.001.
11. A. McMahon, *The Railway Clerks' Association, 1919–1939* (Open University PhD, 1993),
    https://oro.open.ac.uk/65921/1/C347624.pdf.
12. Hansard, House of Commons, 4 April 1911, "Railway Clerks' Weekly Rest Bill",
    https://api.parliament.uk/historic-hansard/commons/1911/apr/04/railway-clerks-weekly-rest-bill.
13. Hansard, House of Commons, 14 July 1913, "Railway Clerks (Weekly Half-Holiday)",
    https://api.parliament.uk/historic-hansard/commons/1913/jul/14/railway-clerks-weekly-half-holiday.
14. Hansard, House of Commons, 3 July 1908, "Post Office Clerks—Hours of Attendance",
    https://api.parliament.uk/historic-hansard/commons/1908/jul/03/post-office-clerks-hours-of-attendance.
15. Hansard, House of Commons, 4 February 1926, "Working Hours",
    https://hansard.parliament.uk/commons/1926-02-04/debates/c9512aaf-aa6c-460f-968a-b64dd80fba7f/WorkingHours.
16. Factory Act 1833, https://www.legislation.gov.uk/ukpga/Will4/3-4/103/pdfs/ukpga_18330103_en.pdf;
    1847 Act https://openlegislation.uk/an-act-to-limit-the-hours-of-labour-of-young-persons-and-females-in-factories;
    1850 Act https://files.openlegislation.uk/ukpga/Vict/13-14/54/pdfs/ukpga_18500054_en.pdf;
    1874 Act https://www.legislation.gov.uk/ukpga/Vict/37-38/44;
    1878 Act https://www.legislation.gov.uk/ukpga/Vict/41-42/16/pdfs/ukpga_18780016_en.pdf;
    1901 Act https://ia600300.us.archive.org/5/items/b22416365/b22416365.pdf;
    1937 Act https://www.legislation.gov.uk/ukpga/Edw8and1Geo6/1/67/part/VI/enacted.
17. UK Parliament, "Later factory legislation",
    https://www.parliament.uk/about/living-heritage/transformingsociety/livinglearning/19thcentury/overview/laterfactoryleg/;
    Hansard 3 May 1850 https://api.parliament.uk/historic-hansard/commons/1850/may/03/the-factory-question;
    Hansard 9 July 1874 https://api.parliament.uk/historic-hansard/lords/1874/jul/09/second-reading;
    Hansard 21 July 1939 https://hansard.parliament.uk/commons/1939-07-21/debates/8885fa90-a288-4b78-971e-721bfa0e6755/ClassIii.
18. House of Commons Library, *Working Time Directive* (Research Paper 96/106, 19 November
    1996), annex 2,
    https://researchbriefings.files.parliament.uk/documents/RP96-106/RP96-106.pdf;
    *Working Time Regulations SI 1998 No 1833* (Research Paper 98/82, 10 August 1998),
    https://researchbriefings.files.parliament.uk/documents/RP98-82/RP98-82.pdf.
19. Coal Mines Regulation Act 1908, https://www.legislation.gov.uk/ukpga/Edw7/8/57;
    Coal Mines Act 1919 https://www.legislation.gov.uk/ukpga/Geo5/9-10/48/pdfs/ukpga_19190048_en.pdf;
    Hansard 30 May 1932 https://api.parliament.uk/historic-hansard/commons/1932/may/30/coal-mines-bill.
20. International Labour Organisation, *Hours of Work (Industry) Convention, 1919 (No. 1)*,
    https://treaties.un.org/doc/Publication/UNTS/Volume%2038/volume-38-I-584-English.pdf;
    ILO, "Convention No 1: A landmark for Workers' Rights" (13 November 2019),
    https://www.ilo.org/resource/article/convention-no-1-landmark-workers%E2%80%99-rights.
21. Hansard, House of Commons, 1 July 1921, "International Labour Conference",
    https://hansard.parliament.uk/Commons/1921-07-01/debates/697764b9-4368-4a96-8d70-6b9d08832041/INTERNATIONALLABOURCONFERENCE;
    Hansard 15 September 2003, written answers, "International Labour Organisations",
    https://api.parliament.uk/historic-hansard/written-answers/2003/sep/15/international-labour-organisations.
22. J. R. Raynes, *Engines and Men: The History of the Associated Society of Locomotive
    Engineers and Firemen* (1921), ch. 19 and ch. 21,
    https://en.wikisource.org/wiki/Engines_and_Men/Chapter_19 and
    https://en.wikisource.org/wiki/Engines_and_Men/Chapter_21.
23. *1922 Encyclopædia Britannica*, "Hours of Labour",
    https://en.wikisource.org/wiki/1922_Encyclop%C3%A6dia_Britannica/Hours_of_Labour.
24. Hansard, House of Commons, 16 February 1920, "Locomotive Men and Goods Guards",
    https://api.parliament.uk/historic-hansard/commons/1920/feb/16/locomotive-men-and-goods-guards;
    Hansard 28 February 1927, "Washington Hours Convention",
    https://api.parliament.uk/historic-hansard/commons/1927/feb/28/washington-hours-convention.
25. R. A. Hart, "Hours and wages in the Depression: British engineering, 1926–1938",
    *Explorations in Economic History* (2001),
    https://dspace.stir.ac.uk/bitstream/1893/329/1/EEH%202001.pdf.
26. M. Rubin, *The economic effects of shorter working hours: the 1989/91 union campaign in the
    British engineering industry* (PhD, LSE, 1995),
    https://researchonline.lse.ac.uk/id/eprint/132408/1/U079926.pdf.
27. Hansard, House of Commons, 3 November 1937, "Hours of Labour",
    https://api.parliament.uk/historic-hansard/commons/1937/nov/03/hours-of-labour.
28. S. Webb and B. Webb, *The History of Trade Unionism* (1920), ch. 6 (Nine Hours Movement),
    https://en.wikisource.org/wiki/The_History_of_Trade_Unionism/Chapter_6.
29. Tribune, "40 Hours by Instalments", 17 January 1947,
    https://tribunemag.co.uk/1947/01/40-hours-by-instalments;
    Tribune, "Railway Problems", 26 September 1947, https://tribunemag.co.uk/1947/09/railway-problems.
30. Hansard, House of Commons, 3 July 1947, "Productivity of Labour",
    https://api.parliament.uk/historic-hansard/commons/1947/jul/03/productivity-of-labour;
    Hansard 10 May 1968, "Working Hours",
    https://api.parliament.uk/historic-hansard/written-answers/1968/may/10/working-hours.
31. US Bureau of Labor Statistics, *Wage Trends and Wage Policies: Various Foreign Countries*,
    Bulletin No. 934 (1948),
    https://fraser.stlouisfed.org/files/docs/publications/bls/bls_0934_1948.pdf.
32. *Commercial Motor*, "National Agreement for Municipal Bus Workers", 20 December 1935,
    https://archive.commercialmotor.com/article/20th-december-1935/48/national--agreement-for-municipal-bus-workers;
    "Improved Conditions for Municipal Workers", 31 January 1947,
    https://archive.commercialmotor.com/article/31st-january-1947/46/improved-conditions-for;
    "Reduced Week for L.P.T.B. Men", 4 July 1947,
    https://archive.commercialmotor.com/article/4th-july-1947/29/reduced-week-for-lptb-men;
    "In Uniform for 98 Hours?", 30 May 1947,
    https://archive.commercialmotor.com/article/30th-may-1947/30/in-uniform-for-98-hours-t-he-44-hr-week-for-munici;
    "BRS supervisory award deferred", 4 November 1966,
    https://archive.commercialmotor.com/article/4th-november-1966/36/brs-supervisory-award-deferred.
33. Hansard, House of Commons, 5 December 1928, "Motor Drivers (Working Hours)",
    https://api.parliament.uk/historic-hansard/commons/1928/dec/05/motor-drivers-working-hours;
    Hansard 28 June 1934, "New Clause.—(Amendment of s. 19 of principal Act.)",
    https://api.parliament.uk/historic-hansard/commons/1934/jun/28/new-clause-amendment-of-s-19-of;
    Hansard 5 March 1985, "Low Pay (Railway Industry)",
    https://api.parliament.uk/historic-hansard/commons/1985/mar/05/low-pay-railway-industry.
34. R. Hayward, "Busman's stomach and the embodiment of modernity", *Contemporary British
    History* 31(1) (2016), 1–23, https://pmc.ncbi.nlm.nih.gov/articles/PMC5293004/.
35. Railway & Canal Historical Society, *Modern Transport Chronology 1945–2023*,
    https://rchs.org.uk/wp-content/uploads/2022/01/Modern-Transport-Chronology-1945-2023_compressed.pdf.
36. J. Pencavel, "The Productivity of Working Hours", *Economic Journal* (2014),
    https://doi.org/10.1111/ecoj.12166.
37. Hansard, House of Commons, 16 May 1916, "Employment of Women",
    https://api.parliament.uk/historic-hansard/commons/1916/may/16/employment-of-women;
    Hansard 5 July 1916, "Women Workers (Hours of Work)",
    https://api.parliament.uk/historic-hansard/commons/1916/jul/05/women-workers-hours-of-work;
    Hansard 30 March 1916, "Munition Workers Hours",
    https://api.parliament.uk/historic-hansard/lords/1916/mar/30/munition-workers-hours;
    Hansard 5 December 1917, "Health of Munition Workers",
    https://api.parliament.uk/historic-hansard/lords/1917/dec/05/health-of-munition-workers.
38. US BLS, *Hours, Fatigue, and Health in British Munition Factories* (Bulletin 221),
    https://fraser.stlouisfed.org/title/hours-fatigue-health-british-munition-factories-reprints-memoranda-british-health-munition-workers-committee-3858/fulltext;
    *Industrial Efficiency and Fatigue in British Munition Factories* (Bulletin 230),
    https://fraser.stlouisfed.org/title/industrial-efficiency-fatigue-british-munition-factories-reprints-interim-report-memoranda-british-health-munition-workers-committee-3864/fulltext.
39. Holidays with Pay Act 1938, https://www.legislation.gov.uk/ukpga/Geo6/1-2/70/enacted;
    Hansard 14 July 1938, "Holidays With Pay Bill",
    https://hansard.parliament.uk/Commons/1938-07-14/debates/3c3d43a0-8cb9-4302-b347-e84e22210e96/HolidaysWithPayBill;
    Hansard 23 February 1939 https://api.parliament.uk/historic-hansard/commons/1939/feb/23/holidays-with-pay;
    Hansard 14 March 1940 https://api.parliament.uk/historic-hansard/commons/1940/mar/14/holidays-with-pay;
    Hansard 10 July 1941 https://hansard.parliament.uk/Commons/1941-07-10/debates/3e6c2ff4-03f1-4ec3-a985-13788bd6a186/OralAnswersToQuestions;
    TUC, "Campaigning for paid holiday for everyone",
    https://tuc150.tuc.org.uk/stories/campaigning-for-paid-holiday-for-everyone/.
40. Bank Holidays Act 1871, https://www.legislation.gov.uk/ukpga/Vict/34-35/17/pdfs/ukpga_18710017_en.pdf;
    Banking and Financial Dealings Act 1971, https://www.legislation.gov.uk/ukpga/1971/80/schedule/1;
    BERR historical note (archived),
    https://web.archive.org/web/20081207051825/www.berr.gov.uk/whatwedo/employment/bank-public-holidays/bank-public-holidays/page18882.html;
    House of Commons Library, *Bank and public holidays* (14 March 2025),
    https://commonslibrary.parliament.uk/research-briefings/sn06170/;
    GOV.UK bank holidays, https://www.gov.uk/bank-holidays.
41. Conditions of Employment and National Arbitration Order 1940 (No. 1305): J. T. McKelvey,
    "Legal Aspects of Compulsory Arbitration in Great Britain", *Cornell Law Review* 37(3)
    (1952), https://scholarship.law.cornell.edu/clr/vol37/iss3/3; Hansard 4 February 1943,
    "Trade Disputes", https://api.parliament.uk/historic-hansard/commons/1943/feb/04/trade-disputes;
    Hansard 22 April 1947, "Five-Day Week for Miners",
    https://api.parliament.uk/historic-hansard/lords/1947/apr/22/five-day-week-for-miners.
42. Working Time Regulations 1998, https://www.legislation.gov.uk/uksi/1998/1833;
    Working Time (Amendment) Regulations 2003, https://www.legislation.gov.uk/uksi/2003/1684/made;
    Road Transport (Working Time) Regulations 2005, https://www.legislation.gov.uk/uksi/2005/639;
    Working Time (Amendment) Regulations 2007, https://www.legislation.gov.uk/uksi/2007/2079/made;
    GOV.UK, "Holiday entitlement: Entitlement",
    https://www.gov.uk/holiday-entitlement-rights;
    HSE, "The Working Time Regulations",
    https://www.hse.gov.uk/contact/faqs/workingtimedirective.htm;
    BIS, *The Impact of the Working Time Regulations on the UK labour market* (December 2014),
    https://assets.publishing.service.gov.uk/media/5a7df80040f0b62305b7ff0f/bis-14-1287-the-impact-of-the-working-time-regulations-on-the-uk-labour-market-a-review-of-evidence.pdf.
43. Office for National Statistics, "Average hours worked and economic growth, UK: 1998 to 2022"
    (22 January 2024),
    https://www.ons.gov.uk/economy/grossdomesticproductgdp/articles/averagehoursworkedandeconomicgrowth/2024-01-22;
    LFS series YBUY (average actual weekly hours, full-time workers),
    https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/timeseries/ybuy/lms;
    LFS series YBUV (all workers),
    https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/ybuv/lms;
    HOUR01 SA dataset,
    https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/actualweeklyhoursworkedseasonallyadjustedhour01sa/current.
44. ONS, *Earnings and hours worked, occupation by two-digit SOC: ASHE Table 2* (2026
    provisional edition, released 22 October 2026),
    https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/occupation2digitsocashetable2;
    Table 2.9a "Paid hours worked — Total 2026";
    ASHE Table 29, *Earnings and hours worked, by industry and occupation* (2026 provisional),
    https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/earningsandhoursworkedbyindustryandoccupationashetable29;
    ASHE 2025 bulletin,
    https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/bulletins/annualsurveyofhoursandearnings/2025/pdf.
45. Office of Rail and Road / Incomes Data Research, *Review of rail industry employment costs*
    (October 2022), https://www.orr.gov.uk/media/23740/download.
46. ASLEF, *Rostering and Diagramming Best Practice Guidance* (January 2026),
    https://aslef.org.uk/system/files/2026-01/aslef_rostering_and_diagramming_best_practice_jan26.pdf;
    ASLEF District 8, "Pay offer accepted, 4-day week and new General Secretary elect"
    (7 November 2025),
    https://www.aslefdistrict8.org/post/pay-offer-accepted-4-day-week-and-new-general-secretary-elect.
47. Transport for London, FOI-0009-2223 "Tube Drivers Hours" (26 April 2022),
    https://tfl.gov.uk/corporate/transparency/freedom-of-information/foi-request-detail?referenceId=FOI-0009-2223;
    TfL draft train services operational staff contract,
    https://foi.tfl.gov.uk/FOI-2276-2122/FT%20TO%20Contract%20template.pdf.
48. Department for Transport, *BUS07e Total hours worked (including overtime) per week, bus and
    coach drivers* (Accredited Official Statistics, updated November 2026),
    https://assets.publishing.service.gov.uk/media/6b0057695c66964971d168f4/bus07.ods.
49. K. Burgess, *The Origins of British Industrial Relations: The Nineteenth Century Experience*
    (1975), https://doi.org/10.4324/9781003509479;
    US Bureau of Labor Statistics, Bulletin No. 80 (January 1909), table of British Factory
    Acts, https://fraser.stlouisfed.org/files/docs/publications/bls/bls_v18_0080_1909.pdf;
    review of the Amalgamated Society of Railway Servants wage census (1907), *Journal of the
    Royal Statistical Society* (1908), https://doi.org/10.2307/2339251.
50. House of Commons Library, *Bank and public holidays* and *Average hours worked and economic
    growth* as above; ONS historic estimates caveat quoted in ONS UK Labour Market bulletin
    (December 2018),
    https://cy.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/bulletins/uklabourmarket/december2018.
51. Salary and salaried-status anchors used in sections 3.5–4 and 4: *Cassell's Family
    Magazine* (1879), "Railway Clerks", pp. 433–434,
    https://www.victorianvoices.net/ARTICLES/CFM/CFM1879/CFM1879-RailwayClerks.pdf;
    Lancashire & Yorkshire Railway circular, 23 February 1920, classification of clerical posts,
    https://lyrs.org.uk/new/wp-content/uploads/2022/04/Document_1920_February_Classification_Of_Clerical_Postions.pdf;
    British Railways, *Facts and Figures about British Railways* (1958 staff edition), p. 5,
    https://my1950s.com/wp-content/uploads/2022/04/br-1958.pdf;
    Tribune, "Rail: the Commission pays off", 20 May 1960,
    https://tribunemag.co.uk/1960/05/rail-the-commission-pays-off;
    Hansard, HC Deb 13 February 1963, vol. 671, cc. 201–2W,
    https://api.parliament.uk/historic-hansard/written-answers/1963/feb/13/paid-appointments;
    Review Body on Top Salaries, Report No. 10, Cmnd. 7253 (April 1978),
    https://assets.publishing.service.gov.uk/media/6a33f3f1c6e94f095f3efa71/1978_06_30_TSRB_Report_No_10__Cmnd_7253_.pdf;
    Hansard, HC Deb 7 July 1980, vol. 988, cc. 29–45,
    https://api.parliament.uk/historic-hansard/commons/1980/jul/07/top-salaries-review-body-reports;
    The National Archives, catalogue description RAIL 1025 (Railway Staff National Tribunal
    machinery, February 1935, covering weekly paid traffic employees and salaried staffs),
    https://discovery.nationalarchives.gov.uk/details/r/C13198. These anchors are also collected
    in `New/ai/staff-wages/admin-and-air-evidence.md`.
