---
status: draft
verified: New ex-15 working tree, 2026-12-22
---
# Staff working-hours research and applied annual hours

**Covers**: the measured and estimated annual hours at work (A) applied to every `staff[N]` grade
and year in `New/config/staff.tab`, the sources behind each value, and the exact per-point table
in [work-hours-applied.csv](work-hours-applied.csv). Read with
[work-hours](work-hours.md), which defines the hourly pay rule and the conversion arithmetic.

## Method and terms

- **Actual annual hours at work (A)** is hours one full-time employee is genuinely at work in a
  year after rest days and paid annual leave, including normal overtime where staff were paid for
  it. The hourly wage is annual nominal pay divided by A; the engine's game-month charge is hourly
  wage × 6.4 game hours on the revenue timescale, stored as annual old pence × 256 / A.
- **Confidence**: `MEASURED` = direct count or survey; `STATED` = official, legal, employer or
  union statement of hours; `DERIVED` = arithmetic on measured or stated components; `ESTIMATE` =
  inference or synthesis where no direct annual-hours observation exists. The applied table
  records the confidence and basis string for every point.
- **Coverage**: all 1,167 salary points across grades 0–21 have an applied A in
  [work-hours-applied.csv](work-hours-applied.csv). Where an era has no direct measure the point
  is an `ESTIMATE`; years before the earliest evidence for a grade use the earliest pattern for
  that grade. Estimates after 2026 hold the 2026 pattern.
- **Pay basis**: the underlying wage series are not re-researched. Where the series is a basic
  weekly rate, the annual figure is divided by actual annual hours under the same era pattern as
  the grade; where it is gross earnings, the actual-hours pattern includes normal overtime. The
  research reports record the distinction between normal, paid and actual hours for each source.
- **Headquarters grades**: grades 14, 17, 18 and 21 use business-hours-only patterns within the
  same hourly model.
- **Full evidence reports**: the four detailed research reports are preserved as
  [research/general](research/work-hours-general.md),
  [research/railway](research/work-hours-railway.md),
  [research/road-sea](research/work-hours-road-sea.md) and
  [research/aviation](research/work-hours-aviation.md).

## Applied annual hours by grade and era

### Railway, office and managerial grades

Values are annual actual hours A from the railway work-hours research. Headquarters grades 14, 17,
18 and 21 use the same hourly model with business-hours/office patterns; all grades use the same
conversion formula.

| Era | 0–1 drivers/firemen | 2 guards | 3 attendants | 13/15/16/19 signalling | 14 station/office | 17 foreman | 18 operational manager | 21 senior manager |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| before 1870 | 4,380 | 4,380 | 4,380 | 4,380 | 4,750 | 4,380 | 4,700 | 2,820 |
| 1870–1899 | 3,340 | 3,310 | 3,650 | 3,100 | 2,810 | 3,100 | 3,310 | 2,510 |
| 1900–1914 | 3,340 | 3,290 | 3,650 | 3,080 | 2,890 | 3,170 | 3,310 | 2,490 |
| 1915–1918 | 3,760 | 3,490 | 3,760 | 3,290 | 2,790 | 3,280 | 3,310 | 2,690 |
| 1919–1939 | 2,660 | 2,660 | 2,560 | 2,660 | 2,440 | 2,530 | 2,560 | 2,490 |
| 1940–1945 | 2,970 | 2,970 | 2,760 | 2,870 | 2,590 | 2,640 | 2,690 | 2,590 |
| 1946–1960 | 2,290 | 2,290 | 2,290 | 2,240 | 2,130 | 2,240 | 2,230 | 2,280 |
| 1961–1980 | 2,220 | 2,220 | 2,120 | 2,170 | 1,880 | 1,980 | 2,020 | 2,050 |
| 1981–2000 | 2,030 | 2,030 | 1,930 | 1,980 | 1,770 | 1,870 | 1,910 | 2,050 |
| 2001 onward | 1,630 | 1,720 | 1,740 | 1,750 | 1,680 | 1,750 | 1,790 | 1,880 |

Key railway evidence: 1907 Board of Trade enquiry (Cd. 6053 and Cd. 6228; 13,722 of 18,354
drivers averaged 60–62 h/week, 3,689 exceeded 66 h); 1919 8-hour day and 48-hour guarantee
(Raynes, *Engines and Men*, ch. 21); 1947 48-to-44-hour agreement and 1962/1965/1967 reductions;
1960s–2000 rail staff 42→40→39 hours and drivers 39→37→35; 2026 ASHE Table 14 full-time paid
hours and ORR 2022 contracts. Pre-1870 and early managerial figures are ESTIMATE; 1919–1939 and
modern operational figures are High. Sources:
https://etheses.whiterose.ac.uk/id/eprint/8684/1/Managing%20Armageddon%20ethesis.pdf ;
https://archive.org/details/op1256113-1001 ;
https://en.wikisource.org/wiki/Engines_and_Men/Chapter_21 ;
https://escoe-website.s3.amazonaws.com/wp-content/uploads/2019/06/19120215/British-Labour-Statistics-Historical-Abstract-1886-1968.pdf ;
https://www.orr.gov.uk/media/23740/download .

### Road transport and general labour

| Era | Grades 5–6 tram/bus crew | Grade 20 van/light goods | Grade 4 general labourer |
|---|---:|---:|---:|
| before 1830 | 4,730 (1750–1849) | grade-4 value | Voth: 2,576 (1760) → 3,328 (1800) → 3,356 (1830) |
| 1830–1869 | 4,990/4,850 | grade-4 value | 3,063 |
| 1870–1899 | 4,850/3,070 | grade-4 value | 2,758 |
| 1900–1914 | 3,070 | 3,430 | 2,679 |
| 1919–1939 | 2,500 / 2,430 | 2,465 | 2,285 |
| 1940–1945 | 2,430 | 2,465 | 2,251 |
| 1946–1960 | 2,160 | 2,580 | 2,035 |
| 1961–1975 | 2,390 | 2,580 | 1,828 |
| 1976–2000 | 2,390 / 2,260 | 2,160 | 1,810 |
| 2001 onward | 1,980 | 2,020 | 1,763 |

The road crew values are: 1750–1849 urban horse 4,730; 1850–1859 urban horse 4,990; 1860–1894
4,850; 1895–1914 3,070; 1919–1934 2,500; 1935–1946 2,430; 1947–1964 2,160; 1965–1980 2,390;
1981–1996 2,260; 1997 onward 1,980. Grade 20 uses the general-labourer pattern before 1900, then
3,430 (1900–1914), 2,465 (1919–1946), 2,580 (1947–1979), 2,160 (1980–1996) and 2,020 (1997
onward). Grade 4 interpolates Voth's annual hours between 1760, 1800 and 1830 and uses the
general-manual annual normal-hours table thereafter.

Key evidence: Imperial Tramways ledger 1889 (12–16 h days, 6–7 days; 84–105 h/week); 1853
London omnibus about 15 h/day seven days; Board of Trade 1894; Ministry of Labour Gazette Oct
1928 (1914 tram 59 h/week, 1928 48 h); 1947 44-hour six-day agreement; 1964–67 40-hour
agreements; NES 1980 (bus drivers 51.3 h, conductors 48.9, other goods drivers 46.9,
labourers 44.9); DfT BUS07e 1997–2026; ASHE 2019/2026; Voth 2001; Bank of England *A millennium
of macroeconomic data* A54; BLS *Historical Abstract* Tables 1–3; Working Time Regulations
1998/2003/2007; Road Transport (Working Time) Regulations 2005. Grade 4 1750–2026 and road
grades 1895 onward are Medium–High; pre-1850 and early van estimates are Medium/ESTIMATE.

### Maritime grades

| Era | Grade 7 officer | Grade 8 rating | Grade 9 catering |
|---|---:|---:|---:|
| before 1912 | 4,030 | 4,030 | 4,200 |
| 1912–1939 | 4,500 | 4,030 | 4,300 |
| 1940–1964 | 2,900 | 3,000 | 2,900 |
| 1965–1990 | 2,800 | 3,100 | 3,200 |
| 1991 onward | 2,184 | 2,550 | 3,500 |

Evidence: watch-and-watch 84 h/week in the 19th and early 20th centuries; Hansard 1908, 1912,
1914; National Maritime Board 56 h basic week and 1960s reductions (1964 44 h, 1965 42 h, 1966
settlement 48→40 h with 48 days' leave); 1965 census actual 66 h foreign-going and 73.6 h
home trade; 1978 NMB survey 40 basic + 32 overtime; DfT 2023 seafarer roster/fatigue study
(12 h days, 1:1 to 5:1 rosters); MLC/STCW rest standards. Sources:
https://discovery.ucl.ac.uk/id/eprint/1317735/1/282305.pdf ;
https://livrepository.liverpool.ac.uk/3176164/1/DX224453.pdf ;
https://wrap.warwick.ac.uk/id/eprint/110067/1/WRAP_Theses_MCConville_1982.pdf .
Officer/rating/catering values 1750–1964 are Medium/High; modern roster values are
Medium/ESTIMATE.

### Aviation grades

| Era | Grade 10 flight crew | Grade 11 cabin crew |
|---|---:|---:|
| before 1924 | 2,600 (airship watch pattern) | 2,000 (early cabin estimate) |
| 1924–1945 | 1,300 (early airline pilots) | 2,000 |
| 1946–1970 | 1,450 (BOAC/BEA duty) | 1,700 |
| 1971–2003 | 1,400 (CAP 371) | 1,500 |
| 2004 onward | 1,400 (CAWTR/EASA FTL duty) | 1,350 |

Evidence: R101 watch organisation; Hansard 1929 (three flying days in ten) and 1935 (no
statutory hours); Imperial Airways 1938 trip pattern; Hansard 3 Feb 1965 (BEA 25–30 duty h/week)
and 16 Feb 1966 (42/45 flying h/month); CAP 371 (100 flying h/28 days, 900/year, 55/95/190 duty
h per 7/14/28 days); Civil Aviation (Working Time) Regulations 2004 (900 block hours, 2,000
working hours, 4 weeks' leave, 96 rest days); EASA ORO.FTL.210 (60/110/190 duty hours per
7/14/28 days); IDS report for OME 2015 (UK captains 560–823 flying hours, 1,300–1,500 duty
hours/year); Coombes et al. 2020; Aer Lingus cabin-crew survey 2016 (full-time 102.5 duty
hours per 28 days = 1,337/year); ASHE part-time prevalence cross-check. Flight hours are not
annual hours; A is annual duty hours. Sources:
https://www.caa.co.uk/publication/download/12144 ;
https://www.legislation.gov.uk/uksi/2004/756 ;
https://assets.publishing.service.gov.uk/media/5a80a64ded915d74e622faa4/IDS_report_on_seven_day_working_v6.pdf ;
https://doi.org/10.1016/j.ssci.2020.104833 .
Early aircrew are ESTIMATE low; 1946–1970 pilots and modern flight crew are STATED/DERIVED
medium-high; modern cabin crew Medium.

### Workshop and maintenance grade 12

| Era | A | Basis |
|---|---:|---|
| before 1830 | grade 4 Voth pattern | general manual proxy, ESTIMATE |
| 1830–1869 | 2,867 | engineering/fitters normal annual hours |
| 1870–1899 | 2,646 | fitters normal annual hours |
| 1900–1914 | 2,612 | fitters normal annual hours |
| 1915–1918 | 2,642 | war normal hours |
| 1919–1939 | 2,237 | 47 h/week × weeks worked |
| 1940–1945 | 2,204 | wartime normal hours |
| 1946–1960 | 2,000 | 44.2→42.2 h/week average |
| 1961–1975 | 1,843 | 41→40 h/week |
| 1976–2000 | 1,795 | 39.8→38.4 h/week |
| 2001 onward | 1,800 | general/rail engineering modern midpoint |

Evidence: BLS *Historical Abstract* Table 1; Hart 2001; Rubin 1995 appendix A7.1; engineering
agreements 1919 (47 h), 1946–47 (44 h five-day), 1960 (42 h), 1964 (41 h), 1965 (40 h), 1981
(39 h); ORR 2022 rail engineering 35 h; ASHE 2026 skilled trades 41.4 paid hours. Aviation
maintenance engineer surveys (CAA Paper 2002/06: 45.84 normal h/week, 2,093 engineers) and
ASHE cross-check the modern 1,500–2,100 h band; the applied 1,800 is the transport-workshop
midpoint, Medium–High for 1851–1994 and Medium/ESTIMATE for modern.

## Cross-checks

- The applied table preserves every measured annual pay anchor. For example, the 1907 driver
  annual pay stays £104.00 and the 2026 pilot £96,622.60; only the derived hourly/game-month
  stored charge changes.
- Compare with the existing staff-wages evidence: sources give weekly rates and annual salaries,
  not annual hours; the research above supplies the missing working-time dimension.
- Overseas/aviation flight-time limits are not substituted for annual hours; annual duty hours
  (1,400 flight crew, 1,350 cabin crew modern) are used, not 900 block hours.

## Open questions

- Pre-1870 and pre-1900 annual hours are reconstructed from late-Victorian evidence and general
  manual series; they are estimates, not direct annual returns.
- Early van drivers, early cabin crew, modern UK cabin crew, aviation 1971–2003 and maritime
  officers' 1965–1990 hours are ESTIMATE bands; the applied central values are recorded in
  [work-hours-applied.csv](work-hours-applied.csv).
- Headquarters business-hours patterns are estimates for eras with no direct hours record; the
  applied central values and confidence are in [work-hours-applied.csv](work-hours-applied.csv).
