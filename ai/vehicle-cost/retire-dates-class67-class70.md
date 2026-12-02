---
status: draft
verified: New working tree .dat files read and external sources fetched and read, 2026-12-02
---
# End of New-Build Availability: BR Class 67 and BR Class 70, with a BR Class 68 note

**Covers**: the month and year in which new-build availability ended for the BR Class 67 and BR Class 70 locomotive classes, so the pakset can set `retire_year`/`retire_month` on `New/trains/br-cl67.dat` and `New/trains/br-cl70.dat`; and a note on `New/trains/br-cl68.dat`. Evidence rules: [evidence-standards](../evidence-standards.md); grades and claim tags: [claim-tags](../claim-tags.md). The evidence register is [cost-balancing/wear-rows-retire-dates](../cost-balancing/wear-rows-retire-dates.csv).

Terms, defined at first use. **`retire_year`/`retire_month`**: the engine fields that close a vehicle's new-purchase window; the engine's retired check means "no longer in production", owned vehicles keep running, and upgrades to a retired type stop being offered ([vehicle-fields](../objects/vehicle-fields.md)). **Pakset Convention (Retire Date)**: the retire date is the end of the class's production/new-build orders; the applied examples are `New/trains/br-cl56.dat` (`retire_year=1984`, `retire_month=3`, the end of Class 56 production) and `New/trains/br-cl66.dat` (`retire_year=2014`, `retire_month=8`) `[CODE New working tree, 2026-12-02]`. **Grade**: `STATED` means a publication gives the figure; `ESTIMATE` and `UNAVAILABLE` as in [claim-tags](../claim-tags.md). **New-build window**: the period from the first to the last locomotive of the class built for delivery.

## BR Class 67 (Alstom Valencia, 30 built, 67001-67030)

**Build period: 1999-2000** `STATED`. RAIL's specification page gives "Built: 1999-2000 - Alstom at Valencia as sub-contract for General Motors", numbers 67001-67030 `[LITERATURE:https://www.railmagazine.com/trains/specifications/class-67]` (Richard Clinnick, RAIL, 17 October 2014). The first locomotives were built in the summer of 1999; RAIL's construction report describes the production line in September 1999 `[LITERATURE:https://www.railmagazine.com/news/fleet/2025/06/05/how-rail-reported-on-the-completion-of-the-first-class-67-that-s-now-been-scrapped]` (RAIL, republished 6 June 2025, from the October 1999 issue).

**Last new-build: August 2000** `STATED`. "Deliveries were steady throughout 2000, with the last (67027-030), arriving on August 1. By August 11, all 30 were accepted into traffic, allocated to Cardiff Canton" `[LITERATURE:https://www.railmagazine.com/news/fleet/2025/06/04/why-the-class-67s-have-been-running-on-borrowed-time-for-nearly-the-whole-of-their-lives]` (Pip Dunn, RAIL, 5 June 2025, from RAIL 1007, April 2024).

**Proposed pair: `retire_year=2000`, `retire_month=8`; month granularity, month-level `STATED`.** The month is the dated arrival of the final batch (1 August 2000) and full-fleet acceptance (11 August 2000). The build-completion month of 67027-67030 at Valencia precedes the shipment by weeks and is undated in the sources read, so a strict "last-built-month" reading is `ESTIMATE` 2000-06 or 2000-07; August 2000 is the last month of the class's new-buy window on any reading.

**Intro check.** `intro_year=2000`, `intro_month=2` `[CODE New working tree, 2026-12-02]` matches the first batch into traffic: six (67001/002/004/005/007/008) arrived at Newport on 20 February 2000, the first revenue working was 26 February 2000 and the first mail train 1 March 2000 (Dunn, RAIL, URL above). The first delivery of the class was 67003 on 6 October 1999 (Dunn, RAIL; RAIL's October 1999 report), so a first-delivery reading of the intro would give 1999-10.

**Two recorded conflicts.** (1) `New/trains/br-cl67.dat` carries a commented-out `#retire_year=2025` / `#retire_month=8` pair with no recorded basis `[CODE New working tree, 2026-12-02]`; under the Pakset Convention (Retire Date) the pair is 2000-08, and the meaning of the 2025 pair is an open question for the object's author. (2) Wikipedia's Class 67 article (read 2026-12-02) states that all 30 units had been delivered "by early 2000"; the RAIL account above is month-dated and internally consistent and is preferred; the difference is recorded, not resolved.

## BR Class 70 (GE PowerHaul PH37ACmi, Erie, Pennsylvania)

**Scope correction.** The brief's "20 built ... for GB Railfreight and Freightliner" is not what the sources show. Freightliner announced its order for 30 PH37ACmi locomotives in November 2007 `[LITERATURE:https://web.archive.org/web/20091111163048/http://www.railwaygazette.com/news/single-view/view/10/powerhaul-arrival-brings-ge-into-european-loco-market.html]` ("PowerHaul arrival brings GE into European loco market", Railway Gazette International, 9 November 2009). Twenty were built and numbered 70001-70020; 70012 was dropped during unloading on 5 January 2011 and returned to Erie; the second batch of 10 (70021-70030) was cancelled `[LITERATURE:https://www.mainlinediesels.net/index.php?nav=1000399&lang=en]` (MainlineDiesels.net fleet page "Akiem PowerHaul", read 2026-12-02). GB Railfreight trialled the Turkish-built demonstrator (70099) rather than buying the class (Wikipedia, "British Rail Class 70", read 2026-12-02, used as a search hint only). The class the pakset object models also includes the Colas Rail Class 70/8s (subclass designations: 70/0 = the Freightliner batch, 70/8 = the Colas batch; `New/trains/br-cl70.dat` carries Freightliner-green and Colas-Standard liveries `[CODE New working tree, 2026-12-02]`): 70801 (Turkish-built demonstrator), 70802-70810 (nine new builds) `[LITERATURE:https://www.railwaygazette.com/freight/2013/11/21/colas-rail-orders-10-ge-transportation-powerhaul-locomotives/]` ("Colas Rail orders 10 GE Transportation PowerHaul locomotives", Railway Gazette International, 21 November 2013; `STATED` for entry into service in 2014) `[LITERATURE:https://www.railexpress.co.uk/1844/colas-rail-70s/]` (Sarah Wilkinson, Rail Express, 20 August 2018: 70803/70805 unloaded 4 January 2014, 70806-70810 arrived April-May 2014), and 70811-70817 (seven more, ordered 2015-2016: MainlineDiesels.net gives 2016; Wikipedia, citing Robert Pritchard, *Today's Railways* No. 170, February 2016, gives 2015).

**Build period: 2009-2017** `STATED`. Construction of the first two at GE's Erie plant began in May 2009 and was completed two months later `[LITERATURE:https://railuk.com/rail-freight/freightliners-high-powered-transatlantic-partnership/]` ("Freightliner's high powered transatlantic partnership", Rail UK, 28 April 2011, from Tim Shakerley's IMechE presentation). RAIL's specification page gives "Built: 2009-2014 - General Electric, Erie, USA or TULOMSAS, Eskisehir, Turkey (70801)" for the 29 units then built (70001-70020 less 70012, 70801-70810) `[LITERATURE:https://www.railmagazine.com/trains/specifications/class-70]` (Richard Clinnick, RAIL, 17 October 2014). The works years of 70811-70817 are 2016-2017 `[LITERATURE:https://www.mainlinediesels.net/index.php?nav=1000586&lang=en]` (MainlineDiesels.net fleet page "Colas Rail PowerHaul", read 2026-12-02).

**Last new-build: April 2017** `STATED`. "The final four Class 70s on order for Colas Rail arrived in the UK early on April 18, Nos. 70814-17 being unloaded from the Atlantic Cartier at Seaforth, Liverpool, later that day" `[LITERATURE:https://www.railexpress.co.uk/1027/in-the-june-2017-issue-colas-rail-receives-final-four-class-70s-from-ge/]` (Sam Hewitt, Rail Express, 16 May 2017). 70817 is the last locomotive of the class.

**Proposed pair (whole class, as modelled): `retire_year=2017`, `retire_month=4`; month granularity, month-level `STATED`** (the last delivery month; the Erie build-completion month of 70817 is dated only to its 2017 works year, `ESTIMATE`). **Alternative-scope pair** if `BR-Class70` is intended to cover only the original Freightliner batch: `retire_year=2012`, `retire_month=2` `STATED` - "the first batch was completed with the arrival of units 70019 and 70020 in February 2012" (MainlineDiesels.net "Akiem PowerHaul", URL above; delivery period 11.2009-02.2012). The choice between the two pairs is a scope decision for the user; the whole-class pair follows the Pakset Convention (Retire Date) and the object's Colas livery.

**Intro check.** `intro_year=2009`, `intro_month=11` `[CODE New working tree, 2026-12-02]` matches the first delivery: 70001 and 70002 were unloaded at Newport on 7-8 November 2009 and unveiled on the dockside on 8 November (Railway Gazette International, 9 November 2009, URL above). Rail UK (28 April 2011) gives "December 2009" for the first arrivals; the dated arrival report is preferred.

## Note on BR Class 68 (Stadler UKLight, Valencia) - recorded, not recommended

**The brief's "20 built" understates the class: 34 locomotives (68001-68034) were built 2013-2017** `STATED`. UKLight is Stadler's product name for the Class 68 design. RAIL's specification page gives "Built: 2013-2017 - Vossloh at Valencia, Spain", numbers 68001-68032 `[LITERATURE:https://www.railmagazine.com/trains/specifications/class-68]` (Richard Clinnick, RAIL, 17 October 2014); the count of 34 and the builders split (Vossloh Espana 2013-2015, Stadler Rail Valencia 2016-2017) are Wikipedia-level (Wikipedia, "British Rail Class 68", read 2026-12-02). Orders: 15 announced 5 January 2012; an option for 10 taken up September 2014; a third order for 7 on 27 July 2015 through Beacon Rail Leasing `[LITERATURE:https://web.archive.org/web/20170204091125/http://www.railwaygazette.com/news/traction-rolling-stock/single-view/view/uk-and-italian-operators-order-vossloh-locomotives.html]` ("UK and Italian operators order Vossloh locomotives", Railway Gazette International, 28 July 2015). The order date of the final two (68033/68034) is `UNAVAILABLE` in the sources read.

**End of new-build: July 2017** `STATED`: "Newly unloaded Class 68 locos at Workington Docks on July 24 ... Nearest the camera is No. 68034 then Nos. 68032 and 68033" - the last three of the class, unloaded 24 July 2017 `[LITERATURE:https://www.railexpress.co.uk/1275/rail-express-september-2017-issue-all-drs-class-88s-commissioned/]` (Sam Hewitt, Rail Express, 15 August 2017; photograph Gordon Kirkby). If the user decides `New/trains/br-cl68.dat` needs a retire pair under the Pakset Convention (Retire Date), the candidate is `retire_year=2017`, `retire_month=7`, month granularity, month-level `STATED` (last deliveries; the build-completion month of 68032-68034 is undated in the sources read). The pakset object carries no retire field `[CODE New working tree, 2026-12-02]`.

## Gaps, access failures and routes

| Gap | Grade | Route |
|---|---|---|
| Build-completion month of Class 67 67027-67030 at Valencia | `ESTIMATE` 2000-06/07 (weeks before the 1 August 2000 delivery) | Alstom Valencia works records; EWS acceptance records; the 225 Group "Discover the Fleet - Class 67" fleet list PDF (fetch failed here: PDF content type) |
| Build-completion month of Class 70 70817 at Erie | `ESTIMATE` (2017 works year) | GE/Wabtec Erie works records; a 2017 build report in Railcolor News or Modern Railways |
| Order date of Class 68 68033/68034 | `UNAVAILABLE` | Stadler Rail Valencia or Beacon Rail order announcements; Platform 5, *British Railways Locomotives & Coaching Stock* (2018), p. 60 |
| Meaning of the commented-out `#retire_year=2025`/`#retire_month=8` pair in `New/trains/br-cl67.dat` | `UNAVAILABLE` | The object's author; the `New/` history of the file |
| Second Colas Class 70 order date (2015 or 2016) | conflict, immaterial to the proposed pairs | International Railway Journal, "GE delivers more class 70s to Colas Rail", 28 February 2017 (fetch returned HTTP 403) |

**Access failures recorded.** International Railway Journal, "GE delivers more class 70s to Colas Rail", 28 February 2017: fetch returned HTTP 403; the 2017 delivery sequence relied on above rests on the Rail Express report of 16 May 2017. The 225 Group "Discover the Fleet - Class 67 Locomotives" PDF: the fetch tool rejects PDF content; its per-loco build dates are not relied on.

**Register schema note.** The 20-column schema of `wear-rows-availability.csv` has no quantity for an end-of-production date; [cost-balancing/wear-rows-retire-dates](../cost-balancing/wear-rows-retire-dates.csv) uses the quantity values `new_build_window` and `new_build_end` and the area value `retire-date`, recorded here as a schema extension.


## Policy application (2026-12-02)

After this report, the user set the retire-date policy now recorded in
[objects/vehicle-fields](../objects/vehicle-fields.md): the actual out-of-production date
unless it would leave a gap, in which case a random one to four months after the replacement
class becomes available. Applied here:

| Object | Out of production (this report) | Replacement (named by the user) | Draw | APPLIED retire |
|---|---|---|---|---|
| `BR-Class67` | 2000-08 | BR-Class68 (intro 2014-09) | 2 months | **2014-11** |
| `BR-Class70` | 2017-04 | BR-Class99 (intro 2026-07) | 3 months | **2026-10** |

Draws from `random.seed(20261202)`, `randint(1, 4)` in class order. The commented-out
`#retire_year=2025` placeholder formerly in `br-cl67.dat` is removed as superseded; its
intent is unknown (recorded in the gaps table). `BR-Class68` carries no retire date under the
policy: it has no agreed replacement (the Class 93 is a candidate, undecided). The register CSV
above records the out-of-production evidence; the applied values are the policy values.
`[USER-DIRECTION:2026-12-02]`
