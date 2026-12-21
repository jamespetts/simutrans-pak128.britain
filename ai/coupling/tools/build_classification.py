"""Build the per-vehicle coupling classification for the 2026-12-20 pass.

Reads ai/temp/rail-inventory.csv (every rail Obj=vehicle in New/) and writes
New/ai/coupling/vehicle-classification.csv, one row per vehicle (including the new
converted and through-piped vehicles the pass creates), with the rule that produced it,
the evidence grade and the source. Scratch tool while the rules are prepared; the final
rules and the pass tooling are copied into New/ai/coupling/ once reviewed.
"""
import csv
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coupling_lib as cl  # noqa: E402
import heating_variants as hv  # noqa: E402

ROOT = cl.ROOT
OUT = os.path.join(ROOT, "New", "ai", "coupling", "vehicle-classification.csv")

V, SV, AIR, EP, CHAIN = "vacuum", "simple_vacuum", "air", "ep", "chain"
STEAM, ETS = "steam_heat", "electric_supply"

CO_WINDOWS = {
    "LNWR": [((1859, 1), (1881, 7), {CHAIN}), ((1881, 7), (1889, 8), {SV}), ((1889, 8), None, {V})],
    "GNR": [((1875, 5), (1885, 1), {SV}), ((1885, 1), None, {V})],
    "MR": [((1877, 1), None, {V})],
    "GWR": [((1880, 1), None, {V})],
    "LSWR": [((1883, 1), None, {V})],
    "LBSCR": [((1875, 1), None, {AIR})],
    "SECR": [((1883, 1), None, {V})],
    "GER": [((1882, 1), None, {AIR})],
    "NER": [((1878, 1), None, {AIR})],
    "NBR": [((1877, 1), None, {AIR})],
    "LTSR": [((1880, 1), None, {AIR})],
    "LYR": [((1881, 1), None, {V})],
    "HR": [((1885, 1), None, {V})],
    "MET": [((1866, 1), (1886, 1), {CHAIN}), ((1886, 1), (1898, 12), {SV}), ((1898, 12), None, {V})],
    "DISTRICT": [((1880, 1), None, {AIR})],
    "LMS": [((1923, 1), None, {V})],
    "LNER": [((1923, 1), None, {V})],
    "SR": [((1923, 1), None, {V})],
    "BR": [((1948, 1), None, {V})],
    "GENERIC": [((1875, 1), None, {V})],
    "FR": [((1893, 1), None, {V})],
}
# Grouping-era conversions of inherited Westinghouse-braked locomotives and tenders to dual
# brake (air and vacuum). Each gets a converted vehicle object and automatic overhaul upgrade.
GROUPING_CONVERSION = {
    "GER": ((1928, 1), "DERIVED", "Great Eastern: the LNER resolved in 1928 to standardise on the vacuum brake and dual-fitted some inherited Westinghouse-braked locomotives (documented examples include ex-GER F-4 and F-5 2-4-2Ts retaining Westinghouse pumps to 1939). The class list and date per class are not established; this model gives a dual-brake upgrade for every air-braked Great Eastern locomotive and tender in the pakset."),
    "LBSCR": ((1929, 11), "DERIVED", "London, Brighton & South Coast: the Southern added vacuum to inherited Westinghouse-braked stock, altering the inherited push-pull sets to vacuum between November 1929 and February 1930, and fitting vacuum in addition to Westinghouse to some locomotives (documented example preserved LBSCR A1X Fenchurch, fitted in 1925-27). The class list and date per class are not established; this model gives a dual-brake upgrade for every air-braked LBSCR locomotive and tender in the pakset, dated from the November 1929 push-pull conversion."),
}
CO_SRC = "New/ai/coupling/research-couplings.md; New/ai/coupling/research-couplers-round-2.md"
B1 = "New/ai/coupling/research-brakes.md"
B2 = "New/ai/coupling/research-brakes-round-2.md"
B3 = "New/ai/coupling/research-brakes-coaching-stock.md"
A1 = "New/ai/coupling/research-auxiliaries.md"
A2 = "New/ai/coupling/research-auxiliaries-round-2.md"
NG = "New/ai/coupling/research-narrow-gauge-trams-maglev.md"
U = {"ev_cpl": "UNAVAILABLE", "src_cpl": CO_SRC}


def windows_systems(co, intro, retire, is_loco):
    out = set()
    for start, end, systems in CO_WINDOWS.get(co, []):
        if start is not None and retire < start:
            continue
        if end is not None and intro >= end:
            continue
        out |= systems
    if is_loco and co == "MR" and retire >= (1875, 1):
        out |= {AIR}
    if is_loco and co == "HR":
        out |= {AIR}
    if is_loco and co == "LNER" and intro < (1935, 1):
        out |= {AIR}
    return out


def first_overlapping_system(co, intro, retire):
    """The first continuous-brake system in a sequential company rule that overlaps the object's dates.

    A base object declares the system it first carried; later systems are modelled by converted
    vehicles (so LNWR, GNR and MET objects do not declare sequential systems as if dual).
    """
    for start, end, systems in CO_WINDOWS.get(co, []):
        if start is not None and retire < start:
            continue
        if end is not None and intro >= end:
            continue
        return set(systems)
    return set()


def intro_system(co, intro):
    chosen = set()
    for start, end, systems in CO_WINDOWS.get(co, []):
        if start is not None and intro < start:
            continue
        if end is not None and intro >= end:
            continue
        chosen = set(systems)
    return chosen


CPL = {
    "draw": (["drawhook"], ["drawhook"], []),
    "drop": (["knuckle", "drawhook"], [], ["knuckle", "drawhook"]),
    "knuckle": (["knuckle"], ["knuckle"], []),
    "bsi": (["bsi"], ["bsi"], []),
    "tight": (["tightlock"], ["tightlock"], []),
    "dell": (["dellner"], ["dellner"], []),
    "scharf": (["scharfenberg"], ["scharfenberg"], []),
    "tube": (["tube_auto"], ["tube_auto"], []),
    "semi": (["semi"], ["semi"], []),
    "off": (["off_gauge"], ["off_gauge"], []),
    "tube+draw": (["tube_auto", "drawhook"], [], ["tube_auto", "drawhook"]),
    "none": ([], [], []),
}
RULES = []


def R(pat, **kw):
    RULES.append((re.compile(pat, re.I), kw))


def R0(pat, **kw):
    """A category that overrides a family rule; the most recently added R0 wins."""
    RULES.insert(0, (re.compile(pat, re.I), kw))


AUX_RULES = []


def AX(pat, aux, ev_aux, note="", src_aux=None, roles=None, name=False, name_pat=None):
    """Auxiliary-service classification override; the most recently added AX wins."""
    AUX_RULES.insert(0, (re.compile(pat, re.I), dict(
        aux=set(aux), ev_aux=ev_aux, note=note, src_aux=src_aux or A2,
        roles=set(roles) if roles else None, name=name,
        name_pat=re.compile(name_pat, re.I) if name_pat else None)))


def AX_STEMS(stems, aux, ev_aux, note="", src_aux=None, roles=None, name=False, name_pat=None):
    AX("^(?:%s)$" % "|".join(re.escape(s) for s in stems), aux, ev_aux, note,
       src_aux=src_aux, roles=roles, name=name, name_pat=name_pat)


# ---- updates from the class-level rows of research-brakes-round-2.md
R0(r"^br-cl74$", cpl="draw", sys={AIR, EP}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2,
   note="Class 74: air brake controller in each cab; high-level control and brake jumpers for working with electro-pneumatic multiple-unit stock (research-brakes-round-2); coupler not established.")
R0(r"^br-cl86$", cpl="draw", sys={V, AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Class 86: dual-braked (air and vacuum) with two exhausters.")
R0(r"^br-cl87$", cpl="draw", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Class 87: designed for hauling air-braked trains only.")
R0(r"^br-cl88$", cpl="draw", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Class 88: UIC 520 screw coupling; train air braking equipment.")
R0(r"^br-cl89$", cpl="draw", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Class 89: train brake type 'Air' in the preservation group's data table; coupler not established.")
R0(r"^br-cl90$", cpl="drop", sys={AIR, V}, aux={ETS}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, ev_aux="STATED", src_aux=A2,
   note="Class 90/0: 'Air train brakes' on one personal website, against the 1964 decision to dual-fit new locomotives and the vacuum-braked stock the class hauled. Sources conflict; both systems are declared.")
R0(r"^br-cl91$", cpl="drop", sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, ev_aux="STATED", src_aux=A2, note="Class 91: two-pipe automatic air brake on the InterCity 225 trainset.")
R0(r"^br-cl92$", cpl="draw", sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, ev_aux="STATED", src_aux=A2, note="Class 92: conventional two-pipe air system in 2019 service; the as-built configuration is not established.")
R0(r"^br-cl93$", cpl="draw", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Class 93: three-step Westcode brake in addition to a conventional two-pipe air brake.")
R0(r"^br-cl99$", cpl="draw", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Class 99: pneumatic brake system in the manufacturer's datasheet; coupler not established.")
R0(r"^lner-em1$", cpl="draw", sys={V, AIR}, aux={STEAM}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B2, ev_aux="STATED", src_aux=A2, note="LNER EM1 (Class 76): vacuum brake on the basic design; other design codes name dual brakes.")
R0(r"^lner-em2$", cpl="draw", sys={V}, aux={STEAM}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, ev_aux="STATED", src_aux=A2, note="LNER EM2 (Class 77): vacuum as built, inferred from its later replacement.")
R0(r"^ner-es1$", cpl="draw", sys={AIR}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B2, note="NER ES1: Westinghouse air brakes.")
R0(r"^ner-(ee1|ef1)$", cpl="draw", sys={AIR}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="NER electric locomotives: not established for these two classes; Westinghouse air assigned from the North Eastern's company practice.")
R0(r"^(met-camelback-loco|met-bth-loco|met-vickers)$", cpl="draw", sys={AIR, V}, role="powered", ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2,
   note="Metropolitan electric locomotives with both vacuum and pressure brakes for the old and new stocks.")
R0(r"^district-electric-loco$", cpl="tube+draw", sys={AIR, V}, role="powered", ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2,
   note="District electric locomotive: air brake for District trains and vacuum brake for main-line trains from one pump and main reservoir.")
R0(r"^clr-loco$", cpl="draw", sys={AIR}, role="powered", ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="Central London electric locomotive: Westinghouse air brakes (1900 trade journal).")
R0(r"^br-141$", unit=True, cpl="tight", cpl_in="semi", cpl_alt=("bsi", "semi"), name_alt=r"^br-141-1", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2,
   note="Class 141: Tightlock outer and bar inner as built (the br-141-0 objects); BSI Compact outer from 1988-89 (the br-141-1 objects). Air as built; electro-pneumatic control after the upgrade.")
for _pat in (r"^br-(142|144|150|153|156|158|159|165|166|170)$",):
    R0(_pat, unit=True, cpl="bsi", cpl_in="bsi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="'Brake type: Air EP' on each archived data page.")
R0(r"^br-172", unit=True, cpl="dell", cpl_in="semi", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="'Brake type: Air' on a page written before delivery; coupler not established.")
R0(r"^br-175$", unit=True, cpl="scharf", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Westinghouse Westcode brakes; electro-pneumatic control assigned from the system name.")
R0(r"^br-180$", unit=True, cpl="scharf", cpl_in="semi", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="'Brake type: Air' on the archived data page.")
R0(r"^br-185$", unit=True, cpl="dell", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Dellner couplers; brake controls by Westinghouse, system not established.")
R0(r"^br-195$", unit=True, cpl="dell", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Knorr Bremse EP2002 electro-pneumatic brake control system.")
for _pat in (r"^br-(220|221|222)$",):
    R0(_pat, unit=True, cpl="dell", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="'Brake type: Air, EP rheostatic' and 'Air, EP regenerative' on the archived data pages.")
R0(r"^br-307$", unit=True, cpl="drop", cpl_in="knuckle", sys={AIR, EP}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="Air with electro-pneumatic control as built, with the automatic air brake retained; couplers not established.")
for _pat in (r"^br-(313|314|315|317|318|319|320|321|323)$",):
    R0(_pat, unit=True, cpl="tight", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Air with Westcode electro-pneumatic control on the class data pages.")
R0(r"^br-325$", unit=True, cpl="drop", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Drophead buckeye at the cab ends, bar couplers between vehicles; air with Westcode control.")
for _pat in (r"^br-(332|334|357|360|365|373|375|375-dual-voltage|390)$",):
    R0(_pat, unit=True, cpl="dell", cpl_in="semi", sys={AIR}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B2,
       note="'Air' (regenerative or rheostatic variants) on the class data pages; electro-pneumatic control is not stated.")
R0(r"^br-333$", unit=True, cpl="dell", cpl_in="semi", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Dellner type 10 at the cab ends; 'Air' on the class data page.")
R0(r"^br-370$", unit=True, cpl="scharf", cpl_in="semi", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="'Brake type: Air/hydraukanic' on the archived data page; coupler not established.")
for _pat in (r"^br-(450|465)$",):
    R0(_pat, unit=True, cpl="tight", cpl_in="semi", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Disc and rheostatic braking; the control type is not stated.")
R0(r"^br-410\[cep\]$", unit=True, cpl="drop", cpl_in="knuckle", sys={AIR, EP}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="Electro-pneumatic brake with the automatic air brake; couplers not established for the 4-CEP.")
R0(r"^br-414\[hap\]$", unit=True, cpl="drop", cpl_in="knuckle", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Electro-pneumatic brake with the automatic air brake.")
R0(r"^br-415\[epb\]$", unit=True, cpl="drop", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Electro-pneumatic brake with the automatic air brake.")
R0(r"^br-419$", cpl="drop", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Westinghouse automatic air brake supplemented by the electro-pneumatic brake.")
for _pat in (r"^br-(421\[cig\]|423)$",):
    R0(_pat, unit=True, cpl="drop", cpl_in="knuckle", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Electro-pneumatic brake with the automatic air brake.")
R0(r"^br-430\[rep\]$", unit=True, cpl="drop", cpl_in="knuckle", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Electro-pneumatic brake with the automatic air brake.")
R0(r"^br-442$", unit=True, cpl="drop", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Automatic air system overlaying the electro-pneumatic brake.")
R0(r"^br-489-glv-ic$", cpl="drop", sys={AIR, EP}, aux={ETS}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, ev_aux="STATED", src_aux=A2, note="Converted from Class 414 driving motor coaches with the brake controller retained.")
R0(r"^br-491\[tc\]$", unit=True, cpl="drop", cpl_in="knuckle", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Fitted with air and electro-pneumatic braking on new bogies.")
R0(r"^br-499$", cpl="drop", sys={AIR, EP}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Converted to air and electro-pneumatic braking in 1968.")
R0(r"^br-506$", unit=True, cpl="draw", cpl_in="semi", sys={AIR, EP}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="Electro-pneumatic brakes as on the Shenfield stock; coupler not established.")
R0(r"^sr-404\[cor\]$", unit=True, cpl="draw", cpl_in="semi", sys={AIR, EP}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="Westinghouse air brakes with English Electric electro-pneumatic control; cab-end coupler not established.")
R0(r"^sr-5-bel$", unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="Westinghouse automatic air brake; cab-end coupler not established.")
R0(r"^sr-6-pan$", unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Westinghouse automatic air brake; side buffers with a drawhook from a works photograph caption.")
R0(r"^sr-augmentation-trailers$", unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="Converted from vacuum to the quick-acting air system of the three-car motor units.")
R0(r"^lor-emu$", unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="'All trains are fitted with the Westinghouse brake, which operates blocks on all the wheels of the train' (1898); coupler not established.")
R0(r"^lyr-emu$", unit=True, cpl="knuckle", cpl_in="knuckle", sys={V}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="American pattern buckeye couplings without buffers; the 1904 cars braked by vacuum, the 1913 cars are not established.")
R0(r"^msja-emu$", unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="'The Westinghouse brake system is employed' (1931); coupler not established.")
R0(r"^lswr-emu$", unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Westinghouse air brakes on the 1913-16 electric trains.")
R0(r"^ner-tyneside-emu$", unit=True, cpl="tube", cpl_in="tube", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Cowhead couplers; Westinghouse brake in a compilation without attribution.")
for _pat in (r"^district-(bcd|e)-stock$",):
    R0(_pat, unit=True, cpl="tube", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B1 + "; " + B2, aux={ETS}, ev_aux="STATED", src_aux=A2, note="Westinghouse air brake.")
R0(r"^district-f-stock$", unit=True, cpl="tube", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, aux={ETS}, ev_aux="STATED", src_aux=A2, note="Westinghouse air brake; electro-pneumatic brakes fitted to the whole fleet between 1928 and 1930.")
R0(r"^district-(g|klmn)-stock$", unit=True, cpl="tube", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, aux={ETS}, ev_aux="STATED", src_aux=A2, note="Westinghouse air brake; electro-pneumatic under the Q stock programme.")
for _pat in (r"^lul-(op|r|a|c|d|s)-stock$",):
    R0(_pat, unit=True, cpl="tube", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2,
       note="Westinghouse automatic air with electro-pneumatic control, standard on surface stock built after 1929.")
R0(r"^met-mv-stock$", unit=True, cpl="tube", sys={V, AIR}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B2, aux={ETS}, ev_aux="STATED", src_aux=A2,
   note="The MV trains were vacuum braked and converted to Westinghouse air by 1935.")
for _pat in (r"^met-(1905-gate|1913-circle|1921-circle|motor-third)$",):
    R0(_pat, unit=True, cpl="tube", sys={AIR}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B2, aux={ETS}, ev_aux="STATED", src_aux=A2,
       note="Westinghouse air brake came in with the Metropolitan's electric stock.")
for _pat in (r"^met-(1905-gate|1913-circle|1921-circle|motor-third|mv-stock)$",):
    pass
R0(r"^dlr-(p86|b92|b07)$", unit=True, cpl="tube", sys=set(), ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2,
   note="Self-contained articulated units with a friction air brake and electro-dynamic braking; no train pipe between units is established, so no brake category is declared.")
R0(r"^quarrymens-carriage$", cpl="off", sys={V}, role="fitted", name_fit=r"^quarrymens-carriage-glazed$", ev_cpl="STATED", src_cpl=NG, ev="STATED", src=B2,
   note="The glazed variety has a vacuum cylinder; 'Vacuum brakes are fitted to every carriage' (c. 1925) on the Ffestiniog.")


# ---- reconciliation with the completed research-brakes-round-2.md (2026-12-20)
R0(r"^br-cl(15|16|17|21|28|29)$", cpl="draw", sys={V}, ev="DERIVED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Vacuum as built on the database's per-locomotive pages.")
R0(r"^br-cl09$", cpl="draw", sys={V, AIR}, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Vacuum as built; air brakes fitted to 28 locomotives in 1968-1973.")
R0(r"^br-cl20$", cpl="draw", sys={V, AIR}, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Vacuum train brake with an air-braked locomotive as built; air brakes fitted to 17 locomotives in 1971-1976.")
R0(r"^br-cl24$", cpl="draw", sys={V}, ev="STATED", src=B2, aux={STEAM}, ev_aux="DERIVED", src_aux=A2, note="Vacuum as built; steam-heating boiler on part of the class.")
R0(r"^br-cl26$", cpl="draw", sys={V}, ev="STATED", src=B2, aux={STEAM}, ev_aux="DERIVED", src_aux=A2, note="Vacuum as built; steam-heating boiler on part of the class.")
R0(r"^br-cl42$", cpl="draw", sys={V}, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Vacuum as built.")
R0(r"^br-cl27$", cpl="draw", sys={V, AIR}, ev="DERIVED", src=B2, aux={STEAM}, ev_aux="DERIVED", src_aux=A2, note="Vacuum as built on per-locomotive samples; air brakes fitted to 8 locomotives in 1971-1973.")
R0(r"^br-cl(30|31|40)$", cpl="draw", sys={V, AIR}, ev="DERIVED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Vacuum as built on per-locomotive samples; air brakes fitted to part of each class between 1968 and 1977.")
R0(r"^br-cl35$", cpl="draw", sys={V}, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Vacuum; one hobby table only.")
R0(r"^br-cl37$", cpl="draw", sys={V, AIR}, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Vacuum as built; all Class 37s were later converted to dual braking.")
R0(r"^br-cl41$", cpl="draw", sys={V}, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Vacuum train brake, with the locomotive's air brake worked in proportion.")
R0(r"^br-cl43$", cpl=("semi", "knuckle"), sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, ev_aux="STATED", src_aux=A2,
   note="Class 43 power car: Alliance coupler at the inner end; the cab end has a connection point used with a coupling bar. Two-pipe automatic air brake on the InterCity 125. The power car supplies its own rake.")
R0(r"^br-cl45$", cpl="draw", sys={V, AIR}, ev="STATED", src=B2, aux={STEAM}, ev_aux="DERIVED", src_aux=A2, note="Vacuum as built; dual fitted across the class between 1967 and 1976. Steam-heating boiler on part of the class.")
R0(r"^br-cl47$", cpl="draw", sys={V, AIR}, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Mixed as built (some vacuum, some dual); the vacuum-only locomotives were later given dual brakes. Sources conflict.")
R0(r"^br-cl52$", cpl="draw", sys={V, AIR}, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Vacuum as built; conversion to dual air brakes followed, with sources differing on the number converted.")
R0(r"^br-cl56$", cpl="draw", sys={AIR}, ev="DERIVED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Air as built on the database's locomotive pages.")
R0(r"^br-cl57$", cpl="draw", sys={AIR}, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Air; one hobby table only.")
R0(r"^br-cl58$", cpl="draw", sys={AIR}, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Air: freight-only locomotives with no vacuum brake option.")
R0(r"^br-cl60$", cpl="draw", sys={AIR}, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Air only; hobby pages.")
R0(r"^br-cl67$", cpl="drop", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Swinghead coupler; air brake as on the Class 66. Hobby table and magazine.")
R0(r"^br-cl68$", cpl="draw", sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, ev_aux="STATED", src_aux=A2, note="UIC 520 screw coupling; air brake; 900 V DC train supply for Mk5A coaches.")
R0(r"^br-cl(69|70)$", cpl="draw", sys={AIR}, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Class 69 retains the Class 56 air brake system; Class 70 is air-braked.")
R0(r"^met-bth-loco$", cpl="draw", sys={AIR, V}, role="powered", ev="ESTIMATE", src=B2, note="Dual brakes reported on a model-railway page quoting a hobby site; the match of file to locomotive is not established.")
R0(r"^sr-1-co-co-1$", cpl="draw", sys={V}, ev="STATED", src=B2, note="Vacuum train brake.")
R0(r"^lms-10000$", cpl="draw", sys={V}, ev="STATED", src=B2, note="Vacuum brakes in the builder's 1951 booklet.")
R0(r"^met-bogie$", cpl="draw", sys={V}, ev="DERIVED", src=B2, note="Metropolitan steam-era carriage of 1898: automatic vacuum.")
R0(r"^met-dreadnought$", cpl="draw", sys={V}, aux={STEAM, ETS}, ev="STATED", src=B2, ev_aux="STATED", src_aux=A2, note="Metropolitan Dreadnought coaches with two 18-inch vacuum brake cylinders. Steam heating as built in 1910; electric heaters installed in 1921.")
R0(r"^met-push-pull$", cpl="draw", sys={V}, ev="DERIVED", src=B2, note="Metropolitan push-pull set: automatic vacuum.")
R0(r"^met-jubilee$", cpl="draw", co="MET", base=True, ev="DERIVED", src=B1 + "; " + B2,
   note="Metropolitan steam-era carriage of 1887: simple vacuum on the company window from 1886, with an automatic-vacuum conversion by December 1898; the two reports differ on the changeover.")
R0(r"^br-141$", unit=True, cpl="tight", cpl_in="semi", cpl_alt=("bsi", "semi"), name_alt=r"^br-141-1", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2,
   alt_by_name=[(r"^br-141-1", {AIR, EP}, "ESTIMATE", "Air as built; electro-pneumatic control after the 1988-89 upgrade is not defined on the data page.")],
   note="Class 141: Tightlock outer and bar inner as built (the br-141-0 objects); BSI Compact outer from 1988-89 (the br-141-1 objects). Air as built.")
R0(r"^br-317$", unit=True, cpl="tight", cpl_in="semi", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Tightlock couplers at the cab ends; the data page gives 'Air' for the class.")
R0(r"^br-419$", cpl="drop", sys={AIR, V, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Class 419 motor luggage van: Westinghouse automatic air brake with the electro-pneumatic brake, and vacuum exhausters and hoses for marshalling in vacuum-braked sets.")
R0(r"^br-430\[rep\]$", unit=True, cpl="drop", cpl_in="knuckle", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Class 430: drophead buckeye with retractable buffers at the unit ends, fixed-head coupler inside; electro-pneumatic brake with Westinghouse automatic air.")
R0(r"^tyne-wear-cl994$", unit=True, cpl="bsi", cpl_in="bsi", sys=set(), ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2,
   note="Self-contained Metrocars with rheostatic, electro-pneumatic disc and track brakes; no train pipe between cars is stated, so no brake category is declared.")
R0(r"^br-175$", unit=True, cpl="scharf", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Westinghouse Westcode brakes.")
R0(r"^br-mk1-pullman$", cpl="drop", sys={V}, aux={STEAM, ETS}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Mk1 Pullman cars: drophead buckeye both ends; automatic vacuum as built (PCS Special Edition No. 13; BRB 1967); air brake fitted from 1970 and dual by 1971-75, after the pakset retire date; steam heating as built, dual heating from 1968-75.")
R0(r"^br-mk1-sub", cpl="draw", sys={V}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B3, aux={STEAM}, ev_aux="STATED", src_aux=B3, note="Mk1 non-gangwayed suburban stock: screw couplings with ordinary buffers on one forum statement; automatic vacuum as built on the SEmG non-gangwayed Mark 1 tables; steam heating (SH) as built in SEmG Vol. 1 for the non-gangwayed composite and second classes; exact diagram-to-object mapping not established.")
R0(r"^br-mk1-rb$", cpl="drop", sys={V}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B3, aux={STEAM, ETS}, ev_aux="STATED", src_aux=A2 + "; " + B3, note="Mk1 restaurant buffet: drophead buckeye both ends; automatic vacuum as built (SEmG Vol. 1); later some air-braked; steam heating as built (SEmG Vol. 1 SH code); electric heating on converted vehicles (research-auxiliaries-round-2).")
R0(r"^br-mk2a-", cpl="drop", sys={AIR}, aux={STEAM, ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Mk2a: drophead buckeye both ends; automatic air as built from the Mark IIa introduction in late 1967 (RCTS 2024 Introduction; SEmG Vol. 1); dual heating. The pakset intro date of 1964 precedes the historical Mark IIa.")
R0(r"^br-mk2-(bfk|bso|fo|rfb|to|tsot)$", cpl="drop", sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="DERIVED", src=B3, ev_aux="STATED", src_aux=A2,
   note="Generic Mk2 of 1973-77: drophead buckeye both ends; electric heating. No lot or batch is named; the pakset dates fall after the late-1967 Mark IIa air-brake introduction, so automatic air is derived from the Mark IIa-onward rule; the early Mark 2 batches were vacuum as built and the identity of these generic objects is not established.")
R0(r"^br-mk2-dbso$", cpl=("drop", "draw"), sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="DERIVED", src=B3, ev_aux="STATED", src_aux=A2,
   note="Mk2 driving brake second open: drawhook at the cab end, drophead buckeye at the other; converted from 1974-built Mark 2F BSO, air-braked from the Mark IIa change, so air is derived; no source names the DBSO brake directly.")
R0(r"^br-mk2-pullman$", cpl="drop", sys={V}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B3, aux={ETS}, ev_aux="STATED", src_aux=B3, note="Mk2 Pullman cars of 1966-77: drophead buckeye both ends (coupling research); automatic vacuum as built (PCS Special Edition No. 9: 1966 vacuum only); air brakes fitted Autumn 1986, after the pakset retirement; 800 V AC train heating supply from the locomotive. The removal of the vacuum brake in 1986 is not established.")
R0(r"^br-mk3-(fo|tfrb|tfrb-pullman|trb|tso)$", cpl="drop", sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Locomotive-hauled Mk3 and Mk3a: drophead buckeye both ends; two-pipe automatic air as built (BREL Mark 3 reference; FRA report); no vacuum or dual fitting found; electric heating.")
R0(r"^br-mk3-dvt$", cpl=("drop", "draw"), sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="DERIVED", src=B3, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2,
   note="Mk3 driving van trailer: drophead buckeye at the gangwayed end; the cab end is a drawhook on a first-hand inspection, against the 1996 Code of Practice's 'both ends'. Automatic air derived from the Mark 3 family two-pipe system and the NZA TOPS brake-type code A; no first-hand DVT-specific brake source found.")
R0(r"^br-mk4-(fo|rsb|tso)$", cpl="semi", sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Mk4: Tightlock couplers that are not compatible with the electric multiple-unit type; two-pipe automatic air as built (Watts 1989; FRA report); electric heating.")
R0(r"^br-mk4-dvt$", cpl=("draw", "semi"), sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Mk4 driving van trailer: drawhook at the cab end, Mk4 Tightlock at the inner end; two-pipe automatic air as built with Westinghouse DW3 brake control unit (Watts 1989; FRA report).")
R0(r"^pullman-(vestibule|vestibule-12-wheel|elliptical-8-wheel|1908)$", sys={AIR}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B3, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="LBSCR Pullman cars: Westinghouse automatic air derived from LBSCR company practice (Our Home Railways describes the retained Westinghouse compressed-air brake; Engineering 1878 title); stated for the named LBSCR Pullman car 'Duchess of Norfolk' and derived for the other objects; no car-specific brake source for the 1888/1899 cars; the 8-wheel object is a shortened 1908 type.")
R0(r"^pullman-k-type$", sys={V}, aux={STEAM}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Type K 4-wheel-bogie Pullman cars: vacuum stated for the 1926-28 cars (five PCS car histories; 1928 NRM Vacuum Brake Fittings drawings); the file starts in 1923 and 1923 12-wheel H-type cars sampled were air and vacuum, but the object has four axles and files as Type K; steam heating.")
R0(r"^pullman-(1928|1951)$", cpl="drop", sys={V}, aux={STEAM}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Pullman cars with steam heating; automatic coupling as on the LNER and Southern stock of the period; vacuum stated for 1928 cars 67 and 68 and 1928 vacuum brake drawings (PCS; NRM), and for the 1951 orders 8894/8895/8946 (NRM drawings; BRB 1967); preservation-era air conversions are not as-built.")
R0(r"^ner-tyne-petrol-electric-railcar$", cpl="draw", sys={AIR}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B2, note="North Eastern petrol-electric railcar with a Westinghouse air brake.")
R0(r"^whr-(open|brake|buffet)$", cpl="off", sys={V, AIR}, role="fitted", ev_cpl="STATED", src_cpl=NG, ev="ESTIMATE", src=NG + "; " + B2,
   note="The two research reports conflict: 'Vacuum brakes are fitted to every carriage' (c. 1925) against a Westinghouse air brake of 1892-96 with some dual-fitted vehicles in 1921-24. Both systems are declared.")

# ---- Southern electric multiple units: Westinghouse automatic air (round 2) and the 4-DD electro-pneumatic fit
R0(r"^sr-(2-nol|2hal|3sub|4-lav|401\[bil\]|bullied-4-sub)$", unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2,
   note="Southern electric multiple unit: Westinghouse automatic air brake (research-brakes-round-2); central drawhook with side buffers at the cab ends and close coupling inside.")
R0(r"^sr-404\[cor\]$", unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2,
   note="Southern 4-COR: Westinghouse automatic air brake; the electro-pneumatic equipment named in the source is traction control, not the brake (research-brakes-round-2 correction).")
R0(r"^sr-bullied-4dd$", unit=True, cpl="draw", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B1 + "; " + B2,
   note="Bulleid 4-DD: screw couplings with side buffers at the unit ends, centre buffer and three-link chain between vehicles; Westinghouse automatic air brake with electro-pneumatic control from 1949.")
R0(r"^sr-cc$", cpl="draw", role="powered", sys={V}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, aux={STEAM}, ev_aux="ESTIMATE", src_aux=A2,
   note="Southern Railway CC (Bulleid/Raworth, later Class 70): air brake on the locomotive only and vacuum brake on the train; two Reavell vacuum exhausters; the locomotive brake equipment was stated not to be available for the usual Westinghouse automatic brake on Westinghouse-fitted trains (Lynes and Simmons, J. Instn Loco. Engrs. 34 (1944), 345-395, discussion at steamindex.com/people/cox.htm; Table 4 of the Class 70 study gives Air on Loco / Vacuum on train). Steam-heat generator reported by the RCTS with a caveat; identification [UNVERIFIED].")

# ---- Auxiliary-service classification overrides (research-auxiliaries-round-2.md family table)
AX(r"^sr-", {STEAM}, "DERIVED", "Southern Railway steam locomotives and tenders: steam heating from 1924 (company-level; Eastleigh tender drawings).", roles=("powered", "tender"))
AX(r"^lbscr-", set(), "UNAVAILABLE", "Steam heating apparatus not established for this class; the Brighton Works drawing B6928 of 1908 names Class H (LBSCR-H1) only.", roles=("powered", "tender"))
AX(r"^gwr-(railmotor|pr-railcar|gloucester-railcar|gloucester-parcel-railcar|swindon-railcar|swindon-twinset|railcar-parcels)$", set(), "UNAVAILABLE", "Steam heating not established for Great Western railmotors and railcars (research-auxiliaries-round-2 family table).")
AX(r"^br-(2mt-tank|4mt-tank|4mt-2-6-0|4mt-4-6-0|5mt|8p)$", set(), "UNAVAILABLE", "Steam heating apparatus not established for this class; class-level evidence in research-auxiliaries-round-2 covers BR-7MT only.")
AX(r"^lbscr-h1$", {STEAM}, "DERIVED", "Brighton Works drawing B6928 of 1908, 'Steam Heating Arrangement, Class H' (LBSCR H1 class; company-level).")
AX(r"^gwr-hawksworth-non-corridor-brake-(front|rear)$", {STEAM}, "STATED", "Steam through pipe on the 1949 brake third (Swindon drawing 'steam heating, train pipe: non-corridor brake 3rd class carriage', 1949/04); other vehicles in the family not established.", name=True)
AX(r"^lnwr-(42ft-cor|50ft-cor|57ft-cor|60ft-6in-diner|60ft-6in-diner-non-clerestory|dining-twin)$", {STEAM}, "STATED", "London & North Western corridor and dining stock: steam heating from 1905 (company-level; Wolverton drawing 8425 of 1905).")
AX(r"^lnwr-(42ft-non-cor|45ft-non-cor-lav|45ft-full-brake|50ft-full-brake|50ft-non-cor-arc|50ft-non-cor-eliptical|54ft-non-cor|57ft-non-cor-lav|57ft-non-cor)$", {STEAM}, "STATED", "Steam through pipe on London & North Western guards vans and brake vehicles (Wolverton drawing 5705 of 1900 for guards vans); the vehicle carries the pipe and is not itself heated.", name_pat=r"(?:brake|guard)")
AX(r"^mr-(31ft-clerestory-carriages|33ft-6-clerestory-carriages|45ft-clerestory-carriages|48ft-clerestory-carriages|48ft-clerestory-corridor-carriages|60ft-clerestory-carriages|48ft-arc-carriages|50ft-arc-carriages|54ft-clerestory-carriages|54ft-clerestory-corridor-carriages|54ft-eliptical-carriages|54ft-eliptical-corridor-carriages|65ft-clerestory-dining|65ft-eliptical-dining)$", {STEAM}, "STATED", "Midland Railway clerestory and arc stock: steam heating from 1902 (company-level; 1902 joint drawing and 1914-1915 Plaistow drawings).")
AX(r"^teak-clerestory-", {STEAM}, "STATED", "Great Eastern clerestory stock: steam heating from 1904 on the main line and 1910 for new main-line stock (company-level).")
AX(r"^gnr-(clerestory-cor|howlden-bogie|gresley-cor|non-cor-elliptical|suburban-4wheel)$", {STEAM}, "STATED", "Great Northern corridor and main-line stock: steam heating from 1911 (company-level).")
AX_STEMS(["br-cl37", "br-cl40", "br-cl42"], {STEAM}, "DERIVED", "Steam-heating boiler fitted to part of the class (RCTS list; research-auxiliaries-round-2 family table).")
AX_STEMS(["br-cl21", "br-cl28", "br-cl29", "br-cl31", "br-cl35", "br-cl41", "br-cl52", "br-cl55"], {STEAM}, "STATED", "Steam-heating boiler fitted to the whole class as built (RCTS list of locomotives fitted with steam heat generators).")
AX_STEMS(["br-cl45", "br-cl47"], {STEAM, ETS}, "DERIVED", "Steam-heating boiler on part of the class as built; electric train supply fitted to converted locomotives (Classes 45/1 and 47/4) (research-auxiliaries-round-2 family table).")
AX_STEMS(["br-cl33", "br-cl71", "br-cl73", "br-cl74", "br-cl81", "br-cl83", "br-cl85", "br-cl86", "br-cl87"], {ETS}, "STATED", "Electric train heating fitted from new (Model Rail article; research-auxiliaries-round-2 section 3.3).")
AX(r"^br-cl67$", {ETS}, "STATED", "Class 67 supplied up to 300 hp for train heating and air-conditioning (research-auxiliaries-round-2 section 3.3).")
AX(r"^br-499$", {ETS}, "ESTIMATE", "Through-wired electric train supply on the pakset comment (electric through, not heated); no independent source found.")
AX_STEMS(["1890-tube-stock", "1898-tube-stock", "1900-tube-stock", "1906-tube-stock", "1906-tube-stock-airdoor", "1914-tube-stock", "1915-tube-stock", "1923-tube-stock-orig", "1938-tube-stock", "1940-wc-stock", "1959-tube-stock", "1967-tube-stock", "1973-tube-stock", "1983-tube-stock", "1992-tube-stock-LU", "1995-tube-stock", "2009-tube-stock", "br-cl483", "br-cl485"], {ETS}, "STATED", "Electric heating supplied from the traction supply within the unit (London Underground tube and surface stock; company-level).")
AX_STEMS(["sr-2-nol", "sr-2hal", "sr-3sub", "sr-4-lav", "sr-401[bil]", "sr-404[cor]", "sr-5-bel", "sr-6-pan", "sr-bullied-4-sub", "sr-bullied-4dd", "br-310", "br-312", "br-410[cep]", "br-414[hap]", "br-415[epb]", "br-421[cig]", "br-423", "br-430[rep]", "br-442", "br-444", "br-450", "br-455", "br-456", "br-458", "br-460", "br-465", "br-501", "br-506", "br-507"], {ETS}, "STATED", "Electric train heating supplied from the traction supply within the unit (Southern Region pattern; research-auxiliaries-round-2 family table).")
AX(r"^sr-cc$", {STEAM}, "ESTIMATE", "Southern Railway CC electric locomotive: steam-heat generator reported by the RCTS with a caveat; identification of the class is [UNVERIFIED].")
AX(r"^sr-1-co-co-1$", set(), "UNAVAILABLE", "Not in the RCTS list of locomotives fitted with steam heat generators; no electric train supply source found (research-auxiliaries-round-2).")


TRAM_SPEC = dict(cpl="off", sys=set(), role="powered", ev_cpl="UNAVAILABLE", src_cpl=NG, ev="UNAVAILABLE", src=NG,
                 note="Trams and tram-trains brake on the vehicle (hand wheel, magnetic track brake, air); no through-train brake pipe is established for the pakset's tram objects.")

# ============================================================ London Underground
for pat in (r"^(1938|1959|1967|1973|1983|1995|2009)-tube-stock$|^1940-wc-stock$|^1992-tube-stock-LU$",
            r"^(lul-(a|c|d|op|r|s)-stock|br-cl483|br-cl485)$"):
    R(pat, unit=True, cpl="tube", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B1 + "; " + B2,
      note="Underground stock from 1936 carries Wedgelock couplers and electro-pneumatic brakes integrated with the Westinghouse air brake.")
R(r"^(1890|1898|1900|1906|1914|1915)-tube-stock$|^1906-tube-stock-airdoor$|^1923-tube-stock-orig$", unit=True, cpl="tube", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B1 + "; " + B2,
  note="Pre-1936 Underground stock: Westinghouse air brake as built; earlier stocks were converted to electro-pneumatic by 1940, after most of these objects retire.")
R(r"^lul-s-stock$", unit=True, cpl="tube", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, aux={ETS}, ev_aux="STATED", src_aux=A2, note="Self-contained heating.")
R(r"^dlr-b(92|07)$", unit=True, cpl="scharf", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Docklands Light Railway 1992 and 2007 series use Scharfenberg couplers.")
R(r"^dlr-p86$", unit=True, cpl="tube", sys={AIR, EP}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Automatic coupler between vehicles; the make is not established, so the Underground and early electric automatic coupler category is used.")
R(r"^district-electric-loco$", cpl="tube+draw", sys={AIR}, role="powered", ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B1, note="Ward coupler and a standard British screw coupler with side buffers.")
for pat in (r"^district-(a|bcd|e|f|g|klmn)-stock$",):
    R(pat, unit=True, cpl="tube", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B1, aux={ETS}, ev_aux="STATED", src_aux=A2, note="Ward or Van Dorn automatic couplers before 1936; heating from the traction supply.")
R(r"^district-4-wheel$", co="DISTRICT", ev_cpl="DERIVED", ev="DERIVED", src=B1, note="Westinghouse air brake from company level (1885).")
R(r"^met-ashbury-1863$", cpl="draw", sys={SV}, role="fitted", ev_cpl="DERIVED", ev="STATED", src=B1, note="Smith's simple vacuum brake in 1886; automatic vacuum by December 1898, after the pakset object retires.")
R(r"^met-jubilee$", co="MET", ev_cpl="DERIVED", ev="DERIVED", src=B1, note="Metropolitan steam-era carriages: simple vacuum from 1886, automatic vacuum by December 1898.")
R(r"^met-bogie$", co="MET", ev_cpl="DERIVED", ev="DERIVED", src=B1, note="Metropolitan steam-era carriage of 1898.")
R(r"^met-dreadnought$", co="MET", ev_cpl="DERIVED", ev="DERIVED", src=B1, aux={STEAM, ETS}, ev_aux="STATED", src_aux=A2, note="Steam heating as built in 1910; electric heaters installed in 1921.")
R(r"^met-push-pull$", co="MET", ev_cpl="DERIVED", ev="DERIVED", src=B1, note="Push-pull set on the Metropolitan; simple vacuum then automatic vacuum.")
for pat in (r"^met-(1905-gate|1913-circle|1921-circle|motor-third|mv-stock)$", r"^watford-joint-stock$"):
    R(pat, unit=True, cpl="tube", sys={AIR}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B1, aux={ETS}, ev_aux="STATED", src_aux=A2, note="Metropolitan electric stock: Westinghouse air brake; heating from the power train lines.")
R(r"^met-(a|b|c|e|f|g|h|k)-class$", cpl="draw", co="MET", base=True, role="powered", ev_cpl="DERIVED", ev="DERIVED", src=B2, aux={STEAM}, ev_aux="STATED", src_aux=A2, note="Metropolitan steam locomotives supplied steam to the Dreadnought trains north of Harrow.")
R(r"^met-burnett-tank$", cpl="draw", co="MET", role="powered", ev_cpl="DERIVED", ev="DERIVED", src=B2, note="Metropolitan steam locomotive; no heating evidence.")
R(r"^(met-(bth-loco|camelback-loco|vickers)|clr-loco)$", cpl="draw", sys={AIR}, role="powered", ev_cpl="ESTIMATE", ev="ESTIMATE", src=B1,
  note="Metropolitan and Central London electric locomotives: coupler and brake not established; assigned a drawhook and Westinghouse air, the equipment of the stock they worked.")

# ============================================================ Maglev and narrow gauge
R(r"^(RMU9000|RMU_Aerocab|RMU_Boxcars|RMU_Flatcars|Ultra450|Ultra520|Ultra520DD|UltraMail)$", cpl="off", sys=set(), role="powered", ev_cpl="UNAVAILABLE", src_cpl=NG, ev="UNAVAILABLE", src=NG,
  note="Fictional maglev stock; coupler and brake not established.")
R(r"^(george-england|double-fairlie|double-fairlie-superheated|single-fairlie|single-fairlie-superheated)$", cpl="off", co="FR", role="powered", ev_cpl="STATED", src_cpl=NG, ev="STATED", src=NG,
  note="Ffestiniog locomotives: hook and link before the revival; vacuum brake from 1893; the 1863-76 engine predates it.")
for pat in (r"^(baguely-drewery-0-6-0|hibberd-planet|funkey-diesel)$", r"^garrett-(k1|ngg16)$"):
    R(pat, cpl="off", sys={V}, role="powered", ev_cpl="STATED", src_cpl=NG, ev="STATED", src=NG, note="Welsh Highland and Ffestiniog revival locomotives with chopper couplings and vacuum brake.")
R(r"^manning-wardle-2-6-2t(-superheated)?$", cpl="off", sys=set(), role="powered", ev_cpl="UNAVAILABLE", src_cpl=NG, ev="UNAVAILABLE", src=NG, note="Lynton & Barnstaple locomotives: brake not established.")
R(r"^hunslet-", cpl="off", sys=set(), role="powered", ev_cpl="ESTIMATE", src_cpl=NG, ev="STATED", src=NG, note="Slate quarry Hunslets: couplers not established for the locomotives read; no continuous brake.")
R(r"^fr-(ashbury|small-birmingham|bogie|bogie-van)$", cpl="off", sys={V}, role="fitted", ev_cpl="STATED", src_cpl=NG, ev="STATED", src=NG,
  note="Ffestiniog carriages: hand brake only before 1893, automatic vacuum from about 1893. The pakset's 1886-87 fitted dates are not supported by the Ffestiniog's own history.")
R(r"^(fr-sentry-brake|fr-goods-brake|quarrymens-carriage)$", cpl="off", sys=set(), role="unfitted", ev_cpl="STATED", src_cpl=NG, ev="STATED", src=NG, note="Hand brake only.")
R(r"^(fr-hudson-toastrack|fr-barn|fr-barn-brake|fr-barn-buffet|fr-barn-mail|fr-superbarn|fr-superbarn-service-coach)$", cpl="off", sys={V}, role="fitted", ev_cpl="STATED", src_cpl=NG, ev="STATED", src=NG, note="Ffestiniog vacuum-braked stock.")
R(r"^whr-(open|brake|buffet)$", cpl="off", sys={AIR, V}, role="fitted", ev_cpl="STATED", src_cpl=NG, ev="STATED", src=NG,
  note="North Wales Narrow Gauge and Welsh Highland carriages: Westinghouse air brake from 1892-96, some dual fitted 1921-24, vacuum on the modern line.")
R(r"^whr-pullman$", cpl="off", sys={V}, role="fitted", ev_cpl="STATED", src_cpl=NG, ev="STATED", src=NG)
R(r"^lbr-carriages$", cpl="off", sys=set(), role="unfitted", ev_cpl="ESTIMATE", src_cpl=NG, ev="UNAVAILABLE", src=NG, note="Lynton & Barnstaple carriages: original brake not established.")
R(r"^(narrowgauge-horse-|wagon-ng-)", cpl="off", sys=set(), role="unfitted", ev_cpl="STATED", src_cpl=NG, ev="STATED", src=NG, note="Narrow-gauge goods stock: hand brakes worked by brakesmen.")

# ============================================================ Early and generic standard-gauge stock
R(r"^(lmr-|l&s-|gjr-|mcr-|b&djr-|lbr-|4wheel-(1850s|open|stanhope)|6wheel-|stephenson-|sdr-|bury-bar-frame|puffingbilly|jennylind|hawthorn-2-2-2|lancashire-witch|royal-george|sanspariel|tayleur-2-2-2|vulcan|wilberforce|stevenson-goods|horse-|stagecoach-rail|rail-horse-|wagon-passenger|4-wheel-1860s|milk-van)",
  sys=set(), ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED" if False else "ESTIMATE", src=B1,
  note="Early stock without a continuous brake; laced with a hand brake where the pakset gives one.")
R(r"^(4wheel-1870s|4-wheel-1870s-sub)$", fitted_sys={V}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B1,
  note="The file's own comment defines the fitted variety as vacuum fitted and the LBSCR Westinghouse stock as a separate object.")
R(r"^pullman-open-platform$", sys={AIR}, name_fit=r"^pullman-open-platform-(parlour|kitchen)$", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B3,
  alt_by_name=[(r"^pullman-open-platform-parlour-unfitted$", set(), "UNAVAILABLE", "The 1875 Engineering article states the Midland double-bogie carriages were all fitted with the Westinghouse automatic air brake; this object is explicitly modelled as unfitted with brake_force 0 and upgrades to pullman-open-platform-parlour. The conflict is an open question.")],
  note="Midland Railway open-platform Pullman cars: Westinghouse automatic air as built (Engineering 1875; Our Home Railways on the Westinghouse brake brought over with the Pullman cars); the Midland later abandoned Westinghouse for automatic vacuum, date not established, and whether the Pullman cars converted is not established.")

# ============================================================ Company coaching stock and locomotives
R(r"^gnr-6wheel-", co="GNR", base=True, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B1 + "; " + B2,
  note="Great Northern six-wheel carriages: simple vacuum from 1875, automatic vacuum from 1884-87. Objects introduced in the simple-vacuum years get a converted automatic-vacuum vehicle.")
R(r"^gnr-", co="GNR", base=True, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B1 + "; " + B2, note="Great Northern rule applied to the object's own dates.")
for pat, aux in ((r"^lnwr-(6wheel-radials|8wheel-radials|6wheel-30ft|42ft-|45ft-|50ft-|54ft-|57ft-|60ft-6in-diner|lnwr-dining-twin)", set()),
                 (r"^lnwr-(42ft-cor|50ft-cor|57ft-cor|60ft-6in-diner|dining-twin)", {STEAM})):
    R(pat, co="LNWR", base=True, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B1 + "; " + B2, aux=aux, ev_aux="STATED" if aux else "UNAVAILABLE", src_aux=A2,
      note="London & North Western carriages: Clarke & Webb chain brake until 1881, simple vacuum 1881-89, automatic vacuum from August 1889. Objects introduced on an earlier system get a converted automatic-vacuum vehicle.")
R(r"^lnwr-", co="LNWR", base=True, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B1 + "; " + B2, note="London & North Western rule applied to the object's own dates.")
R(r"^mr-", co="MR", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B1 + "; " + B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2,
  note="Midland rule applied to the object's own dates; steam heating only on the dining cars (not established for the rest).")
R(r"^mr-65ft-(clerestory|eliptical)-dining$", co="MR", sys={V}, aux={STEAM}, ev_aux="ESTIMATE", src_aux=A2, note="Midland dining cars; steam heating by analogy with the 1901 Pullman cars.")
R(r"^gwr-(clerestory-corridor|toplight-corridor|bow-ended-corridor|sunshine-corridor|hawksworth-corridor|super-saloon)$", co="GWR", aux={STEAM}, ev_aux="STATED", src_aux=A2)
R(r"^gwr-", co="GWR", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B1 + "; " + B2, loco_aux={STEAM}, ev_aux="DERIVED", src_aux=A2,
  note="Great Western rule applied to the object's own dates; locomotives from 1893 carry steam-heating apparatus.")
R(r"^lbscr-(sub-bogie-48ft|sub-bogie-54ft|balloon)$", co="LBSCR", aux={STEAM}, ev_aux="STATED", src_aux=A2)
R(r"^lbscr-", co="LBSCR", fitted_sys={AIR}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B1 + "; " + B2, loco_aux={STEAM}, ev_aux="DERIVED", src_aux=A2,
  note="London, Brighton & South Coast: Westinghouse air brake from 1875; the Southern added vacuum to inherited Westinghouse-braked stock from November 1929 in the push-pull sets and dual-braked locomotives where the Westinghouse equipment was retained (documented example LBSCR A1X Fenchurch); the class list and end date are not established.")
R(r"^lswr-(56ft-lav|56ft-sub|corridor|ironclads)$", co="LSWR", aux={STEAM}, ev_aux="STATED", src_aux=A2)
R(r"^(lswr-t9|lswr-k10|lswr-l11|lswr-h15)(-superheated)?$", co="LSWR", aux={STEAM}, ev_aux="STATED", src_aux=A2)
R(r"^lswr-", co="LSWR", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B1 + "; " + B2, note="London & South Western rule applied to the object's own dates.")
R(r"^secr-", co="SECR", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B1 + "; " + B2, note="South Eastern & Chatham: the first report's family table gives automatic vacuum for the 1917-28 objects; the Chatham section's Westinghouse equipment is not established for these objects.")
R(r"^ltsr-", co="LTSR", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B1 + "; " + B2, note="London, Tilbury & Southend: Westinghouse air brake until the 1934 conversion to vacuum.")
R(r"^lyr-cl25", co="LYR", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B2)
R(r"^hr-", co="HR", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B1 + "; " + B2, note="Highland rule applied to the object's own dates.")
R(r"^(ger-|teak-)", co="GER", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B1 + "; " + B2, aux={STEAM} if False else set(), ev_aux="UNAVAILABLE", src_aux=A2,
  note="Great Eastern: Westinghouse air brake from 1882; after the LNER 1928 decision to standardise on vacuum, some old Westinghouse-braked locomotives were dual fitted (ex-GER F-4/F-5 retained Westinghouse pumps) while North British stock was converted to vacuum only; the GER locomotive objects here retire before 1928. Steam heating 1904 for the clerestory stock.")
R(r"^teak-clerestory-", co="GER", aux={STEAM}, ev_aux="STATED", src_aux=A2)
for pat in (r"^lms-(period1-cor|period3-cor|non-cor|coronation-scot|push-pull)$",):
    R(pat, co="LMS", aux={STEAM}, ev_aux="STATED", src_aux=A2)
R(r"^lms-", co="LMS", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B1 + "; " + B2, note="London, Midland & Scottish rule applied to the object's own dates.")
for pat in (r"^lner-(gresley-express|standard-51ft|qaud-art|quint-art|coronation-)",):
    R(pat, co="LNER", aux={STEAM}, ev_aux="STATED", src_aux=A2)
R(r"^(lner-gresley-express-coach$|lner-gresley-express-brake$|lner-standard-51ft$|lner-quint-art$|lner-coronation-)", co="LNER", cpl="drop", ev_cpl="ESTIMATE", src_cpl=CO_SRC, aux={STEAM}, ev_aux="STATED", src_aux=A2,
  ev="DERIVED", src=B1 + "; " + B2, note="LNER main-line stock built from 1924 had automatic couplings with Pullman vestibules; the ends that carried the automatic coupling are not established for the pakset objects, so both faces are declared as a drophead knuckle.")
R(r"^lner-", co="LNER", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B1 + "; " + B2, note="London & North Eastern rule applied to the object's own dates.")
R(r"^lner-(a1|a3|a4)(-tender)?$", co="LNER", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B2,
  name_cpl=[(r"^LNER-A[134]-Tender$", ("draw", "drop"), "STATED", "Gresley Pacifics carried a buckeye coupling on the tender rear; the engine end is a drawhook.")])
R(r"^sr-(maunsell-carriages|bullied-corridor-carriages)$", co="SR", cpl="drop", ev_cpl="STATED", src_cpl=CO_SRC, aux={STEAM, ETS}, ev_aux="STATED", src_aux=A2, ev="DERIVED", src=B1,
  note="Southern corridor stock from 1925-26 standardises the buckeye with retractable buffers and Pullman gangways. Steam heating as built; electric heating on converted vehicles from 1959.")
R(r"^sr-", co="SR", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B1 + "; " + B2,
  note="Southern company rule applied to the object's own dates; brake apparatus not established and automatic vacuum is taken from the 1926 Maunsell carriages they hauled.")
for pat, kw in (
    (r"^sr-(2-nol|2hal|3sub|4-lav|401\[bil\]|bullied-4-sub)$", dict(unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B1 + "; " + B2,
      note="Southern suburban electric units: central drawhook with side buffers at the cab ends, centre buffer and three-link chain between vehicles; Westinghouse air brake.")),
    (r"^sr-(404\[cor\]|5-bel|6-pan)$", dict(unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B1 + "; " + B2,
      note="Southern express electric units: cab-end coupler not established for the 4-COR and 5-BEL (side buffers with a drawhook from a works photograph for the 6-PAN); Westinghouse air brake.")),
    (r"^sr-bullied-4dd$", dict(unit=True, cpl="draw", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B1 + "; " + B2,
      note="Bulleid 4-DD: screw couplings with side buffers at the unit ends, centre buffer and three-link chain between vehicles; Westinghouse air brake with electro-pneumatic control from 1949.")),
    (r"^sr-augmentation-trailers$", dict(unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B1,
      note="Augmentation trailers worked in Southern electric units; coupler not established; Westinghouse air brake of the units they joined.")),
    (r"^sr-1-co-co-1$", dict(cpl="draw", role="powered", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2,
      note="Southern electric locomotive: coupler and brake not established; assigned a drawhook and Westinghouse air.")),
):
    R(pat, **kw)
R(r"^sr-cc$", cpl="draw", role="powered", sys={V}, aux={STEAM}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, ev_aux="ESTIMATE", src_aux=A2,
  note="Electric locomotive CC1: coupler not established; air brake on the locomotive and vacuum brake on the train (Lynes and Simmons 1944, J. Instn Loco. Engrs. 34, 345-395; Class 70 Table 4 Air on Loco / Vacuum on train); steam heat generator reported by the RCTS with a caveat.")
for pat, kw in (
    (r"^pullman-(vestibule|vestibule-12-wheel|elliptical-8-wheel|1908)$", dict(sys={V}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B1,
      note="Pullman cars of 1888-1924: loose-link coupling; automatic vacuum assumed from the Midland and Southern practice of the period.")),
    (r"^pullman-k-type$", dict(sys={V}, aux={STEAM}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="DERIVED", src=B1, ev_aux="STATED", src_aux=A2, note="1923 Pullman cars with steam heating.")),
    (r"^pullman-1928$", dict(cpl="drop", sys={V}, aux={STEAM}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="DERIVED", src=B1, ev_aux="STATED", src_aux=A2,
      note="1928 Pullman cars with steam heating; automatic coupling as on the LNER and Southern stock of the period.")),
    (r"^pullman-1951$", dict(cpl="drop", sys={V}, aux={STEAM}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="DERIVED", src=B1, ev_aux="STATED", src_aux=A2, note="1951 Pullman cars with steam heating.")),
):
    R(pat, **kw)

# ============================================================ British Railways standard steam, coaching stock, locomotives
for pat in (r"^br-(7mt|7mt-tender)$",):
    R(pat, cpl="draw", sys={V}, aux={STEAM}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B2, ev_aux="STATED", src_aux=A2, note="British Railways Standard Class 7: carriage warming pressure reducing valve and train pipes at both ends of the locomotive and tender (photograph captions); class-level evidence.")
for pat in (r"^br-(2mt-tank|4mt-tank|4mt-2-6-0|4mt-4-6-0|5mt|8p)$",):
    R(pat, cpl="draw", sys={V}, aux=set(), ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B2, ev_aux="UNAVAILABLE", src_aux=A2, note="British Railways standard steam locomotive with vacuum ejector; steam heating apparatus not established for this class (class-level evidence covers BR-7MT only).")
R(r"^br-9f", cpl="draw", sys={V}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Steam heating apparatus not established for this class.")
R(r"^wd-austerity", cpl="draw", sys={V}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="War Department locomotive in British use: vacuum brake assumed.")
for pat in (r"^br-mk1-(bfk|bsk|bso|ck|fk|fo|rb|rmb|sk|tso)$",):
    R(pat, cpl="drop", sys={V}, aux={STEAM, ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2,
      note="Mk1 gangwayed coach: drophead buckeye both ends; automatic vacuum as built (RCTS 2024 Introduction; SEmG Vol. 1); later Southern Region air-brake conversions 1963-1970 are not modelled per object because no pakset object is mapped to a converted batch; steam heating as built and electric heating on converted vehicles.")
R(r"^br-mk1-bg$", cpl="drop", sys={V}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B3, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Mk1 brake gangwayed van: drophead buckeye both ends; automatic vacuum as built (SEmG Non-Passenger Vol. 1 Brake column VB); later some dual-braked or air-braked; heating not established.")
R(r"^br-mk1-pos-rm$", cpl="drop", sys={V}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B3, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Mk1 post office sorting van: drophead buckeye both ends; automatic vacuum as built for the first 1959 batch (SVR Wiki; SEmG Non-Passenger Vol. 1); later lots dual-braked per RCTS and SEmG, with SVR Wiki saying some later examples were air-braked only; heating not established.")
R(r"^br-mk1-tpo$", cpl="drop", sys={V}, ev_cpl="STATED", src_cpl=CO_SRC, ev="DERIVED", src=B3, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Mk1 TPO: no distinct Mark 1 TPO vehicle class found; TPO trains used POS/POT/BPOT vans, so the brake is derived from the POS first batch's vacuum; drophead buckeye both ends; heating not established.")
R(r"^br-mk1-guv-b$", cpl="draw", sys={V}, aux={STEAM, ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Mk1 general utility van: screw both ends; automatic vacuum as built for the 1958-59 lots read in SEmG Non-Passenger Vol. 2; later some dual-braked and air-braked; through steam pipe (not itself steam heated) and electric train-heating through wiring on some (TOPS code NJV); steam through from the 1958 build, electric through not dated (Severn Valley Railway wiki citing its stock book and Longworth).")
for pat in (r"^br-mk1-sub",):
    R(pat, cpl="draw", sys={V}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B3, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Mk1 non-gangwayed suburban stock: screw couplings with ordinary buffers on one forum statement; automatic vacuum as built on the SEmG non-gangwayed Mark 1 tables; exact diagram-to-object mapping not established.")
R(r"^br-mk2-pullman$", cpl="drop", sys={V}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B3, aux={ETS}, ev_aux="STATED", src_aux=B3, note="Mk2 Pullman cars of 1966-77: drophead buckeye both ends (coupling research); automatic vacuum as built (PCS Special Edition No. 9: 1966 vacuum only); air brakes fitted Autumn 1986, after the pakset retirement; 800 V AC train heating supply from the locomotive.")
R(r"^br-mk1-pullman$", cpl="drop", sys={V}, aux={STEAM, ETS}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Mk1 Pullman cars: drophead buckeye both ends; automatic vacuum as built (PCS Special Edition No. 13; BRB 1967); air brake fitted from 1970 and dual by 1971-75, after the pakset retire date; steam heating as built, dual heating from 1968-75.")
for pat in (r"^br-mk2a-",):
    R(pat, cpl="drop", sys={AIR}, aux={STEAM, ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Mk2a: drophead buckeye both ends; automatic air as built from the Mark IIa introduction in late 1967 (RCTS 2024 Introduction; SEmG Vol. 1); dual heating. The pakset intro date of 1964 precedes the historical Mark IIa.")
for pat in (r"^br-mk2-(bfk|bso|fo|rfb|to|tsot)$",):
    R(pat, cpl="drop", sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="DERIVED", src=B3, ev_aux="STATED", src_aux=A2, note="Generic Mk2 of 1973-77: drophead buckeye both ends; electric heating; automatic air derived from the late-1967 Mark IIa-onward rule because the pakset dates fall after that change; early Mark 2 batches were vacuum as built and the identity of these generic objects is not established.")
R(r"^br-mk2-dbso$", cpl=("drop", "draw"), sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="DERIVED", src=B3, ev_aux="STATED", src_aux=A2, note="Mk2 driving brake second open: drawhook at the cab end, drophead buckeye at the other; converted from 1974-built Mark 2F BSO, air-braked from the Mark IIa change, so air is derived; no source names the DBSO brake directly.")
for pat in (r"^br-mk3-(fo|tfrb|tfrb-pullman|trb|tso)$",):
    R(pat, cpl="drop", sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Locomotive-hauled Mk3 and Mk3a: drophead buckeye both ends; two-pipe automatic air as built (BREL Mark 3 reference; FRA report); electric heating.")
R(r"^br-mk3-dvt$", cpl=("drop", "draw"), sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="DERIVED", src=B3, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2,
  note="Mk3 driving van trailer: drophead buckeye at the gangwayed end; the cab end is a drawhook on a first-hand inspection, against the 1996 Code of Practice's 'both ends'. Automatic air derived from the Mark 3 family two-pipe system and the NZA TOPS brake-type code A.")
for pat in (r"^br-mk4-(fo|rsb|tso)$",):
    R(pat, cpl="semi", sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Mk4: Tightlock couplers that are not compatible with the electric multiple-unit type; two-pipe automatic air as built (Watts 1989; FRA report); electric heating.")
R(r"^br-mk4-dvt$", cpl=("draw", "semi"), sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Mk4 driving van trailer: drawhook at the cab end, Mk4 Tightlock at the inner end; two-pipe automatic air as built with Westinghouse DW3 brake control unit (Watts 1989; FRA report).")
R(r"^br-mk5a$", cpl="semi", sys={AIR}, aux={ETS}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B3, ev_aux="STATED", src_aux=A2, note="Mk5a fixed formation: coupler not established; air-operated disc brakes with standard UIC two-pipe arrangement (Rail; Rail Engineer); electric supply from the locomotive.")
R(r"^br-cl43$", cpl=("semi", "knuckle"), sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, ev_aux="STATED", src_aux=A2,
  note="Class 43 power car: Alliance coupler at the inner end; the cab end has a connection point used with a coupling bar for rescue and assistance. The power car supplies its own rake.")
R(r"^br-cl(09|15|16|17|20|21|28|29|30|31|35|37|40|41|42|47)$", cpl="draw", sys={V}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2)
R(r"^br-cl(24|25|26|27|45)$", cpl="draw", sys={V}, aux={STEAM}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, ev_aux="DERIVED", src_aux=A2, note="Steam-heating boiler on part of the class.")
for pat, kw in (
    (r"^br-cl33$", dict(cpl="drop", sys={V, AIR}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Class 33/1 with drophead buckeye (the file's notes point to the 33/1); dual fitted from new.")),
    (r"^br-cl50$", dict(cpl="draw", sys={V, AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="Dual fitted from new; coupler not established.")),
    (r"^br-cl52$", dict(cpl="draw", sys={V}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Coupler and brake not established; assumed screw coupling and vacuum.")),
    (r"^br-cl55$", dict(cpl="draw", sys={V, AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="Vacuum as built; train air brakes fitted to the whole class in 1967-68.")),
    (r"^br-cl57$", dict(cpl="draw", sys={V}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="The file's livery suggests a 57/3 with Dellner couplers; the object couples to hauled coaching stock in the pakset's own lists, so the loose-link coupling is retained.")),
    (r"^br-cl(56|58|60|62)$", dict(cpl="draw", sys={V}, ev_cpl="STATED" if False else "DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Screw coupling; vacuum brake assumed.")),
    (r"^br-cl66$", dict(cpl="drop", sys={AIR}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Swinghead coupler (66/0 deliveries of 1998); air brake.")),
    (r"^br-cl67$", dict(cpl="drop", sys={AIR, V}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Swinghead coupler; dual brake for mail trains.")),
    (r"^br-cl68$", dict(cpl="draw", sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, ev_aux="STATED", src_aux=A2, note="UIC 520 screw coupling; 900 V DC train supply for Mk5A coaches.")),
    (r"^br-cl69$", dict(cpl="draw", sys={V}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Retains the Class 56 drawgear, so a screw coupling is inferred; brake assumed vacuum.")),
    (r"^br-cl70$", dict(cpl="draw", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Coupler not established; side buffers imply a loose-link coupling; air brake.")),
    (r"^br-cl71$", dict(cpl="draw", sys={AIR, V}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Coupler not established; dual brake}")),
    (r"^br-cl73$", dict(cpl="drop", sys={AIR, V, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="Drophead buckeye both ends; all 49 dual-braked; the control is also suitable for electro-pneumatic-braked multiple-unit stock (research-brakes-round-2).")),
    (r"^br-cl(81|83|85)$", dict(cpl="draw", sys={V, AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="Vacuum only as built; air brakes fitted in 1971-73.")),
    (r"^br-cl86$", dict(cpl="draw", sys={V, AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Screw both ends; vacuum as built with air fitted later.")),
    (r"^br-cl87$", dict(cpl="draw", sys={V}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Screw both ends; vacuum assumed.")),
    (r"^br-cl88$", dict(cpl="draw", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="UIC 520 screw coupling; air brake assumed.")),
    (r"^br-cl90$", dict(cpl="drop", sys={V, AIR}, aux={ETS}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, ev_aux="STATED", src_aux=A2, note="90/0 with drophead buckeye; dual brake; electric train heating.")),
    (r"^br-cl91$", dict(cpl="drop", sys={AIR}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, ev_aux="STATED", src_aux=A2, note="Drophead buckeye both ends; air brake; electric train supply winding.")),
    (r"^br-cl92$", dict(cpl="draw", sys={AIR, V}, aux={ETS}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, ev_aux="STATED", src_aux=A2, note="Screw both ends as built; dual brake; electric train heat supply.")),
    (r"^br-cl93$", dict(cpl="draw", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Voith automatic and screw coupler; assigned the screw coupling. Air brake assumed.")),
    (r"^br-cl99$", dict(cpl="draw", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Coupler and brake not established; assumed screw coupling and air.")),
    (r"^br-cl74$", dict(cpl="draw", sys={V, AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Electro-diesel locomotive: coupler and brake not established.")),
    (r"^br-cl89$", dict(cpl="draw", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2, note="Coupler and brake not established.")),
    (r"^lms-(10000|10800)$", dict(cpl="draw", sys={V}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Early diesel locomotives: vacuum assumed.")),
    (r"^lner-(em1|em2)$", dict(cpl="draw", sys={V}, aux={STEAM}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, ev_aux="STATED", src_aux=A2, note="Woodhead electric locomotives with electrically heated steam boilers.")),
    (r"^ner-(ee1|ef1|es1)$", dict(cpl="draw", co="NER", ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B2, note="North Eastern electric locomotives: Westinghouse air brake, converted to vacuum by the LNER.")),
):
    R(pat, **kw)

# ============================================================ Multiple units
for pat in (r"^br-(101|104|110|114|117|120|121|127|128|derby-lightweight)$",):
    R(pat, unit=True, cpl="draw", cpl_in="semi", sys={V}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B1 + "; " + B2, aux=set(), ev_aux="STATED", src_aux=A2,
      note="First-generation diesel unit: screw coupling at the unit ends; vacuum brake (quick-release two-pipe system); self-contained heating; interior coupler not established.")
R(r"^br-123$", unit=True, cpl="drop", cpl_in="knuckle", sys={V}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, aux=set(), ev_aux="STATED", src_aux=A2,
  note="Swindon Inter-City unit with buckeye couplings and Pullman gangways; whether the head was a drophead is not established.")
for pat in (r"^br-(202|205)$",):
    R(pat, unit=True, cpl="drop", cpl_in="knuckle", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, aux=set(), ev_aux="STATED", src_aux=A2,
      note="Hastings diesel-electric units: drophead buckeye at the unit ends, Alliance between vehicles; Westinghouse air brake with electro-pneumatic control.")
R(r"^br-251$", unit=True, cpl="draw", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2,
  note="Blue Pullman: a drawhook in a concealed recess at the outer ends for emergency use; permanent couplings between the coaches; Westinghouse electro-pneumatic brake.")
R(r"^ac-railbus$", cpl="draw", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="No coupler of either kind is recorded; straight air brake.")
R(r"^leyland-railbus$", cpl="draw", sys={V}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Coupler and brake not established; vacuum is the system the 1930s survey gives for most railcars.")
R(r"^br-139$", cpl="draw", sys=set(), role="powered", ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="Flywheel railcar with no conventional continuous brake; coupler not established.")
for pat in (r"^br-(302|303|304|309|310|312)$",):
    R(pat, unit=True, cpl="drop", cpl_in="knuckle", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2,
      note="25 kV unit: drophead buckeye at the cab ends, Alliance between vehicles; air brake with electro-pneumatic control.")
R(r"^br-307$", unit=True, cpl="drop", cpl_in="knuckle", sys={AIR, EP}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Coupler and brake not established; assigned the equipment of the 302 family.")
R(r"^br-325$", unit=True, cpl="drop", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Drophead buckeye at the cab ends, bar couplers between vehicles; brake assumed air with electro-pneumatic control.")
for pat in (r"^br-(313|314|315|317|318|319|320|321|323|334|357|365|455|456|465|507|508|769)$",):
    R(pat, unit=True, cpl="tight", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, aux=set(), ev_aux="UNAVAILABLE", src_aux=A2,
      note="Tightlock couplers at the cab ends; interior couplers not established; air brake with electro-pneumatic control.")
R(r"^br-141$", unit=True, cpl="tight", cpl_in="semi", cpl_alt=("bsi", "semi"), name_alt=r"^br-141-1", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2,
  note="Class 141: Tightlock outer and bar inner as built (the br-141-0 objects); BSI Compact outer from 1988-89 (the br-141-1 objects).")
for pat in (r"^br-(142|144|150|153|156|158|159|165|166|170)$",):
    R(pat, unit=True, cpl="bsi", cpl_in="bsi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2,
      note="BSI Compact couplers; only the unit ends carry an electrical head.")
R(r"^br-210$", unit=True, cpl="bsi", cpl_in="bsi", sys={AIR, EP}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="STATED", src=B2, note="Coupler not established; BSI Compact assigned as the unit coupler of its period.")
for pat in (r"^br-(172-0|172-2|345|350-1|350-2|360|375|375-dual-voltage|376|378|379|380|385|387|390|700|701|707|710|717|720|730|800|801|195|196|331)$",):
    R(pat, unit=True, cpl="dell", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED" if False else "DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2,
      note="Dellner couplers at the unit ends, semi-permanent couplers between vehicles; air brake with electro-pneumatic control.")
R(r"^br-(196|379|380|387|397|701|707|717)$", unit=True, cpl="dell", cpl_in="semi", sys={AIR, EP}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2,
  note="Coupler not established; Dellner assigned as the standard coupler for units of this builder and period.")
R(r"^br-185$", unit=True, cpl="dell", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Dellner couplers; brake not established.")
for pat in (r"^br-(175|180|332|333|373|374|395|458|460)$",):
    R(pat, unit=True, cpl="scharf", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED" if False else "DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Scharfenberg couplers at the unit ends; air brake with electro-pneumatic control.")
R(r"^br-370$", unit=True, cpl="scharf", cpl_in="semi", sys={AIR, EP}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Advanced Passenger Train: coupler not established; every face is closed or lists the unit's own vehicles.")
for pat in (r"^br-(220|221|222)$",):
    R(pat, unit=True, cpl="dell", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Dellner type 12 at the cab ends, bar couplings between cars.")
for pat in (r"^br-(444|450)$",):
    R(pat, unit=True, cpl="dell", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Dellner type 12 at the cab ends.")
for pat, kw in (
    (r"^br-410\[cep\]$", dict(unit=True, cpl="drop", cpl_in="knuckle", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Corridor electric stock: the Code of Practice lists 411 and 412, not 410; assigned drophead buckeye at the cab ends and Alliance between vehicles, Westinghouse air brake.")),
    (r"^br-414\[hap\]$", dict(unit=True, cpl="drop", cpl_in="knuckle", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Class 414: drophead buckeye at the cab ends, Alliance between vehicles.")),
    (r"^br-415\[epb\]$", dict(unit=True, cpl="drop", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B1 + "; " + B2, note="Class 415: buckeye at the unit ends, close-coupled by centre buffer and three-link chain inside; air brake with electro-pneumatic control.")),
    (r"^br-419$", dict(cpl="drop", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Class 419 motor luggage van: buckeye couplers with Pullman rubbing plates; air brake assumed.")),
    (r"^br-(421\[cig\]|423)$", dict(unit=True, cpl="drop", cpl_in="knuckle", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Drophead buckeye at the cab ends, Alliance between vehicles; Westinghouse air brake assumed without electro-pneumatic control.")),
    (r"^br-430\[rep\]$", dict(unit=True, cpl="drop", cpl_in="knuckle", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Class 430: drophead buckeye with retractable buffers at the unit ends, fixed-head coupler inside; electro-pneumatic brake assumed.")),
    (r"^br-442$", dict(unit=True, cpl="drop", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Class 442 of 1987: drophead buckeye at the cab ends, bar couplers between vehicles.")),
    (r"^br-491\[tc\]$", dict(unit=True, cpl="drop", cpl_in="knuckle", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Class 491: drophead buckeye with retractable buffers at the unit ends, fixed-head coupler inside; air brake assumed.")),
    (r"^br-489-glv-ic$", dict(cpl="drop", sys={AIR}, aux={ETS}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, ev_aux="STATED", src_aux=A2, note="Gatwick luggage van: the object's own lists couple it to drophead-buckeye Mk2 and Mk3 coaches; supplies traction current to the Class 488 trailers.")),
    (r"^br-499$", dict(cpl="drop", sys={AIR}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Class 499 trailer luggage van: the object's own lists couple it to the buckeye-fitted Southern electric stock.")),
    (r"^br-(501|506)$", dict(unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Coupler and brake not established; assigned a drawhook at the unit ends and Westinghouse air.")),
    (r"^tyne-wear-cl994$", dict(unit=True, cpl="bsi", cpl_in="bsi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B2, note="Tyne and Wear Metro: first British use of the BSI Compact coupler.")),
    (r"^lor-emu$", dict(unit=True, cpl="draw", cpl_in="semi", sys=set(), ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="UNAVAILABLE", src=B1, note="Liverpool Overhead Railway cars: coupler and brake not established.")),
    (r"^lswr-emu$", dict(unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B1, note="London & South Western electric units: screw coupling at the outer ends, block-train coupling inside as built; Westinghouse air brake assumed.")),
    (r"^lyr-emu$", dict(unit=True, cpl="knuckle", cpl_in="knuckle", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="ESTIMATE", src=B1, note="Lancashire & Yorkshire electric cars: American pattern buckeye couplings without buffers; brake not established.")),
    (r"^mersey-emu$", dict(unit=True, cpl="tube", cpl_in="tube", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B1, note="Mersey Railway 1903 cars: automatic centre couplers and centre buffers; Westinghouse air brake.")),
    (r"^mersey-emu-1923$", dict(unit=True, cpl="tube", cpl_in="tube", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B1, note="Mersey Railway 1923 cars: coupler and brake not established.")),
    (r"^ner-tyneside-emu$", dict(unit=True, cpl="tube", cpl_in="tube", sys={AIR}, ev_cpl="STATED", src_cpl=CO_SRC, ev="DERIVED", src=B1, note="North Eastern 1904 electric stock: Cowhead couplers; Westinghouse air brake at company level.")),
    (r"^lner-tyneside-emu$", dict(unit=True, cpl="tube", cpl_in="semi", sys={AIR, EP}, ev_cpl="STATED", src_cpl=CO_SRC, ev="STATED", src=B2, note="LNER 1937 Tyneside stock: Cowhead couplings and electro-pneumatic brakes.")),
    (r"^msja-emu$", dict(unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B1, note="Manchester, South Junction & Altrincham electric cars: coupler and brake not established.")),
    (r"^lms-emu$", dict(unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B1, note="London, Midland & Scottish 1500 V electric units: coupler and brake not established.")),
    (r"^lms-502$", dict(unit=True, cpl="draw", cpl_in="semi", sys={AIR}, ev_cpl="ESTIMATE", src_cpl=CO_SRC, ev="ESTIMATE", src=B1, note="London, Midland & Scottish 1939 electric units: coupler and brake not established.")),
    (r"^ner-tyne-petrol-electric-railcar$", dict(cpl="draw", sys={AIR}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B1, note="North Eastern petrol-electric railcar: Westinghouse air brake at company level.")),
    (r"^lner-steam-railmotor", dict(cpl="draw", sys={V}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B1, note="LNER steam railmotor: automatic vacuum at company level.")),
    (r"^gwr-(railmotor|pr-railcar|gloucester-railcar|gloucester-parcel-railcar|swindon-railcar|swindon-twinset|railcar-parcels)$", dict(cpl="draw", sys={V}, ev_cpl="DERIVED", src_cpl=CO_SRC, ev="DERIVED", src=B1, note="Great Western railcar: automatic vacuum at company level.")),
):
    R(pat, **kw)

# ============================================================ Wagons
for pat, ev, note in (
    (r"^wagon-brake-(6t|7-5t)$", "STATED", "Early goods brake van: hand brake on all four wheels, no pipe."),
    (r"^(brake-6w-15t|4wheel-1850s-brake|milk-van|wagon-brake-(d16|d93|lms|sr))$", "ESTIMATE", "Brake status not established; hand brake only is assumed for the base object."),
    (r"^wagon-brake-gwr$", "ESTIMATE", "The status follows the diagram: AA16 unpiped, others through-piped, AA21 fully fitted. The base object is taken as unpiped and a through-piped vehicle is added."),
    (r"^wagon-brake-lner$", "ESTIMATE", "A through-piped example of the type is established (diagram 158 of 1940); the base object is taken as unpiped and a through-piped vehicle is added."),
    (r"^wagon-brake-br$", "ESTIMATE", "Three kinds were built: hand brake only, vacuum piped, and vacuum and air piped. The base object is taken as hand brake only and a piped vehicle is added."),
    (r"^wagon-(bulk-5t|bulk-8t|bulk-2t|bulk-rch-10t|bulk-rch-12t|bulk-16t|long-(10t|12t|d1|early1|early3|20t)|livestock-(10t|d21|d25|early1|early3|16t)|cool-(d32|d88|early1|early3|16t)|piece-(d32|d88|early1|early3|16t)|tanker-rch|cool-wooden-wheels|long-wooden-wheels|bulk-wooden-wheels|piece-wooden-wheels|2-car-flat|3-car-bogie)$", "ESTIMATE", "Unpiped at class level where a source exists; otherwise hand brake only is assumed."),
):
    R(pat, cpl="draw", sys=set(), role="unfitted", ev_cpl="DERIVED", src_cpl=CO_SRC, ev=ev, src=B2, note=note)
for pat, kw in (
    (r"^wagon-(cool-fast|piece-fast)$", dict(sys={V}, role="fitted", ev="STATED", note="Fitted vans of this kind existed by 1903 and 1909; no source supports the pakset's 1885 introduction date.")),
    (r"^wagon-(cool-bogie|piece-bogie)$", dict(sys={V}, role="fitted", ev="ESTIMATE", note="London, Midland & Scottish bogie vans to passenger specification had continuous brake gear; assigned vacuum.")),
    (r"^wagon-(cool-zsx|piece-zsx)$", dict(sys={AIR, V}, role="fitted", ev="ESTIMATE", note="Ferry vans of 1962-64 were dual fitted (air and vacuum); the pakset identity as diagram 1/227 is not established.")),
    (r"^wagon-livestock-zsx$", dict(sys={AIR, V}, role="fitted", ev="ESTIMATE", note="Hypothetical wagon; dual brake by analogy with the ferry vans.")),
    (r"^wagon-(tta|haa|tea|autic)$", dict(sys={AIR}, role="fitted", ev="STATED", note="Air-braked wagon.")),
    (r"^wagon-hta$", dict(cpl="knuckle", sys={AIR}, role="fitted", ev="ESTIMATE", note="Air-braked hopper with fixed 10A couplers and no drawhook or buffers.")),
    (r"^wagon-cartic$", dict(cpl="draw", cpl_in="semi", unit=True, sys={AIR, V}, req_sys={AIR}, role="fitted", ev="STATED", note="Articulated car carrier: air-braked, with vacuum through pipes on the private-owner sets.")),
    (r"^wagon-long-30t$", dict(sys={AIR}, role="fitted", ev="ESTIMATE", note="Not established; air brake assigned for a 1971 wagon.")),
    (r"^wagon-(cool-container|piece-container)$", dict(sys={AIR}, role="fitted", ev="ESTIMATE", note="Not established; air brake assigned for a 1978 container wagon.")),
):
    R(pat, cpl=kw.pop("cpl", "draw"), cpl_in=kw.pop("cpl_in", "semi"), unit=kw.pop("unit", False), ev_cpl="DERIVED", src_cpl=CO_SRC, src=B2, **kw)


def stem(row):
    return row["file"].split("/")[-1][:-4]


CO_PATTERNS = [
    ("LNWR", r"^lnwr"), ("GNR", r"^gnr-"), ("LNER", r"^lner"), ("LMS", r"^lms"), ("LSWR", r"^lswr"),
    ("LBSCR", r"^lbscr"), ("SECR", r"^secr"), ("GWR", r"^gwr"), ("MR", r"^mr-"), ("GER", r"^(ger|teak)"),
    ("LTSR", r"^ltsr"), ("LYR", r"^lyr"), ("HR", r"^hr-"), ("SR", r"^sr-"), ("MET", r"^met-"),
    ("DISTRICT", r"^district-"), ("BR", r"^br-"), ("PULLMAN", r"^pullman"),
]


def company(row):
    s = stem(row).lower()
    for key, pat in CO_PATTERNS:
        if re.search(pat, s):
            return key
    return None


def kind(row):
    staff = row["staff"]
    powered = ("driver[0]" in staff or "driver[5]" in staff or row.get("power", "").strip() not in ("", "0"))
    name = row["name"].lower()
    if "tender" in name and row["freight"] == "None":
        return "tender"
    if row["waytype"] == "tram_track":
        return "tram"
    if row["waytype"] == "maglev_track":
        return "maglev"
    if row["waytype"] == "narrowgauge_track":
        return "ng-loco" if powered else ("ng-coach" if row["freight"] in ("Passagiere", "Post") else "ng-wagon")
    if powered:
        return "loco"
    if row["freight"] in ("Passagiere", "Post"):
        return "coach"
    if row["freight"] == "None":
        return "van"
    return "wagon"


def tokens(name):
    return [t.lower() for t in re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])|\d+", name)]


def face_is_inner(row, side, by_name):
    raw = row["prev_list"] if side == "prev" else row["next_list"]
    partners = [p.strip() for p in raw.split(";") if p.strip()]
    if not partners or any(p.lower() == "none" for p in partners):
        return False
    f = row["file"]
    if any(p.lower() == "any" or p not in by_name or by_name[p]["file"] != f for p in partners):
        return False
    toks = tokens(row["name"])
    if any(t in toks for t in ("middle", "centre", "center", "trailer")):
        return True
    if side == "prev" and "front" in toks:
        return False
    if side == "next" and "rear" in toks:
        return False
    return True


def requirement_face(row):
    if row["prev_kind"] == "none" and row["next_kind"] != "none":
        return "rear"
    return "front"


def classify(row, by_name):
    stemname = stem(row)
    k = kind(row)
    is_loco = k in ("loco", "tender", "ng-loco")
    if row["waytype"] == "tram_track":
        spec = dict(TRAM_SPEC)
        rule = "tram"
    else:
        spec = None
        for pat, kw in RULES:
            if pat.search(stemname):
                spec = dict(kw)
                rule = pat.pattern
                break
        if spec is None:
            spec = dict(cpl="draw", sys=set(), ev_cpl="DERIVED", src_cpl=CO_SRC, ev="ESTIMATE", src=B1, note="No family rule matched; hand brake only is assumed.")
            rule = "DEFAULT"
    co = spec.get("co") or company(row)
    intro, retire = cl.year_month(row["intro"]), cl.year_month(row["retire"])
    name_low = row["name"].lower()
    unit = spec.get("unit", False)
    if spec.get("name_alt") and re.search(spec["name_alt"], row["name"], re.I):
        alt = spec["cpl_alt"]
        spec["cpl"], spec["cpl_in"] = alt[0], alt[1]
        rule += " [" + spec["name_alt"] + "]"
    for name_pat, alt_systems, alt_ev, alt_note in spec.get("alt_by_name", []):
        if re.search(name_pat, row["name"], re.I):
            spec["sys"] = set(alt_systems)
            spec["ev"] = alt_ev
            spec["note"] = (spec.get("note", "") + " " + alt_note).strip()
            rule += " [" + name_pat + "]"
    cpl = spec.get("cpl", "draw")
    for name_pat, cpl_override, ev_override, name_note in spec.get("name_cpl", []):
        if re.search(name_pat, row["name"], re.I):
            cpl = cpl_override
            ev_cpl = ev_override
            note = (note + " " + name_note).strip()
            rule += " [" + name_pat + "]"
    role = spec.get("role")
    aux = set(spec.get("aux") or set())
    systems = set(spec["sys"]) if spec.get("sys") is not None else None
    ev, src, note = spec.get("ev", "ESTIMATE"), spec.get("src", B1), spec.get("note", "")
    ev_cpl, src_cpl = spec.get("ev_cpl", "DERIVED"), spec.get("src_cpl", CO_SRC)

    file_has_fitted_variant = any(re.search(r"(^|-)fitted($|-)", r["name"].lower()) for r in by_name.values() if r["file"] == row["file"])
    named_fit = bool(spec.get("name_fit") and re.search(spec["name_fit"], row["name"], re.I))
    if not is_loco and row["waytype"] == "track":
        if "unfitted" in name_low:
            systems, role = set(), "unfitted"
            note = (note + " The object name marks it as unfitted (hand brake only).").strip()
        elif re.search(r"(^|-)fitted($|-)", name_low) or named_fit:
            if systems is None:
                if "fitted_sys" in spec:
                    systems = set(spec["fitted_sys"])
                elif co in CO_WINDOWS:
                    systems = windows_systems(co, intro, retire, False)
                else:
                    systems = {V}
            role = "fitted"
        elif file_has_fitted_variant or spec.get("name_fit"):
            systems, role = set(), "unfitted"
            note = (note + " The file provides a separate fitted variety, so this object is the unfitted one (hand brake only).").strip()
    if systems is None:
        if co in CO_WINDOWS:
            if spec.get("base"):
                systems = first_overlapping_system(co, intro, retire)
            else:
                systems = windows_systems(co, intro, retire, is_loco)
            if spec.get("ev") is None:
                ev, src = "DERIVED", B1 + " section 2; " + B2 + " section 3"
            if not note:
                note = "Company rule for %s applied to the object's own dates." % co
        else:
            systems = set()
            note = (note + " No company rule applies; hand brake only is assumed.").strip()
    elif co in CO_WINDOWS and not systems and spec.get("ev") is None and role == "unfitted" and "unfitted" not in name_low:
        ev, src = "DERIVED", B1 + " section 1"
        note = (note + " The company's first continuous brake postdates this object's retirement.").strip()
    if role is None:
        if is_loco:
            role = "tender" if k == "tender" else "powered"
            if spec.get("loco_aux") and intro >= (1893, 1):
                aux |= set(spec["loco_aux"])
        else:
            role = "fitted" if systems else "unfitted"
    if not systems and role in ("fitted", "piped") and not is_loco:
        role = "unfitted"

    ev_aux = spec.get("ev_aux", "UNAVAILABLE")
    src_aux = spec.get("src_aux", A1 + "; " + A2)
    for pat, kw in AUX_RULES:
        if kw["roles"] is not None and role not in kw["roles"]:
            continue
        if kw["name_pat"] is not None and not kw["name_pat"].search(row["name"]):
            continue
        target = row["name"] if kw["name"] else stemname
        if pat.search(target):
            aux = set(kw["aux"])
            ev_aux = kw["ev_aux"]
            src_aux = kw["src_aux"]
            if kw["note"]:
                note = (note + " " + kw["note"]).strip() if note else kw["note"]
            break
    if role == "fitted":
        need_ep = "ep" in (systems or set())
    else:
        need_ep = False

    if isinstance(cpl, tuple):
        cpl_front, cpl_rear = cpl
    elif unit:
        cpl_in = spec.get("cpl_in", "semi")
        cpl_out = spec.get("cpl", "draw")
        cpl_front = cpl_in if face_is_inner(row, "prev", by_name) else cpl_out
        cpl_rear = cpl_in if face_is_inner(row, "next", by_name) else cpl_out
    else:
        cpl_front = cpl_rear = cpl
    req = set(spec.get("req_sys") or systems)
    if "ep" in req and len(req) > 1:
        # EP vehicles also need their automatic air pipe; the EP control wires are added as a
        # separate "requires" entry by masks() below rather than as one of the brake alternatives.
        req.discard("ep")
    return dict(rule=rule, cpl_front=cpl_front, cpl_rear=cpl_rear, role=role, systems=sorted(systems or set()), req=sorted(req),
                need_ep=need_ep, aux=sorted(aux), ev_cpl=ev_cpl, src_cpl=src_cpl, ev=ev, src=src, ev_aux=ev_aux,
                src_aux=src_aux, note=note, unit=unit, kind=k, company=co)


def masks(spec, side, require_here):
    provides, requires, requires_any = (list(x) for x in CPL[spec["cpl_" + side]])
    provides = provides + list(spec["systems"]) + list(spec["aux"])
    if spec["role"] == "fitted" and require_here:
        need = list(spec["req"])
        if len(need) == 1:
            requires = requires + need
        elif len(need) > 1:
            requires_any = requires_any + need
        if spec.get("need_ep"):
            requires = requires + ["ep"]
        aux_need = list(spec["aux"])
        if len(aux_need) == 1:
            # A single heating/supply service is a hard requirement of the engine-side face.
            requires = requires + aux_need
        elif len(aux_need) > 1:
            # Dual heat requires one of the two services. The engine has one any-of set per
            # face; a drophead knuckle's own any-of {knuckle, drawhook} is redundant because
            # it provides both and every other coupler face requires its own category.
            if requires_any == ["knuckle", "drawhook"]:
                requires_any = []
            requires_any = requires_any + aux_need
    return provides, requires, requires_any


CONVERSION_INTRO = {"LNWR": (1889, 8), "GNR": (1887, 7), "MET": (1898, 12)}
CONVERSION_EV = {
    "LNWR": ("STATED", B1 + " section 3a", "The London & North Western had adopted the automatic vacuum brake by August 1889 and the changeover was still running in March 1890."),
    "GNR": ("ESTIMATE", B1 + " section 3b; " + B2 + " section 3", "The carriage changeover date is not established; 1887 is taken from the automatic vacuum brake being fitted to existing Great Northern engines from mid-1887, while an express still ran with the simple brake on 14 February 1887."),
    "MET": ("DERIVED", B1, "The Metropolitan Railway used simple vacuum from 1886 and automatic vacuum by December 1898; the date of each conversion is not established."),
}


def conversion_availability(row, intro, upgrade_only=False):
    """Return (new_retire, available_only_as_upgrade) for a conversion.

    A sequential changeover that happened while the base class remained in production
    gives a later form that was built new as well as converted from existing stock; it
    carries the base object's retire date. A conversion of stock already out of
    production, and every post-grouping dual-brake conversion, is upgrade-only.
    """
    if upgrade_only:
        return "", "1"
    ry, rm = cl.year_month(row["retire"])
    if (ry, rm) >= intro:
        return "%d-%d" % (ry, rm), "0"
    return "", "1"
PIPED = {
    # base file stem: (systems, evidence grade, note, zero brake force)
    "wagon-brake-gwr": ({V}, "ESTIMATE", "Through-piped Great Western brake vans (diagrams AA2, AA5, AA6, AA11, AA15, AA20, AA7, AA9, AA10). The guard's hand brake is unchanged, so the vehicle keeps the brake force of its base.", False),
    "wagon-brake-lner": ({V}, "ESTIMATE", "Through-piped London & North Eastern brake van (diagram 158 of 1940). The guard's hand brake is unchanged, so the vehicle keeps the brake force of its base.", False),
    "wagon-brake-br": ({V, AIR}, "ESTIMATE", "British Railways standard brake van with vacuum and air pipes (TOPS code CAR) or vacuum pipes (CAP). The guard's hand brake is unchanged, so the vehicle keeps the brake force of its base.", False),
}


def main():
    with open(cl.INVENTORY, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    by_name = {r["name"]: r for r in rows}
    out = []
    diag = Counter()
    unmatched = Counter()
    for row in rows:
        spec = classify(row, by_name)
        rf = requirement_face(row)
        if spec["cpl_front"] != spec["cpl_rear"]:
            rf = "both"
        guard_was = "staff[2]=" in row["staff"]
        has_guard_key = any(t.strip().startswith("staff[2]=") for t in row["staff"].split(";"))
        continuously = bool(spec["systems"]) and spec["role"] in ("fitted", "powered", "tender")
        guard = "none"
        if has_guard_key:
            guard = "consist" if continuously else "vehicle"
        fp, fr, fra = masks(spec, "front", rf in ("front", "both"))
        rp, rr, rra = masks(spec, "rear", rf in ("rear", "both"))
        new_row = dict(file=row["file"], name=row["name"], new_object=0, base_name="", waytype=row["waytype"], kind=spec["kind"],
                       company=spec["company"] or "", front_cpl=spec["cpl_front"], rear_cpl=spec["cpl_rear"], role=spec["role"],
                       systems=" ".join(spec["systems"]), aux=" ".join(spec["aux"]), requirement_face=rf, guard=guard,
                       front_provides=" ".join(fp), front_requires=" ".join(fr), front_requires_any=" ".join(fra),
                       rear_provides=" ".join(rp), rear_requires=" ".join(rr), rear_requires_any=" ".join(rra),
                       rule=spec["rule"], ev_cpl=spec["ev_cpl"], src_cpl=spec["src_cpl"], ev_brk=spec["ev"], src_brk=spec["src"],
                       ev_aux=spec["ev_aux"] if spec["aux"] else "UNAVAILABLE", src_aux=spec["src_aux"], note=spec["note"], status="proposed")
        out.append(new_row)
        diag[("rule", spec["rule"])] += 1
        diag[("ev_brk", spec["ev"])] += 1
        diag[("ev_cpl", spec["ev_cpl"])] += 1
        diag[("role", spec["role"])] += 1
        if spec["rule"] == "DEFAULT":
            unmatched[stem(row)] += 1
        # conversions
        co = spec["company"]
        existing_carriage_stem = (spec["rule"].startswith("^gnr-6wheel-") or
                                  spec["rule"].startswith("^lnwr-(6wheel-radials|8wheel-radials|6wheel-30ft"))
        make_sequential_vacuum = False
        if existing_carriage_stem:
            make_sequential_vacuum = bool(spec["systems"]) and set(spec["systems"]) <= {SV, CHAIN}
        elif co in CONVERSION_INTRO and spec["systems"] and set(spec["systems"]) <= {SV, CHAIN}:
            cy, cm = CONVERSION_INTRO[co]
            make_sequential_vacuum = (cl.year_month(row["intro"]) < (cy, cm) <= cl.year_month(row["retire"]))
        if make_sequential_vacuum:
            intro = CONVERSION_INTRO[co]
            ev, src, note = CONVERSION_EV[co]
            new_retire, avail_only = conversion_availability(row, intro)
            if avail_only == "0":
                when = ("The base class remained in production until %s, so this later form is purchasable new from %d-%02d to %s and is also obtainable by upgrading the base object." %
                        (new_retire, intro[0], intro[1], new_retire))
            else:
                when = ("The base object ceased production in %s before the conversion date, so this later form is obtainable only by upgrading the base object from %d-%02d." %
                        (row["retire"], intro[0], intro[1]))
            nspec = dict(spec)
            nspec.update(systems=[V], req=[V], ev=ev, src=src, ev_brk=None, note=note)
            fp, fr, fra = masks(nspec, "front", rf in ("front", "both"))
            rp, rr, rra = masks(nspec, "rear", rf in ("rear", "both"))
            out.append(dict(file=row["file"], name=row["name"] + "-vacuum", new_object=1, base_name=row["name"], waytype=row["waytype"],
                            kind=spec["kind"], company=co, front_cpl=spec["cpl_front"], rear_cpl=spec["cpl_rear"], role=spec["role"],
                            systems=V, aux=" ".join(spec["aux"]), requirement_face=rf, guard=guard if has_guard_key else "none",
                            front_provides=" ".join(fp), front_requires=" ".join(fr), front_requires_any=" ".join(fra),
                            rear_provides=" ".join(rp), rear_requires=" ".join(rr), rear_requires_any=" ".join(rra),
                            rule=spec["rule"] + " [conversion]", ev_cpl=spec["ev_cpl"], src_cpl=spec["src_cpl"], ev_brk=ev, src_brk=src,
                            ev_aux=spec["ev_aux"] if spec["aux"] else "UNAVAILABLE", src_aux=spec["src_aux"],
                            note=note + " The object is the converted form of %s; its base carries %s. %s" % (row["name"], " ".join(spec["systems"]), when), status="proposed",
                            new_intro="%d-%d" % intro, new_retire=new_retire, available_only_as_upgrade=avail_only, new_json=""))
        # grouping-era dual-brake conversions of air-braked locomotives and tenders
        if co in GROUPING_CONVERSION and spec["kind"] in ("loco", "tender") and AIR in spec["systems"]:
            intro, ev, note = GROUPING_CONVERSION[co]
            new_retire, avail_only = conversion_availability(row, intro, upgrade_only=True)
            nspec = dict(spec)
            nspec.update(systems=[AIR, V], req=[AIR, V], ev=ev, src=B1 + "; " + B2)
            fp, fr, fra = masks(nspec, "front", rf in ("front", "both"))
            rp, rr, rra = masks(nspec, "rear", rf in ("rear", "both"))
            out.append(dict(file=row["file"], name=row["name"] + "-dual", new_object=1, base_name=row["name"], waytype=row["waytype"],
                            kind=spec["kind"], company=co, front_cpl=spec["cpl_front"], rear_cpl=spec["cpl_rear"], role=spec["role"],
                            systems="air vacuum", aux=" ".join(spec["aux"]), requirement_face=rf, guard=guard if has_guard_key else "none",
                            front_provides=" ".join(fp), front_requires=" ".join(fr), front_requires_any=" ".join(fra),
                            rear_provides=" ".join(rp), rear_requires=" ".join(rr), rear_requires_any=" ".join(rra),
                            rule=spec["rule"] + " [dual conversion]", ev_cpl=spec["ev_cpl"], src_cpl=spec["src_cpl"], ev_brk=ev, src_brk=B1 + "; " + B2,
                            ev_aux=spec["ev_aux"] if spec["aux"] else "UNAVAILABLE", src_aux=spec["src_aux"],
                            note=note + " The conversion applies to existing stock and is obtainable only by upgrading the base object from %d-%02d." % intro, status="proposed",
                            new_intro="%d-%d" % intro, new_retire=new_retire, available_only_as_upgrade=avail_only, new_json=""))
        # through-piped variants
        if stem(row) in PIPED and row["name"].count("-") <= 2:
            pass
    for base_stem, (systems, ev, note, zero_force) in PIPED.items():
        base_rows = [r for r in rows if stem(r) == base_stem]
        if not base_rows:
            continue
        base = base_rows[0]
        row = base
        spec = classify(row, by_name)
        rf = requirement_face(row)
        nspec = dict(spec)
        nspec.update(systems=sorted(systems), req=[], role="piped", ev=ev, src=B2, note=note)
        fp, fr, fra = masks(nspec, "front", False)
        rp, rr, rra = masks(nspec, "rear", False)
        out.append(dict(file=row["file"], name=row["name"] + "-piped", new_object=1, base_name=row["name"], waytype=row["waytype"],
                        kind=spec["kind"], company="", front_cpl=spec["cpl_front"], rear_cpl=spec["cpl_rear"], role="piped",
                        systems=" ".join(sorted(systems)), aux="", requirement_face=rf,
                        guard="vehicle" if "staff[2]=" in row["staff"] else "none", new_brake_force="0" if zero_force else "",
                        front_provides=" ".join(fp), front_requires=" ".join(fr), front_requires_any=" ".join(fra),
                        rear_provides=" ".join(rp), rear_requires=" ".join(rr), rear_requires_any=" ".join(rra),
                        rule="piped variant of " + base_stem, ev_cpl=spec["ev_cpl"], src_cpl=spec["src_cpl"], ev_brk=ev, src_brk=B2,
                        ev_aux="UNAVAILABLE", src_aux="", note=note + " Piped only: the pipe runs through; the brake blocks are worked by hand.", status="proposed",
                        new_intro=row["intro"], new_json=""))
    # Modernisation-plan diesel heating variants, user direction 2026-12-21.
    AUX_T = ("steam_heat", "electric_supply")
    _by_name_out = {r["name"]: r for r in out}
    for base, ch in hv.BASE_CHANGES.items():
        r = _by_name_out.get(base)
        if r is None:
            continue
        aux_new = ch.get("aux", r["aux"])
        r["aux"] = aux_new
        for col in ("front_provides", "rear_provides"):
            toks = [t for t in r[col].split() if t not in AUX_T]
            if aux_new:
                toks += aux_new.split()
            r[col] = " ".join(toks)
        if ch.get("note_suffix") and "base object is Class" not in r["note"]:
            r["note"] = (r["note"] + ch["note_suffix"]).strip()
    _new_variant_rows = []
    for spec in hv.VARIANTS:
        base = _by_name_out.get(spec["base"])
        if base is None:
            continue
        r = {k: base.get(k, "") for k in base}
        r.update({
            "file": spec["file"], "name": spec["name"], "new_object": "1",
            "base_name": spec["base"], "kind": base["kind"], "role": "powered",
            "aux": spec["aux"], "guard": "none",
            "rule": "heating variant of %s [modernisation-plan diesel]" % spec["base"],
            "ev_aux": "STATED" if spec["aux"] else "UNAVAILABLE",
            "src_aux": hv.RESEARCH_DOC if spec["aux"] else "",
            "note": spec["note"] + " Source: " + spec["source"] + ". [USER-DIRECTION:2026-12-21]",
            "new_intro": "%d-%d" % spec["intro"],
            "new_retire": ("%d-%d" % spec["retire"]) if spec["retire"] else "",
            "available_only_as_upgrade": "1" if spec["upgrade_only"] else "0",
            "new_brake_force": "",
            "status": "applied", "approved_by": "user direction 2026-12-21",
            "approved_date": "2026-12-21",
        })
        toks = [t for t in base["front_provides"].split() if t not in AUX_T]
        if spec["aux"]:
            toks += spec["aux"].split()
        r["front_provides"] = " ".join(toks)
        r["rear_provides"] = " ".join(toks)
        r["front_requires"] = "drawhook"
        r["rear_requires"] = "drawhook"
        r["front_requires_any"] = ""
        r["rear_requires_any"] = ""
        _by_name_out[spec["name"]] = r
        _new_variant_rows.append(r)
    _out2 = []
    _inserted = set()
    for r in out:
        _out2.append(r)
        if r["name"] in {sp["base"] for sp in hv.VARIANTS} and r["name"] not in _inserted:
            for sp in hv.VARIANTS:
                if sp["base"] == r["name"]:
                    _out2.append(_by_name_out[sp["name"]])
                    _inserted.add(sp["name"])
    for r in _new_variant_rows:
        if r["name"] not in _inserted:
            _out2.append(r)
    out[:] = _out2

    # Coaching-stock constraint (category 16), user direction 2026-12-21.
    # Provides: every standard-gauge passenger coaching vehicle, Mark 1 and
    # earlier as well as Mark 2 and later, so that Mark 1 and earlier coaches can
    # couple to Mark 2 and later stock.
    # Requires and any/any placement: non-brake coaching stock up to and including
    # Mark 1 whose two faces are decided by categories (no named partner list on
    # either face).
    import re as _re
    _MK2 = _re.compile(r"mk(?:2|3|4|5)|mark ?(?:2|3|4|5)", _re.I)
    _CACHE = {}
    def _face_states(rel, name):
        key = (rel, name)
        if key in _CACHE:
            return _CACHE[key]
        path = os.path.join(cl.NEW, rel)
        prev, nxt = [], []
        if os.path.exists(path):
            txt = open(path, encoding="utf-8", errors="replace").read()
            for b in _re.split(r"\n\s*-{2,}\s*\n", txt):
                m = _re.search(r"^name\s*=\s*(.*)$", b, _re.M)
                if not m or m.group(1).strip() != name:
                    continue
                for ln in b.splitlines():
                    mm = _re.match(r"^Constraint\[(Prev|Next)\]\[\d+\]\s*=\s*(.*)$", ln.strip(), _re.I)
                    if mm:
                        (prev if mm.group(1).lower() == "prev" else nxt).append(mm.group(2).strip())
                break
        def st(v):
            if not v:
                return "free"
            if len(v) == 1 and v[0].lower() == "any":
                return "any"
            return "list"
        _CACHE[key] = (st(prev), st(nxt))
        return _CACHE[key]
    for r in out:
        if r["kind"] != "coach" or r["waytype"] != "track":
            continue
        for col in ("front_provides", "rear_provides"):
            names = r[col].split()
            if "coaching_stock" not in names:
                names.append("coaching_stock")
                r[col] = " ".join(names)
        if r["guard"] in ("consist", "vehicle") or r["role"] not in ("fitted", "unfitted"):
            continue
        if _MK2.search(r["name"] + " " + r["file"]):
            continue
        ps, ns = _face_states(r["file"], r["name"])
        if ps in ("any", "free") and ns in ("any", "free"):
            for col in ("front_requires", "rear_requires"):
                names = r[col].split()
                if "coaching_stock" not in names:
                    names.append("coaching_stock")
                    r[col] = " ".join(names)
            if "coaching_stock" not in r["note"]:
                r["note"] = (r["note"] + " Coaching-stock constraint (category 16): both faces provide and require coaching_stock and are interior-only while this rule applies to Mark 1 and earlier coaching stock; [USER-DIRECTION:2026-12-21].").strip()
    cols = ["file", "name", "new_object", "base_name", "waytype", "kind", "company", "front_cpl", "rear_cpl", "role", "systems", "aux",
            "requirement_face", "guard", "front_provides", "front_requires", "front_requires_any", "rear_provides", "rear_requires",
            "rear_requires_any", "rule", "ev_cpl", "src_cpl", "ev_brk", "src_brk", "ev_aux", "src_aux", "note", "new_intro",
            "new_retire", "available_only_as_upgrade", "new_brake_force", "status", "approved_by", "approved_date"]
    prev_meta = {}
    if os.path.exists(OUT):
        with open(OUT, encoding="utf-8") as fh:
            prev_meta = {r["name"]: r for r in csv.DictReader(fh)}
    for r in out:
        old = prev_meta.get(r["name"], {})
        for key in ("status", "approved_by", "approved_date"):
            if old.get(key):
                r[key] = old[key]
            else:
                r.setdefault(key, "")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in out:
            r.setdefault("new_intro", "")
            r.setdefault("new_retire", "")
            r.setdefault("available_only_as_upgrade", "")
            r.setdefault("new_brake_force", "")
            w.writerow(r)
    print("rows", len(out), "->", OUT)
    for key in ("ev_cpl", "ev_brk", "role"):
        print(key, {k[1]: v for k, v in diag.items() if k[0] == key})
    print("guards", Counter(r["guard"] for r in out))
    conf = [r["name"] for r in out if r["role"] == "fitted" and len(set(r["front_requires_any"].split()) & {"vacuum", "simple_vacuum", "air", "ep", "chain"}) > 1]
    print("fitted rows whose front face needs any of several brakes:", len(conf), conf[:20])
    print("unmatched files:", len(unmatched), sorted(unmatched)[:40])
    braked = [r for r in out if r["new_object"] == 0 and r["waytype"] == "track"]
    bf0 = [(r["name"], r["role"], r["systems"]) for r in braked if by_name[r["name"]]["brake_force"] == "0" and r["role"] == "fitted"]
    print("fitted objects with brake_force=0:", len(bf0), bf0[:12])
    bfpos = [(r["name"], r["role"], r["systems"]) for r in braked if by_name[r["name"]]["brake_force"] not in ("", "0") and r["role"] == "unfitted"]
    print("unfitted objects with a positive brake_force (hand brakes):", len(bfpos))


if __name__ == "__main__":
    main()
