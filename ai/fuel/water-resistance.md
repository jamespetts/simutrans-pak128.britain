# Water resistance coefficients

**Status 2026-12-04.** Derived from the three-term hull model in
`New/ai/fuel/water-root-cause/hull_model.py`; not applied to `.dat` files yet.

**Covers**: `water_resistance` for every displacement hull outside `boats/holds/`.
The engine reads the coefficient as hundredths of a newton per (metre per
second) squared and scales it by `(mass / fuel_ref_weight)^(2/3)`. The
coefficient is the model's total hull resistance at the reference
displacement and coded speed, less the `0.002 * m * g` low-speed residual
that the vehicle rolling coefficient and the water way base already supply.

## Method

The model is `R = R_friction + R_wave + R_air`, with the ITTC-57 friction
line and a 1.20 form factor, a wave term calibrated on MV Balmoral at 16.5 kn
on 1,180 kW, and an air term `0.5 * rho_air * 0.8 * (0.10 L B) * V^2`.
The hull type sets `L = k * nabla^(1/3)`, the block coefficient and the
propulsive coefficient. The derivation is in
`simutrans-extended-sources/ai/ex-15/water-physics-root-cause.md` section 5.

The coefficient written is `(R_total - 0.002 * m * g) / V^2`. The deduction
is the engine's existing rolling-plus-way-base term for water: the vehicle
rolling default 0.001 and the way base 0.001. Including it in
`water_resistance` would charge the same resistance twice.

## Coverage

- rows: 191
- skipped: hold module: 129
- skipped: non-displacement: 25

Hold modules in `boats/holds/` are not separate hulls: their cargo mass is
carried by the parent hull's live mass, and the parent hull's coefficient is
scaled by the whole consist mass. Giving a hold its own coefficient would
charge the same displacement twice. Non-displacement craft (hovercraft and
fast ferries) take `air_resistance`, not `water_resistance`; their values are
in [water-nondisplacement-drag](water-nondisplacement-drag.md).

## Limit

The waterline length is estimated for most hulls, and the hull type is
assigned from the object name. The values are model parameters, graded
`DERIVED` and confidence `medium`, not measurements. The study records the
individual cases where a documented waterline length would change the verdict
in `New/ai/fuel/water-data-corrections.md` section 2.
