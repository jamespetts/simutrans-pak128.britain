---
status: draft
verified: New ex-15 working tree, 2026-12-01 for the general index values read from
  `New/config/prices.tab`; every historical claim is verified only against the external
  sources in the sources table, with the access mode recorded per source
---
# Railway founding capital: Liverpool and Manchester, 1830, and Great Western, 1841

**Covers**: external historical evidence only; no pakset file. The capital the Liverpool and
Manchester Railway (L&M) and the Great Western Railway (GWR) had to raise and spend before
their lines opened and before they first paid a dividend; their borrowing; their first
operating surplus; the capital per mile and per kilometre, in the year's money and converted
to 1900 money; and what the two cases imply for a game in which one player must fund a first
line. This document supports [cost-of-capital](cost-of-capital.md) and
[infrastructure-cost-evidence](infrastructure-cost-evidence.md). The register of values is
[railway-founding-capital-rows](cost-balancing/railway-founding-capital-rows.csv).

## 1. Terms

- **Authorised capital**: the maximum share capital and loan capital the company's Act of
  Parliament allowed it to raise. **Loan capital** (mortgage or bond, "debenture" after the
  1840s) had to be raised within a statutory ceiling, commonly one-third of the share capital.
- **Paid-up (called) capital**: the money actually paid by shareholders on their shares to
  date. Shares were issued at a nominal ("par") value, commonly £100, and called up in
  instalments; a share quoted at "£65 paid" has had £65 called and £35 still liable.
- **Exchequer Bill Loan Commissioners**: government lending body (from 1817) making loans to
  public works at statutory rates, usually above market rates; see
  [borrowing-land-transport-1750-1948](borrowing-land-transport-1750-1948.md).
- **Operating surplus**: receipts less working expenditure, before interest and dividends.
  **Clear profit**: what remains available for interest and dividend. A line can earn an
  operating surplus years before it earns a net profit, because interest on the capital
  raised to build it is a prior charge.
- **Dividend**: profit distributed to shareholders, quoted per half-year (companies declared
  at half-yearly general meetings, in the L&M's case in late January and late July) and, in
  the sources below, as a percentage of the nominal share value. "£4 10s per cent" for a
  half-year means 4½ per cent of a £100 share for that half-year, i.e. 9 per cent per annum.

Money conversions use the pakset `general` index in `New/config/prices.tab`
(`[CODE New ex-15 working tree, 2026-12-01]`): 1829 = 112, 1830 = 108, 1831 = 119, 1835 = 97,
1840 = 121, 1841 = 119, 1900 = 100. "1900 money" is nominal × 100 ÷ index(year).

## 2. Liverpool and Manchester Railway, opened 15 September 1830

### 2.1 Capital authorised (per the Acts)

| Act | Date | Shares | Loans | Note |
|---|---|---|---|---|
| 7 Geo. 4 c. xlix (incorporation) | 5 May 1826 | £510,000 | £127,500 | loan power one quarter of shares |
| Second | 12 Apr 1827 | — | £100,000 | the Exchequer Loan Commissioners' loan |
| Third | 14 May 1829 | £127,500 (5,100 quarter shares) | — | depots, machinery, carriages and wagons |
| Fourth | 23 May 1832 | — | £200,000 | Lime Street branch etc. |
| Fifth | 5 May 1837 | — | £400,000 | |
| Eighth | 14 Jun 1839 | £208,000 | — | Manchester junction line, not built |

Share powers to 1829 total £637,500; loan powers to 1832 total £427,500.
`[LITERATURE:https://en.wikisource.org/wiki/Page:The_railways_of_great_britain_and_ireland.djvu/227]`
Whishaw 1840, pp. 187-188. STATED.

### 2.2 Money raised and spent before opening

- **Raised by 1840**: £769,875 by shares and £427,500 by loan, together £1,224,375. The loan
  total equals the 1826, 1827 and 1832 powers exactly, so the 1837 £400,000 power was
  undrawn and the pre-opening loan draw was no more than £227,500. Whishaw 1840, p. 188. STATED.
- **Expenditure to 31 May 1830** (three and a half months before opening): £739,185 4s 10d
  "on the works, &c." (Whishaw 1840, p. 187). The company's own component account of the
  same expenditure, furnished by the treasurer Henry Booth, totals **£739,183** and sums
  exactly: land £95,305; cuttings and embankments £199,763; Chat Moss £27,719; formation
  £20,568; fencing £10,202; tunnel £47,788; bridges £99,065; rails £60,912; blocks and
  sleepers £20,520; surveying, law and parliamentary £157,341
  ([prices-forum-fragments](prices-forum-fragments.md); Williams 1883 ch. 1; *Engineers' and
  Mechanics' Encyclopedia* 1839, p. 505). STATED. **The £739,183 in the pakset evidence base
  is therefore confirmed**, and is dated 31 May 1830, not the September opening.
  The component account gives formation of the road £365/km and fencing £181/km, £546/km in
  all, which is the measured double-track formation and the anchor for the track forge. It is
  not a residual: the account separates the formation from the land, the earthworks, the
  tunnel, the bridges, the permanent way and the legal costs. The applied forge is
  £302.9/km single track; see
  [cost-balancing/way-cost-and-maintenance-pass-2026-12-07](cost-balancing/way-cost-and-maintenance-pass-2026-12-07.md).
- **Expenditure to completion**: "about £100,000 more were required to complete the work"
  after 31 May 1830, and "a total expenditure, amounting to £820,000"
  (*Engineers' and Mechanics' Encyclopedia* 1839, p. 505). STATED. By 1840, with Lime Street
  and later works, expenditure stood at about £1,224,000 (Whishaw 1840, p. 187).
- **Paid-up share capital at opening is not directly recorded in the sources read.** Bounded
  by derivation: expenditure of £739,185 4s 10d by 31 May 1830 was funded by called shares
  plus the £100,000 Exchequer loan (received June 1827) and whatever of the 1826 loan power
  was drawn; if the £637,500 share capital was fully called, shares plus the Exchequer loan
  give £737,500, within £1,685 of the expenditure, so the share capital was very likely
  fully called by that date. DERIVED (arithmetic: 637,500 + 100,000 = 737,500;
  739,185 − 737,500 = 1,685). The route to a direct figure is Pollins 1952 or the L&M
  directors' reports, 1829-1843.

### 2.3 Borrowing

The Exchequer Loan Commissioners' loan of £100,000 was applied for in summer 1826, enabled
by the second Act (12 April 1827) and received in June 1827 (Holt 1955, via the transcription
read). STATED. The Commissioners' standard rate was 5 per cent; the L&M was one of four
undertakings granted a **reduction to 3.50 per cent** on all or part of its loans
(Boyes 1978, recorded in
[borrowing-land-transport-1750-1948](borrowing-land-transport-1750-1948.md) note 2).

### 2.4 First operating surplus and first dividend

- **First full year, 1831**: gross receipts £155,502, disbursements £84,405, **clear profit
  £71,097** — the sworn testimony of Henry Booth, the company's treasurer
  ([LITERATURE:https://en.wikisource.org/wiki/Inland_Transit/Booth], Cundy, *Inland Transit*,
  Appendix I, 1832). STATED. The stub period 15 September to 31 December 1830 is not
  established in the sources read.
- **First dividend**: "£4 10s per cent for the first half of 1831", i.e. **4½ per cent for
  the half-year on the £100 share (9 per cent per annum)**, rising to £5 (10 per cent per
  annum, the statutory cap under the Acts) later (Glynn 1984, p. 2). STATED. Booth's
  testimony confirms the rate in mid-1832: the last dividend was "four and a half per
  share", "nine per cent" yearly. STATED. The exact meeting at which the first dividend was
  declared is not established; the company's half-yearly meetings were in late January and
  late July, so "the first half of 1831" implies declaration at the July 1831 meeting
  (UNVERIFIED as to the meeting).
- Later confirmations: half-year to mid-1838, dividend 4½ per cent for the half-year;
  receipts £123,610 9s 3d, disbursements £77,054 8s 4d, net profit £46,356 0s 11d
  (*The Spectator*, 4 August 1838, p. 8, read). STATED. "By the latter part of the year 1835"
  the dividend was "at the rate of 10 per cent. per annum" (Williams 1883) — a later
  secondary source in tension with the 1838 contemporary rate of 9 per cent per annum; the
  contemporary report is better evidenced, and the two are reconciled if the rate was 10 per
  cent in 1835-36, cut to 9 in the 1837-38 trade depression, and restored later.

### 2.5 Shareholders and share price

- At the 1825 subscription: **308 shareholders holding 4,233 of the 5,100 shares** —
  Liverpool 172 holders / 1,979 shares, London 96 / 844, Manchester 15 / 124, others 24 /
  286, and the Marquess of Stafford 1,000 shares. Reported from Thomas 1980; access was
  indirect (Wikipedia's summary of Thomas), so treat as STATED (indirect) and confirm in
  Thomas or Reed before application.
- Share price: issued at £100; about **£200 in 1832** (Booth's testimony, read). STATED.
  Shareholders' average annual dividend over the company's 15 independent years was 9.5 per
  cent (Wolmar 2007, p. 55, via Wikipedia).

## 3. Great Western Railway, incorporated 31 August 1835, line open throughout 30 June 1841

### 3.1 Capital authorised

| Act | Date | Shares | Loans |
|---|---|---|---|
| Incorporation (5 & 6 Will. 4) | 31 Aug 1835 | £2,500,000 | £833,333 (exactly one third of shares) |
| Amended | 1836 | — | — |
| Two Acts (alterations; Paddington extension) | 1837 | — | — |
| Fifth Act | 1839 | £1,250,000 in half shares | £416,000 |

Total authorised by 1839: **£4,999,333** (£3,750,000 shares plus £1,249,333 loans)
(Whishaw 1840, pp. 142-143; the 1839 loan figure is £416,000 in Whishaw and £410,000 in
Francis 1851 — Whishaw's account is contemporary and itemised and is preferred). STATED.
The original 1833 prospectus proposed £3,000,000, reduced to £2,500,000 in 1834; the 1834
bill (for a London-Reading and Bath-Bristol line only) was thrown out by the Lords; the
deposit on shares was halved to £2 10s per £100 share to fill the share list (Pearson,
Freeman and Taylor 2011, read via extract). In October 1835 shareholders were told £88,710
of their money had already been spent, chiefly on legal costs (ibid.). STATED.

### 3.2 Money raised and spent before the through opening

- **Expenditure to 30 June 1840**: **£4,508,160 3s 4d**, itemised by Whishaw (1840, pp.
  161-162): expenses before the Act £89,197; parliamentary £29,104; lands and compensations
  £737,668 (land £790,218 14s 10d at a later date per Francis 1851, p. 226); engineering
  £117,081; law charges £43,359; contracts for works and stations £2,484,541; permanent way
  £635,275; locomotives, carriages and wagons £222,995; office expenses £35,593;
  advertisements and travelling £6,373; stamps for debentures £9,263; **balance of interest
  paid on loans £93,307 6s 0d**. STATED (contemporary compilation of the company's account).
- **Cost at the through opening (30 June 1841)**: about **£6.15m** — "the total cost when it
  opened in June 1841 turned out to be pounds 6.15m" (Wolmar 1993, quoting MacDermot,
  *History of the Great Western Railway* 1927); "costs had risen from a projected £3.3
  million to more than £6 million" (Wragg, *The GWR Handbook*); "capital expenditure had
  exceeded the original estimate by two and a half times" (Channon 1985). STATED
  (secondary). These figures conflict in scope with Whishaw's £4,508,160 to 30 June 1840 and
  may include works completed after the through opening; the itemised account is the better
  evidence for mid-1840, the £6.15m is the best available for the opening date. Resolving
  the capital account at 30 June 1841 is an open question (route: MacDermot vol. 1, pp.
  306-315; Board of Trade railway returns 1842-43).
- **Borrowing before 1841**: yes. The 1835 Act authorised £833,333 and the 1839 Act £416,000
  by loan; Whishaw's account to 30 June 1840 charges £9,263 in debenture stamps and £93,307
  net interest on loans to capital. The amount drawn is not established in the sources read.
  STATED (existence), UNAVAILABLE (drawn amount).
- The through line opened 30 June 1841 after a rushed completion of the Chippenham-Bath
  section through Box Tunnel; in its first four weeks the receipts exceeded £14,000 (Francis
  1851, p. 226). STATED.

### 3.3 First operating surplus and first dividend

- **Operating surplus from the first partial opening.** On the Paddington-Maidenhead section
  (open 4 June 1838), receipts to 30 September 1838 were £25,173 16s 11d against expenditure
  £10,925 12s 1d (£13,271 12s 1d including maintenance of way); the report notes that "the
  amount of capital expended on the same portion of the line, and on which interest is to be
  paid, should be ascertained" before any profit can be reckoned (*The Spectator*, 13
  October 1838, p. 4, read). STATED. Over the two years 4 June 1838 to 30 June 1840 the
  receipts were £243,159 12s 3d and the expenditure £126,117 19s 3d, leaving a balance of
  £117,041 13s 0d before interest (Whishaw 1840, p. 161). STATED.
- **First dividend: not established.** What the sources read do establish:
  - The GWR was paying dividends **during 1843**: 6.5 per cent for 1843 rising to 8.0 per
    cent for 1845 (railwaymania.co.uk narrative of Campbell and Turner, from *Course of the
    Exchange* data). STATED.
  - At the half-yearly meeting of 16 February 1844 the directors recommended a dividend for
    the half-year to 31 December 1843 and urged retaining the balance so as to "divide 3 per
    cent" in the next half-year (*Railway Times*, 17 February 1844, p. 195, quoted in Odlyzko
    2012). STATED. So the running rate was about 3 per cent per half-year (6 per cent per
    annum) by early 1844.
  - At the eighteenth half-yearly meeting (Bristol, 15 August 1844) a disposable balance of
    £133,243 11s 4d permitted "a dividend of 3[½]-3¾] per cent on the paid up capital"
    (digit unreadable in the newspaper's OCR) for the half-year, an increase on the similar
    period in 1843 (*London Magnet*, 19 August 1844, p. 7; access via newspaper-archive OCR
    extract). STATED (weak: OCR).
  - No dividend for 1841-42 appears in the sources read; Mill's scepticism of 1836 is
    annotated "both lines were paying very well by the end of 1843" (Odlyzko 2010).
  Grade for the first declaration itself: **UNAVAILABLE**. Route: MacDermot 1927 vol. 1, pp.
  306, 308, 315 (indexed "Dividends"); GWR reports and accounts, PRO RAIL 1110/190;
  *Railway Times* vols 5-7 (1842-44), full view at HathiTrust.

### 3.4 Shareholders and share price

- Directors: the 24 directors held 8.1 per cent of the issued £2.5m in 1835-36, mean holding
  £8,128; the 1835 Act set the qualification at ten ordinary shares (£1,000)
  (Channon 1999). STATED. The top five shareholders held only 5.8 per cent of the capital in
  1843 (Acheson et al., in Campbell and Turner 2015). STATED. Bristol provided 17 per cent
  of the holdings and 26 per cent of the £2,034,000 subscribed in the 1835 subscription
  (Channon 1985, read via extract). The total number of shareholders is UNAVAILABLE in the
  sources read; route: GWR shareholder register No. 1, dated 29 October 1835, PRO RAIL 251/1.
- Share price: shares were issued at £100 nominal with a £5 (later £2 10s) deposit. In
  January 1843 a full share (£100 nominal, £65 paid) traded at £90.25, while two half shares
  (£50 nominal, fully paid) traded at £128 (Campbell 2013). STATED.

## 4. Capital per mile and per kilometre

Lengths: the L&M running line is 30.66 miles (Whishaw 1840, p. 189; Booth: "thirty miles, as
near as may be"); the existing pakset rows use 35 miles, which may include the Wapping,
Crown Street and Whiston branches (unresolved). The GWR London-Bristol line is 118 miles on
Francis's own land figures (£790,218 14s 10d at £6,696 15s 4d a mile). One mile = 1.609344 km.

| Line and date | Expenditure | £/mile | £/km | £/mile in 1900 money | £/km in 1900 money | Grade |
|---|---|---|---|---|---|---|
| L&M to 31 May 1830, on 35 miles | £739,185 | 21,120 | 13,124 | 19,555 | 12,152 | DERIVED |
| L&M to 31 May 1830, on 30.66 miles | £739,185 | 24,109 | 15,021 | 22,323 | 13,909 | DERIVED |
| GWR to 30 Jun 1840, 118 miles | £4,508,160 | 38,205 | 23,741 | 31,574 | 19,621 | DERIVED |
| GWR at opening 1841 (secondary) | £6,150,000 | 52,119 | 32,386 | 43,797 | 27,215 | DERIVED |

Arithmetic (examples): 739,185 ÷ 35 ÷ 1.609344 = 13,124; × 100 ÷ 108 = 12,152.
4,508,160 ÷ 118 ÷ 1.609344 = 23,741; × 100 ÷ 121 = 19,621.
6,150,000 ÷ 118 ÷ 1.609344 = 32,386; × 100 ÷ 119 = 27,215.

**Correction to the existing evidence base.** [prices-forum-fragments](prices-forum-fragments.md)
and
[infrastructure-cost-evidence](infrastructure-cost-evidence.md) record the L&M account as
"£739,183 for 35 miles = £12,150/km", and
[individual-price-rows](cost-balancing/individual-price-rows.csv) row 945 carries "21119 per
mile; 12150 per km" under the label "GBP nominal". Those two cells are inconsistent: in
nominal money the account is £21,119 per mile and **£13,124 per km**; £12,152 per km is the
**1900-money** figure at the 1830 index of 108. The total £739,183 is confirmed.

## 5. What the two cases imply for a game that funds a first line

1. **A first line was funded with more equity than debt.** The L&M raised £769,875 of shares
   against £427,500 of loans by 1840 (about 64:36); the GWR's Acts allowed only £833,333 of
   loans against £2,500,000 of shares (the customary statutory ceiling of one third of the
   share capital, and only once half the capital was paid up). A founding credit facility
   sized at a third of the subscribed equity is historically grounded; a facility sized at
   several times equity is not.
2. **Capital had to be carried for years before dividend.** The L&M spent £739,185 by May
   1830 and first declared a dividend for the first half of 1831: within about ten months of
   the opening (declaration at the July 1831 half-yearly meeting, unverified), and it was
   earning a clear profit of £71,097 in its
   first full year. The GWR spent £4.5-6.15m over six years (1835-41) and first paid a
   dividend in 1843, about two years after the through opening and about seven years after
   incorporation, while interest (£93,307 to mid-1840) ran against it during construction.
3. **Cost per kilometre of a first line.** The L&M cost **£12,152 per km in 1900 money** (on
   the 35-mile basis; £13,909 on the 31-mile basis). The pakset's complete route kilometre
   is £12,536 at the capital conversion (the game-units-to-pounds rate for capital items, per
   [conversion-chains](conversion-chains.md); quoted in [cost-of-capital](cost-of-capital.md)) — the same
   order, so the pakset's first line is priced like the L&M. A trunk main line like the GWR
   cost **£19,621 per km to mid-1840, £27,215 per km at the 1841 opening**, in 1900 money:
   1.6 to 2.2 times the L&M level. If the game wants a single player to face the GWR case as
   well as the L&M case, terrain, structures and termini must carry the difference.
4. **The capital shortfall to plan for.** Against its estimates the L&M overspent 1.5 to 2.5
   times (£300,000 original and £510,000 revised estimate, £739,185 to May 1830, about
   £820,000 to completion); the GWR overspent about 2.5 times its £2.5m paid-up base (£6.15m at
   opening). An under-estimate of 1.8-2.5 times the subscribed capital is the historical
   norm for a first line, which is an argument for a borrowing facility that can be drawn
   *during* construction, not only at the start.

## 6. Sources

| # | Source | Reference and date | URL | Access mode | Tag |
|---|---|---|---|---|---|
| S1 | Francis Whishaw, *The Railways of Great Britain and Ireland practically described and illustrated* | London: Simpkin, Marshall, 1840; L&M pp. 186-189, 207; GWR pp. 142-143, 151, 153, 161-162 | https://en.wikisource.org/wiki/Index:The_railways_of_great_britain_and_ireland.djvu | Fetched and read (pages 226-229, 232, 247-248, 201-202, 182-183) | `[LITERATURE]` |
| S2 | Henry Booth, treasurer's testimony, in N. W. Cundy, *Inland Transit*, Appendix I | 1832 (witness refers to 31 December 1831 as "last year") | https://en.wikisource.org/wiki/Inland_Transit/Booth | Fetched and read | `[LITERATURE]` |
| S3 | *The Engineers' and Mechanics' Encyclopedia*, "Railways: Liverpool and Manchester Railway", p. 505 | 1839 | https://www.gracesguide.co.uk/Engineers_and_Mechanics_Encyclopedia_1839:_Railways:_Liverpool_and_Manchester_Railway | Fetched and read; the embedded account tables did not render on the web page | `[LITERATURE]` |
| S4 | F. S. Williams, *Our Iron Roads*, ch. 1 | 1883 | https://web.archive.org/web/20100929153019/www.resco.co.uk/rainhill/history_iron.html | Fetched and read | `[LITERATURE]` |
| S5 | G. O. Holt, *A Short History of the Liverpool and Manchester Railway* | RCHS, September 1955 | https://newton-le-willows.com/articles/history-of-the-liverpool-and-manchester-railway.html (transcription; RCHS PDF itself unfetchable) | Fetched and read (transcription) | `[LITERATURE]` |
| S6 | J. J. Glynn, "The Development of British Railway Accounting: 1800-1911" | Accounting Historians Journal 11:1, 1984 | https://egrove.olemiss.edu/aah_journal/vol11/iss1/6 | PDF unfetchable in this environment; read via two identical Exa extracts | `[LITERATURE]` |
| S7 | *The Spectator*, 4 August 1838, p. 8 (L&M half-yearly meeting) | 1838 | https://archive.spectator.co.uk/article/4th-august-1838/8/the-usual-halt-yearly-meeting-of-the-shareholders- | Fetched and read | `[LITERATURE]` |
| S8 | *The Spectator*, 13 October 1838, p. 4 (GWR adjourned meeting) | 1838 | https://archive.spectator.co.uk/article/13th-october-1838/4/a-meeting-of-the-shareholders-of-the-great-western | Fetched and read | `[LITERATURE]` |
| S9 | John Francis, *A History of the English Railway*, vol. 1 | 1851; pp. 213-227 | https://archive.org/stream/in.ernet.dli.2015.189993 (djvu text) | Fetched full text and read the GWR passages | `[LITERATURE]` |
| S10 | A. Odlyzko, "The Railway Mania..." and "This time is different" | 2010-2012 | https://www-users.cse.umn.edu/~odlyzko/doc/mania06.pdf | PDFs unfetchable; read via Exa extracts (quoting *Railway Times*, 17 Feb 1844, p. 195) | `[LITERATURE]` |
| S11 | G. Campbell and J. D. Turner, "Managerial Failure in Mid-Victorian Britain?" and Campbell, "Deriving the Railway Mania" | Business History 57:8, 2015; Financial History Review 20:1, 2013 | https://pureadmin.qub.ac.uk/ws/files/15654138/RailwayManagerial.pdf ; https://www.railwaymania.co.uk/narrative.html | PDF unfetchable; narrative page and extracts read | `[LITERATURE]` |
| S12 | G. Channon, "Bristol and the Promotion of the Great Western Railway, 1835" and "The Recruitment of Directors to the Board of the GWR, II" | Bristol Branch of the Historical Association, 1985; Journal of Transport History, 1999 | https://bristolha.org/wp-content/uploads/2019/10/bha062.pdf | PDF unfetchable; read via Exa extracts | `[LITERATURE]` |
| S13 | R. Pearson, M. Freeman, J. Taylor, "The promotion and foundation of joint stock companies in Britain and Ireland before 1844" | EBHA conference paper, 2011 | https://paperzz.com/doc/8259729/the-promotion-and-foundation-of-joint-stock-companies-in | Read via Exa extract (quoting GWR minute book, PRO RAIL 250/1) | `[LITERATURE]` |
| S14 | Christian Wolmar, "An illusion of railway grandeur" | The Independent, 22 March 1993 (quoting MacDermot 1927) | https://www.independent.co.uk/news/uk/lessons-of-history-an-illusion-of-railway-grandeur-the-gwr-s-profits-rested-on-monopoly-and-shabby-service-writes-christian-wolmar-1499157.html | Read via Exa extract | `[LITERATURE]` |
| S15 | *London Magnet*, 19 August 1844, p. 7 (GWR eighteenth half-yearly meeting) | 1844 | https://newspaperarchive.com/london-magnet-aug-19-1844-p-7/ | Paywalled; read via the free OCR extract; the dividend digit is unreadable | `[LITERATURE]` |
| S16 | Boyes, "The Exchequer Bill Loan Commissioners as a source of canal and railway finance, 1817-42" | J. RCHS XXIV:3, November 1978, pp. 85-87 | https://rchs.org.uk/wp-content/uploads/2020/02/Journal-109-Nov-1978.pdf | Already recorded in [borrowing-land-transport-1750-1948](borrowing-land-transport-1750-1948.md); not re-fetched here | `[LITERATURE]` |
| S17 | "Liverpool and Manchester Railway" (for the Thomas 1980 subscription figures) | Wikipedia, 2026-11-27 revision | https://en.wikipedia.org/wiki/Liverpool_and_Manchester_Railway | Fetched and read; underlying Thomas 1980 not read | `[LITERATURE]` (indirect) |

## 7. Open questions

- **L&M paid-up share capital at 15 September 1830.** Only bounded by derivation (§2.2).
  Route: H. Pollins, "The Finances of the Liverpool and Manchester Railway", *Economic
  History Review* 5 (1952), pp. 90-97 (paywalled); M. C. Reed, *Investment in Railways in
  Britain, 1820-1844* (1975), pp. 285-7 table A.4; the L&M directors' annual reports
  1829-1843 (University of Delaware, MSS0303), which are also the route to the first
  dividend's declaration date and the stub period 15 September to 31 December 1830.
- **GWR first dividend: date and rate.** Bounded to 1843 (paying during the year; rate for
  1843 6.5 per cent per annum). Route: MacDermot 1927 vol. 1, pp. 306-315; GWR reports and
  accounts (PRO RAIL 1110/190); *Railway Times* vols 5-7 (1842-44), full view at HathiTrust.
- **GWR capital raised and expended at 30 June 1841.** The £4,508,160 itemised account is to
  30 June 1840; the £6.15m opening cost is secondary and of unstated scope. Route: MacDermot
  vol. 1 pp. 306ff.; Board of Trade railway returns for 1842 and 1843 (BPP).
- **GWR loans drawn before 1841.** Existence proved; the amount is not established. Same
  routes.
- **Number of shareholders.** L&M 308 at the 1825 subscription (indirect access); GWR total
  UNAVAILABLE (route: GWR shareholder register No. 1, PRO RAIL 251/1, dated 29 October 1835).
- **The L&M's "35 miles".** The running line is 30.66-31 miles; 35 miles may include
  branches. The per-km figures in the existing evidence base should state which length they
  use. Route: the L&M Act (7 Geo. 4 c. xlix) schedule, or the company's own mileage tables.
- **The 1835-38 L&M dividend conflict** (Williams's 10 per cent per annum in 1835 against the
  contemporary 4½ per cent half-yearly in 1838) is reconciled only tentatively; the L&M
  half-yearly reports from 1835 to 1838 would settle it.
