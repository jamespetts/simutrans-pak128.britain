---
status: draft
verified: New working tree @ b5127b02f plus the 2026-12-03 scoping run
---
# Fuel consumption: which rail classes the calibration error affects

**Covers**: the rail vehicle classes whose `fuel_per_km` is materially wrong because the
calibration formula ignored the engine's full-power branch. The error itself is A1 in
[consistency-anomalies](../consistency-anomalies.md); the charge law and the refit are in
[rail-class-audit](rail-class-audit.md). The per-class figures are in
[rail-scope.csv](rail-scope.csv), produced by [rail_scope.py](rail_scope.py).

## 1. The measure

The engine charges `fuel_per_km` per kilometre and adds `fuel_per_km x calibration_speed` per
hour while the convoy accelerates. For a service with stop spacing `d`, the total is therefore

    charge = base x distance x (1 + calibration_speed x t_accel / (3600 x d))

so the overcharge relative to the rate the figure was fitted to is

    share = calibration_speed x t_accel / (3600 x d)

`t_accel` is the time the class spends accelerating in one stop-start cycle at spacing `d`. Write
`A = calibration_speed x t_accel / 3600`, the distance the class covers at line speed while it
accelerates. Then `share = A / d`, and

    d10 = 10 x A

is the stop spacing at which the overcharge falls to 10 per cent. A class is materially affected
when it works stops closer together than `d10`.

`t_accel` is computed by the harness in [rail_audit.py](rail_audit.py) on the engine's own
physics, so the share is what the engine will charge in the game, whatever the merits of the
resistance data. The resistance model affects whether the *base* is right, not the share.

## 2. Method and assumptions

The script groups the objects in each `.dat` file by their `speed` value, which separates the
classes in a file that holds more than one. For each group:

- a group whose members carry payload is a multiple unit or railcar and is simulated as it stands;
- a group with no payload is a locomotive or power car, so a trailing load is added. The reported
  case is 1,000 t, the freight duty that the CP6 and Rail Partners evidence covers; the CSV
  carries a `share_400t_100km` column for the 400 t passenger case;
- `tractive_effort` is used where the file sets it; where it is absent the engine's own fallback
  of `power / 10` is applied (`vehicle_desc_t::get_power_force_ratio`, track waytype).

The class type is assigned from the way type, the `london-underground` folder and whether the
group is a unit. It does not depend on the name.

Typical stop spacing per type, used only for the summary; the CSV gives every share
independently of these:

| type | spacing |
|---|---:|
| tram | 0.5 km |
| underground | 1 km |
| electric multiple unit | 3 km |
| diesel multiple unit | 10 km |
| electric and diesel locomotives | 100 km (freight), 40 km (passenger) |
| maglev | 80 km |

307 class groups carry fuel; steam and the horse-drawn vehicles are out of scope.

## 3. Results

Overcharge at the typical spacing; `n` is the number of class groups.

| type | n | median d10 | 0.5 km | 1 km | 3 km | 10 km | 40 km | 100 km |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| tram | 44 | 3.1 km | 0.58 | 0.31 | 0.10 | 0.03 | 0.01 | 0.00 |
| underground | 45 | 7.8 km | 1.03 | 0.73 | 0.26 | 0.08 | 0.02 | 0.01 |
| electric multiple unit | 90 | 45.5 km | 2.00 | 1.56 | 1.18 | 0.46 | 0.11 | 0.05 |
| diesel multiple unit | 58 | 38.9 km | 1.78 | 1.49 | 1.13 | 0.39 | 0.10 | 0.04 |
| electric locomotive | 21 | 260 km | 4.89 | 3.66 | 2.51 | 1.69 | 0.65 | 0.26 |
| diesel locomotive | 41 | 358 km | 5.18 | 3.95 | 2.72 | 1.83 | 0.90 | 0.36 |
| maglev | 8 | 87 km | 1.00 | 0.73 | 0.54 | 0.47 | 0.22 | 0.09 |

The locomotive rows are at the 1,000 t freight load. A 400 t passenger load shortens the
acceleration time, so a passenger-worked locomotive's d10 is about 0.4 times the figure shown
(median across 62 locomotive groups; the range is 0.08 to 0.53). The CSV's `share_400t_100km`
column gives the case.

Counts at the type's typical spacing:

| type | spacing | median share | over 25 per cent | over 50 per cent |
|---|---:|---:|---:|---:|
| tram | 0.5 km | 0.58 | 28 of 44 | 25 of 44 |
| underground | 1 km | 0.73 | 45 of 45 | 37 of 45 |
| electric multiple unit | 3 km | 1.18 | 89 of 90 | 84 of 90 |
| diesel multiple unit | 10 km | 0.39 | 51 of 58 | 15 of 58 |
| electric locomotive | 100 km | 0.26 | 11 of 21 | 0 of 21 |
| diesel locomotive | 100 km | 0.36 | 31 of 41 | 11 of 41 |
| maglev | 80 km | 0.11 | 2 of 8 | 2 of 8 |

## 4. Which classes are affected

Every fuelled class carries a non-zero overcharge, because every service accelerates. The
question is where it is material. Using 25 per cent as the materiality threshold, which is the
scatter of the measured anchors themselves:

- **Materially affected without qualification**: the London Underground fleet (45 of 45), the
  electric multiple units (89 of 90) and the trams (28 of 44). These work stops far closer
  together than their d10, so the engine charges 58 to 118 per cent above the rate the figures
  were fitted to.
- **Materially affected for part of the fleet**: the diesel multiple units (51 of 58) and the
  locomotives (42 of 62 at 1,000 t). A DMU on 10 km stops is 39 per cent over; a locomotive on
  100 km freight is 26 to 36 per cent over; a locomotive on shorter runs or a passenger duty is
  worse.
- **Not material**: the maglevs (2 of 8) and the small number of intercity electric classes whose
  service spacing exceeds their d10. Even these are 5 to 10 per cent over.

So the anomaly is fleet-wide in effect, not a defect of the stop-start classes alone. 257 of the
307 class groups are more than 25 per cent above their fitted rate at a spacing typical of their
type. The largest absolute overcharges are the high-power express units: the Class 390 and
Class 373 are charged 3.6 to 4.2 times their fitted rate at a 1 km spacing, and 13 to 14 per cent
above it at 100 km.

## 5. What this means for the refit

The refit in [rail-class-audit](rail-class-audit.md) section 6 must therefore cover the whole
fuelled fleet, not a subset. The order of work should follow the materiality:

1. trams and underground stock, where the service spacing is well defined and the error is over
   50 per cent for most classes;
2. suburban and regional multiple units, where the spacing needs a service assumption per class;
3. intercity multiple units and locomotives, where the spacing is long and the error is 10 to
   40 per cent;
4. maglev, which is closest to acceptable.

The share is relative to the rate the figure was fitted to, so it measures the systematic error,
not the total error. The total error also contains the difference between the fleet factor and
each class's own measured ratio ([rail-class-audit](rail-class-audit.md), finding F2). A class
whose measured ratio is better than the fleet average will show a smaller net error than its
share, and one whose ratio is worse will show a larger one.

## Limits

- The typical spacings are assumptions. The CSV gives the share at every spacing so that a
  different assumption can be read off without re-running the model.
- The locomotive rows assume a 1,000 t load. A passenger-worked locomotive has about 0.4 times
  the share at the same spacing (median), so a passenger duty is less affected than the table's
  locomotive rows suggest.
- The type classification is mechanical (way type, folder, payload). A class that works a service
  unlike its type will be mis-summarised; its CSV row is still correct for the spacing named.
- The share is exact for the engine's physics, and the engine's physics is the authority on what
  the player is charged. If the resistance data is later corrected, the shares change and this
  scoping must be re-run.

## Open questions

- Should the materiality threshold be 10 per cent (the calibration noise floor) rather than
  25 per cent (the measured scatter)? At 10 per cent, 298 of the 307 groups qualify at their
  typical spacing.
- Should a class working both a stopping and a long-distance diagram be fitted to the stopping
  one, which is the larger error, or split into two objects?
