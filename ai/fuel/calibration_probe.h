/*
 * Engine probe for gate 4 of the fuel recalibration (2026-12-03).
 *
 * The movement loop reproduces convoi_t::sync_step() in the DRIVING state:
 *
 *   calc_acceleration(delta_t)   -> convoy_t::calc_move(), which sets
 *                                   fuel_step.work / .distance / .seconds / .braking
 *   do_drive(sp_soll)            -> moves floor(sp_soll / 4096) whole vehicle steps and
 *                                   calls vehicle_t::update_bookkeeping(distance >> 12),
 *                                   which calls consume_fuel(steps)
 *   sp_soll &= 0x0FFF            -> the sub-step yard remainder is carried
 *
 * The probe therefore calls consume_fuel() with the same integer step count the engine
 * passes, not with a per-frame distance estimate. delta_t is 40 ticks, the normal-speed
 * frame of karte_t::interactive() at 25 frames per second and time_multiplier 16
 * ((1000/25)*16/16 = 40).
 *
 * A hand check column records, for every leg, the charge that
 * vehicle_t::calc_fuel_consumption() should produce from the accumulated fuel_step work
 * and seconds (sfc * net work / 3.6e6 + aux * seconds / 3600), so that the harness can be
 * validated against arithmetic rather than against itself.
 */

#include "simworld.h"
#include "simconvoi.h"
#include "vehicle/vehicle.h"
#include "vehicle/air_vehicle.h"
#include "bauer/vehikelbauer.h"
#include "obj/wayobj.h"
#include <cstdio>
#include <cmath>
#include <cstring>

static const int PROBE_DELTA_T = 40; // ticks per sync_step at normal speed

enum formation_t {
	formation_single,
	formation_freight,      // locomotive + 30 PieceContainer
	formation_unit357,      // 4 cars, 3 powered
	formation_unit390,      // 9 cars
	formation_unit91,       // Class 91 + 9 Mk4 + DVT
	formation_unit170,      // 3 cars
	formation_steam,        // locomotive + tender + N Mk1 coaches
	formation_ship,         // hull + mail hold
	formation_lorry,        // tractor + trailer
	formation_hst           // Class 43 + 7 Mk3 + Class 43Rear
};

struct probe_case_t {
	const char *id;
	const char *label;
	const char *first;
	formation_t formation;
	int sections;           // extra coaches for formation_steam, else unused
	double payload_t;       // payload added to the consist (on the leading section)
	double leg_km;
	double limit_kmh;
	int legs;
	double undulation_m;    // gradient amplitude in metres per 20 km sine; 0 = level
	int base_friction;      // per mille, the way's own resistance (1 rail/tram, 4 road)
	bool flying;
	const char *unit;
};

static const double UNDULATION_WAVELENGTH_M = 20000.; // one full sine over 20 km
static const double PROBE_PI = 3.14159265358979323846;

static vehicle_t *add_section(karte_t *world, convoi_t *convoy, const char *name)
{
	const vehicle_desc_t *desc = vehicle_builder_t::get_info(name);
	if (desc == NULL)
	{
		fprintf(stderr, "PROBE: missing object %s\n", name);
		abort();
	}
	vehicle_t *v = vehicle_builder_t::build(world->lookup_kartenboden(koord(1, 1))->get_pos(),
		world->get_player(0), NULL, desc);
	convoy->add_vehicle(v);
	v->cnv = convoy;
	v->speed_limit = vehicle_t::speed_unlimited();
	v->sum_weight = desc->get_weight();
	v->current_friction = 0;
	return v;
}

static void build_formation(karte_t *world, convoi_t *convoy, const probe_case_t &c)
{
	switch (c.formation) {
		case formation_single:
			add_section(world, convoy, c.first);
			break;
		case formation_freight:
			add_section(world, convoy, c.first);
			for (int i = 0; i < 30; i++) add_section(world, convoy, "PieceContainer");
			break;
		case formation_unit357:
			add_section(world, convoy, "c2c-357(front)");
			add_section(world, convoy, "c2c-357(centre1)");
			add_section(world, convoy, "c2c-357(centre2)");
			add_section(world, convoy, "c2c-357(rear)");
			break;
		case formation_unit390:
			for (const char *n : {"BR-390FrontCab", "BR-390PoweredCoach", "BR-390Coach",
			                      "BR-390PoweredCoachFirst", "BR-390FrontPantograph",
			                      "BR-390RearPantograph", "BR-390Coach", "BR-390PoweredCoach",
			                      "BR-390RearCab"})
				add_section(world, convoy, n);
			break;
		case formation_unit91:
			add_section(world, convoy, "BR-Class91");
			for (int i = 0; i < 9; i++) add_section(world, convoy, "BR-Mk4-TSO");
			add_section(world, convoy, "BR-Mk4-DVT");
			break;
		case formation_unit170:
			add_section(world, convoy, "BR-170Front");
			add_section(world, convoy, "BR-170Middle");
			add_section(world, convoy, "BR-170Rear");
			break;
		case formation_hst:
			// 2 x Class 43 power car + 7 Mk3 carriages: the user's original
			// manual acceleration test formation.
			add_section(world, convoy, "BR-Class43");
			for (int i = 0; i < 7; i++) add_section(world, convoy, "BR-Mk3-TSO");
			add_section(world, convoy, "BR-Class43Rear");
			break;
		case formation_steam:
			add_section(world, convoy, c.first);
			{
				// The tender is the second section in each steam file.
				const char *tender = c.first[0] == 'L' && c.first[1] == 'M' ? "LMS-Stanier-5MT-Tender"
					: (c.first[1] == 'W' ? "GWR-Castle-Tender" : "LNER-A4-Tender");
				add_section(world, convoy, tender);
			}
			for (int i = 0; i < c.sections; i++) add_section(world, convoy, "BR-Mk1-TSO");
			break;
		case formation_ship:
			add_section(world, convoy, c.first);
			add_section(world, convoy, "SSGreatWesternAddMail");
			break;
		case formation_lorry:
			add_section(world, convoy, "LeylandDAF95Artic");
			add_section(world, convoy, "LargeArticTrailerBulk");
			break;
	}
	vehicle_t *first = convoy->get_vehicle(0);
	first->set_leading(true);
	for (unsigned i = 0; i < convoy->get_vehicle_count(); i++)
		convoy->get_vehicle(i)->current_friction = (sint16)c.base_friction;
	// Load the fuel mass for the leg so the live mass is the engine's live mass:
	// tare plus the mode's fuel plus the controlled payload. The old harness set
	// sum_weight directly, which left the new fuel-mass state at zero and made an
	// aircraft charge on its tare weight.
	for (unsigned i = 0; i < convoy->get_vehicle_count(); i++)
	{
		convoy->get_vehicle(i)->refuel_for_leg((uint64)(c.leg_km * 1000.0), true);
	}
	// Payload is added to the leading section so that the consist total is the stated test
	// mass. The engine charges the consist total, so only the sum matters; the gate document
	// records the load as a controlled test input.
	if (c.payload_t != 0)
		first->sum_weight = (sint32)(first->sum_weight + c.payload_t * 1000.);
	if (c.flying && convoy->get_vehicle_count() > 0)
	{
		air_vehicle_t *av = dynamic_cast<air_vehicle_t *>(first);
		if (av != NULL) av->set_event_index(air_vehicle_t::flying, 0, 0, 0);
	}
}

// The charge vehicle_t::calc_fuel_consumption() must produce for one movement frame,
// summed over the sections that support the active mode.
static double frame_expected_charge(convoi_t *convoy, const convoi_t::fuel_step_t &step)
{
	double work = step.work.to_double();
	double positive = 0, braking = 0;
	if (step.braking)
	{
		if (work < 0) braking = -work;
	}
	else if (work > 0)
	{
		positive = work;
	}
	else
	{
		braking = -work;
	}
	double expected = 0;
	for (unsigned i = 0; i < convoy->get_vehicle_count(); i++)
	{
		vehicle_t *v = convoy->get_vehicle(i);
		const vehicle_desc_t *d = v->get_desc();
		const uint8 mode = d->get_mode_index(convoy->get_traction_mode());
		if (mode == 0xFF || d->get_mode_power(mode) == 0 || d->get_fuel_per_kwh(mode) == 0) continue;
		const double sfc = d->get_fuel_per_kwh(mode);
		const double regen = d->get_regen_braking_percent(mode) / 100.;
		const double share = convoy->get_fuel_traction_share(*v).to_double();
		const double aux = v->get_fuel_aux_rate(mode).to_double();
		// fuel_per_kwh is per engine or motor output kWh; the engine converts the
		// rail or wheel work through the same transmission the movement uses.
		double charge_work = positive - regen * braking;
		if (d->is_specific_fuel_consumption_at_output(mode))
		{
			const double transmission = d->get_transmission_factor(mode).to_double();
			charge_work = transmission > 0. ? charge_work / transmission : 0.;
		}
		expected += share * sfc * charge_work / 3600000. + aux * step.seconds.to_double() / 3600.;
	}
	return expected;
}

struct leg_result_t {
	double distance_m, seconds, peak_kmh, wheel_kwh, brake_kwh;
	double medium_kwh, slope_kwh, fuel_rolling, fuel_air;
	double medium_force, mid_speed, frame_distance;
	double steps, frames_charged, expected_units;
	double fuel_units;
	double time_to_limit;
};

static leg_result_t run_leg(karte_t *world, convoi_t *convoy, const probe_case_t &c, unsigned mode)
{
	const settings_t &settings = world->get_settings();
	const double meters_per_step = settings.get_meters_per_tile() / 256.;
	const double leg_m = c.leg_km * 1000.;
	leg_result_t result;
	memset(&result, 0, sizeof(result));
	(void)mode;

	for (unsigned i = 0; i < convoy->get_vehicle_count(); i++)
	{
		vehicle_t *v = convoy->get_vehicle(i);
		v->fuel_used_this_trip = 0;
		memset(v->fuel_remainder_milli, 0, sizeof(v->fuel_remainder_milli));
	}
	convoy->akt_speed = 0;
	float32e8_t speed_ms = float32e8_t::zero;
	double distance_m = 0;
	bool stopping = false;
	sint32 sp_soll = 0; // yards accumulated since the last whole-step move

	for (int frame = 0; frame < 40000000; frame++)
	{
		if (c.undulation_m != 0)
		{
			const double phase = 2. * PROBE_PI * distance_m / UNDULATION_WAVELENGTH_M;
			const sint16 gradient = (sint16)lround(c.undulation_m * sin(phase));
			for (unsigned i = 0; i < convoy->get_vehicle_count(); i++)
				convoy->get_vehicle(i)->current_friction = c.base_friction + gradient;
			convoy->invalidate_weight_summary();
		}
		const auto &mass = convoy->get_weight_summary();
		const double v_now = speed_ms.to_double();
		const double braking_distance_m = convoy->calc_min_braking_distance(mass, speed_ms).to_double();
		if (distance_m + braking_distance_m + v_now * .5 >= leg_m) stopping = true;
		convoy->akt_speed_soll = kmh_to_speed(stopping ? 0 : (sint32)lround(c.limit_kmh));
		sint32 yards = 0;
		convoy->calc_move(settings, PROBE_DELTA_T, convoy->akt_speed_soll, 0, 100000000, 100000000,
			convoy->akt_speed, yards, speed_ms);
		// The engine charges the per-mode auxiliary by time in every active
		// service state, including a station stop. This loop must do the same;
		// the movement charge no longer contains an auxiliary term.
		const float32e8_t frame_seconds = settings.ticks_to_seconds(PROBE_DELTA_T);
		for (unsigned i = 0; i < convoy->get_vehicle_count(); i++)
		{
			convoy->get_vehicle(i)->charge_standing_aux(frame_seconds);
		}

		sp_soll += yards;
		const sint32 steps = sp_soll >> YARDS_PER_VEHICLE_STEP_SHIFT;
		if (steps > 0)
		{
			const convoi_t::fuel_step_t &step = convoy->get_fuel_step();
			result.expected_units += frame_expected_charge(convoy, step);
			result.steps += steps;
			result.frames_charged += 1;
			double work = step.work.to_double();
			double positive = 0, braking = 0;
			if (step.braking) { if (work < 0) braking = -work; }
			else if (work > 0) positive = work;
			else braking = -work;
			result.wheel_kwh += positive / 3600000.;
			result.brake_kwh += braking / 3600000.;
			const double medium_force = step.resistance.to_double();
			if (step.mid_speed.to_double() > 5.)
			{
				result.medium_force = medium_force;
				result.mid_speed = step.mid_speed.to_double();
				result.frame_distance = yards / 4096. * meters_per_step;
			}
			const double slope_force = 9.80665 * mass.weight_sin.to_double();
			result.medium_kwh += medium_force * (yards / 4096. * meters_per_step) / 3600000.;
			result.slope_kwh += slope_force * (yards / 4096. * meters_per_step) / 3600000.;
			result.fuel_rolling = 9.80665 * convoy->get_adverse_summary().fr.to_double() * mass.weight / 1000.;
			result.fuel_air = convoy->get_adverse_summary().cf.to_double();
			for (unsigned i = 0; i < convoy->get_vehicle_count(); i++)
			{
				vehicle_t *v = convoy->get_vehicle(i);
				if (v->get_desc()->get_mode_index(convoy->get_traction_mode()) != 0xFF
					&& v->get_desc()->get_mode_power(v->get_desc()->get_mode_index(convoy->get_traction_mode())) > 0)
					v->consume_fuel(steps);
			}
			sp_soll -= steps << YARDS_PER_VEHICLE_STEP_SHIFT;
		}
		const double final_speed_ms = speed_ms.to_double();
		distance_m += yards / 4096. * meters_per_step;
		result.seconds += settings.ticks_to_seconds(PROBE_DELTA_T).to_double();
		result.peak_kmh = std::max(result.peak_kmh, final_speed_ms * 3.6);
		if (result.time_to_limit == 0. && c.limit_kmh > 0. && final_speed_ms * 3.6 >= c.limit_kmh - 0.1)
		{
			result.time_to_limit = result.seconds;
		}
		if (stopping && final_speed_ms < .05) break;
		if (frame == 39999999) abort();
	}
	result.distance_m = distance_m;
	for (unsigned i = 0; i < convoy->get_vehicle_count(); i++)
		result.fuel_units += convoy->get_vehicle(i)->fuel_used_this_trip;
	return result;
}

static void print_journey(FILE *out, FILE *hand, const probe_case_t &c, unsigned mode,
	const leg_result_t &r, double mass_t, const char *unit)
{
	const double km = r.distance_m / 1000.;
	const double per_km = km > 0 ? r.fuel_units / km : 0;
	fprintf(out, "%s,%s,%u,%.2f,%.4f,%d,%.2f,%.2f,%.4f,%.4f,%.4f,%.4f,%.4f,%.2f,%.4f,%.1f,%.4f,%.4f,%.0f,%.0f,%s\n",
		c.id, c.label, mode, mass_t, km, (int)lround(c.limit_kmh), r.seconds / 60., r.peak_kmh, per_km,
		r.wheel_kwh / std::max(km, 1e-9), r.brake_kwh / std::max(km, 1e-9),
		r.medium_kwh / std::max(km, 1e-9), r.slope_kwh / std::max(km, 1e-9),
		r.fuel_rolling, r.fuel_air, r.medium_force, r.mid_speed, r.frame_distance,
		r.steps, r.frames_charged, unit);
	fprintf(hand, "%s,%s,%.4f,%.0f,%.4f,%.4f,%.4f,%.4f,%s\n", c.id, c.label, km, r.steps,
		r.expected_units / std::max(km, 1e-9), per_km,
		r.expected_units > 0 ? per_km / (r.expected_units / std::max(km, 1e-9)) : 0,
		r.expected_units, unit);
}

static void run_cases(karte_t *world)
{
	FILE *out = fopen("../calibration-journeys.csv", "w");
	FILE *hand = fopen("../calibration-handcheck.csv", "w");
	fprintf(out, "check,label,mode,mass_t,distance_km,limit_kmh,minutes,peak_kmh,charged_per_km,"
	             "mech_kWh_per_km,brake_kWh_per_km,medium_kWh_per_km,slope_kWh_per_km,"
	             "fuel_rolling_kg,air_cf,medium_force_N,mid_speed_ms,frame_m,steps,frames,unit\n");
	fprintf(hand, "check,label,distance_km,steps,expected_per_km,charged_per_km,charge_ratio,"
	              "expected_total_units,unit\n");

	const probe_case_t cases[] = {
		// 1-2: Steer 2025 intermodal flow, 513 t payload. The probe has no gradient profile:
		// these are level-route proxies, labelled as such. 1b/2b are a stated sensitivity at
		// +-0.25 per cent (2.5 per mille) over a 20 km sine, not the gate route.
		{"1", "Class 66 + 30 containers 60 km level proxy", "BR-Class66", formation_freight, 0, 513, 60, 90, 1, 0, 1, false, "mL/km"},
		{"1b", "Class 66 + 30 containers 60 km +-0.25% 20 km", "BR-Class66", formation_freight, 0, 513, 60, 90, 1, 2.5, 1, false, "mL/km"},
		{"1c", "Class 66 + 30 containers 60 km +-0.5% 20 km", "BR-Class66", formation_freight, 0, 513, 60, 90, 1, 5, 1, false, "mL/km"},
		{"2", "Class 90 + 30 containers 60 km level proxy", "BR-Class90", formation_freight, 0, 513, 60, 90, 1, 0, 1, false, "Wh/km"},
		{"2b", "Class 90 + 30 containers 60 km +-0.25% 20 km", "BR-Class90", formation_freight, 0, 513, 60, 90, 1, 2.5, 1, false, "Wh/km"},
		{"2c", "Class 90 + 30 containers 60 km +-0.5% 20 km", "BR-Class90", formation_freight, 0, 513, 60, 90, 1, 5, 1, false, "Wh/km"},
		// 3-4: Class 357, 3 km and 4.5 km stop spacings, 120 km/h line speed, 110 of 275 seats.
		{"3", "Class 357 four-car 3 km stops", "c2c-357(front)", formation_unit357, 0, 7.7, 3, 120, 1, 0, 1, false, "Wh/km"},
		{"4", "Class 357 four-car 4.5 km stops", "c2c-357(front)", formation_unit357, 0, 7.7, 4.5, 120, 1, 0, 1, false, "Wh/km"},
		// 5-7: 80 km and 8 km stop spacings, loaded as in the deployment table.
		{"5", "Class 390 nine-car 80 km stops", "BR-390FrontCab", formation_unit390, 0, 14.2, 80, 201, 1, 0, 1, false, "Wh/km"},
		{"6", "Class 91 + 9 Mk4 + DVT 80 km", "BR-Class91", formation_unit91, 0, 21, 80, 225, 1, 0, 1, false, "Wh/km"},
		{"7", "Class 170 three-car 8 km stops", "BR-170Front", formation_unit170, 0, 4.7, 8, 130, 1, 0, 1, false, "mL/km"},
		// 8-10: steam with the stated number of coaches, each at tare plus 32 passengers
		// (2.24 t), and at the class calibration speed (half the object maximum).
		{"8", "LMS Black Five + 7 coaches", "LMS-Stanier-5MT", formation_steam, 7, 15.7, 15, 65, 1, 0, 1, false, "g/km"},
		{"9", "GWR Castle + 8 coaches", "GWR-Castle", formation_steam, 8, 17.9, 15, 78, 1, 0, 1, false, "g/km"},
		{"10", "LNER A4 + 9 coaches", "LNER-A4", formation_steam, 9, 20.2, 15, 80, 1, 0, 1, false, "g/km"},
		// 11: the Dewsbury Merryweather on the measured duty: 6 mph average, and the
		// 15 to 25 stops over 3.5 miles that the account records, i.e. one stop per 0.3 km.
		{"11", "Dewsbury Merryweather tram 6 mph 0.3 km stops", "merryweather-standard-2", formation_single, 0, 5, 0.3, 9.7, 3, 0, 1, false, "g/km"},
		// 12-14: road.
		{"12", "Routemaster 0.5 km stop cycle", "Routemaster", formation_single, 0, 3.03, 0.5, 45, 3, 0, 4, false, "mL/km"},
		{"13", "Karrier E6 trolleybus 0.4 km stops", "karrier-e6", formation_single, 0, 2.1, 0.4, 48, 3, 0, 4, false, "Wh/km"},
		{"14", "40 t articulated lorry 85 km/h", "LeylandDAF95Artic", formation_lorry, 0, 21, 10, 85, 1, 0, 4, false, "mL/km"},
		// 15: the displacement-hull speed law, run on a hull that reaches 41 km/h. 41 km/h is
		// 24 knots scaled; 35.875 km/h is the same hull at 21/24 of the speed.
		{"15", "SR Invicta at 41 km/h (24 kn reference)", "SRInvicta", formation_single, 0, 2828, 40, 41, 1, 0, 1, false, "g/km"},
		{"15b", "SR Invicta at 35.9 km/h (21 kn)", "SRInvicta", formation_single, 0, 2828, 40, 35.875, 1, 0, 1, false, "g/km"},
		// 16: SS Great Western at its reference 20 km/h and reference 2,300 t.
		{"16", "SS Great Western 20 km/h", "SSGreatWestern", formation_ship, 0, 0, 50, 20, 1, 0, 1, false, "g/km"},
		// 17-18: air, in the flying state, at the object speed and reference mass.
		{"17", "Airbus A320 1900 km sector", "airbus-a320", formation_single, 0, 10.5, 1900, 828, 1, 0, 0, true, "mL/km"},
		{"18", "Boeing 747-400 11000 km reference sector", "boeing-747-400", formation_single, 0, 29.1, 11000, 907, 1, 0, 0, true, "mL/km"},
		// 19: bi-mode cross-mode check, not a gate row. The same object is run in
		// each declared traction mode; the mechanical work must be identical and
		// only the specific consumption and the auxiliary unit may differ.
		{"19", "Class 99 bi-mode 300 km level", "BR-Class99", formation_single, 0, 0, 300, 80, 1, 0, 1, false, "mixed"},
		{"19b", "Class 800 bi-mode 300 km level", "BR-800FrontMS", formation_single, 0, 0, 300, 80, 1, 0, 1, false, "mixed"},
		{"19c", "Class 93 tri-mode 300 km level", "BR-Class93", formation_single, 0, 0, 300, 80, 1, 0, 1, false, "mixed"},
		{"19d", "Class 73 bi-mode 300 km level", "BR-Class73", formation_single, 0, 0, 300, 80, 1, 0, 1, false, "mixed"},
		{"19e", "Class 74 bi-mode 300 km level", "BR-Class74", formation_single, 0, 0, 300, 80, 1, 0, 1, false, "mixed"},
		{"19f", "Class 801 bi-mode 300 km level", "BR-801MiddleComposite", formation_single, 0, 0, 300, 80, 1, 0, 1, false, "mixed"},
		{"19g", "Class 99 + 30 containers 300 km 80 km/h", "BR-Class99", formation_freight, 0, 513, 300, 80, 1, 0, 1, false, "mixed"},
		// 20-21: the two remaining at-rail candidates at their design speed, solo.
		// No loaded published duty exists; the tare design-speed criterion is the audit's.
		{"20", "Class 88 electric at design speed", "BR-Class88", formation_single, 0, 0, 100, 160, 1, 0, 1, false, "Wh/km"},
		{"21", "Class 93 electric at design speed", "BR-Class93", formation_single, 0, 0, 100, 177, 1, 0, 1, false, "Wh/km"},
	};

	for (const probe_case_t &c : cases)
	{
		convoi_t *convoy = new convoi_t(world->get_player(0));
		convoy->set_state(convoi_t::DRIVING);
		build_formation(world, convoy, c);
		const vehicle_desc_t *desc = convoy->get_vehicle(0)->get_desc();
		for (int mode = 0; mode < desc->get_traction_mode_count(); mode++)
		{
			convoy->traction_mode = desc->get_mode_engine_type(mode);
			convoy->invalidate_vehicle_summary();
			convoy->invalidate_adverse_summary();
			convoy->invalidate_weight_summary();
			const auto &mass = convoy->get_weight_summary();
			const double mass_t = mass.weight / 1000.;
			leg_result_t last;
			memset(&last, 0, sizeof(last));
			for (int leg = 0; leg < c.legs; leg++)
				last = run_leg(world, convoy, c, mode);
			print_journey(out, hand, c, mode, last, mass_t, c.unit);
			fflush(out);
			fflush(hand);
		}
	}
	fclose(out);
	fclose(hand);
}

/*
 * Hand check: one convoy, one calc_move() of exactly 1 km at a steady speed, one
 * consume_fuel() call whose step count is exactly meters_to_steps(1000 m). The charge must
 * equal sfc * F * 1000 / 3.6e6 / transmission + aux * (1000/v) / 3600, with F the engine's
 * own medium force from the weight summary and transmission the gear x power_output_ratio
 * factor the movement uses.
 */
static void hand_checks(karte_t *world)
{
	FILE *out = fopen("../calibration-hand-arithmetic.csv", "w");
	fprintf(out, "model,speed_kmh,topspeed_field,friction,mass_t,weight_sin_kg,slope_N,steps,distance_m,"
	             "fuel_rolling_kg,fuel_air,medium_force_N,work_J,seconds,sfc,aux_units_per_h,"
	             "expected_units,charged_units,ratio\n");
	struct row_t { const char *name; int kmh; double gross_t; bool flying; int friction; };
	const row_t rows[] = {{"BR-Class66", 90, 1359, false, 1},
	                      {"BR-Class66", 90, 1359, false, 2},
	                      {"c2c-357(front)", 120, 40.7, false, 1},
	                      {"Routemaster", 45, 10.5, false, 4},
	                      {"airbus-a320", 828, 56, true, 0},
	                      {"SSGreatWestern", 20, 2300, false, 0}};
	for (const row_t &row : rows)
	{
		convoi_t *convoy = new convoi_t(world->get_player(0));
		convoy->set_state(convoi_t::DRIVING);
		vehicle_t *v = add_section(world, convoy, row.name);
		v->set_leading(true);
		v->current_friction = (sint16)row.friction;
		if (row.gross_t > 0) v->sum_weight = (sint32)(row.gross_t * 1000.);
		if (row.flying)
		{
			air_vehicle_t *av = dynamic_cast<air_vehicle_t *>(v);
			if (av != NULL) av->set_event_index(air_vehicle_t::flying, 0, 0, 0);
		}
		const vehicle_desc_t *desc = v->get_desc();
		convoy->traction_mode = desc->get_mode_engine_type(0);
		convoy->invalidate_weight_summary();
		convoy->invalidate_adverse_summary();
		const auto &mass = convoy->get_weight_summary();
		const double v_ms = row.kmh / 3.6;
		const double seconds = 1000. / v_ms;
		const sint32 delta_t = (sint32)(seconds / world->get_settings().ticks_to_seconds(1).to_double());
		float32e8_t speed = speed_to_v(kmh_to_speed(row.kmh));
		sint32 yards = 0;
		convoy->akt_speed = kmh_to_speed(row.kmh);
		convoy->akt_speed_soll = kmh_to_speed(row.kmh);
		convoy->calc_move(world->get_settings(), delta_t, convoy->akt_speed_soll, 0,
			100000000, 100000000, convoy->akt_speed, yards, speed);
		const convoi_t::fuel_step_t &step = convoy->get_fuel_step();
		const double steps_f = world->get_settings().meters_to_steps(step.distance).to_double();
		const sint32 steps = (sint32)(steps_f + .5);
		v->fuel_used_this_trip = 0;
		memset(v->fuel_remainder_milli, 0, sizeof(v->fuel_remainder_milli));
		v->consume_fuel(steps);
		v->charge_standing_aux(step.seconds);
		const uint8 mi = desc->get_mode_index(convoy->traction_mode);
		const double sfc = desc->get_fuel_per_kwh(mi);
		const double aux = v->get_fuel_aux_rate(mi).to_double();
		const double force = step.resistance.to_double();
		const double slope = 9.80665 * mass.weight_sin.to_double();
		const double dW = step.work.to_double();
		const double positive = (!step.braking && dW > 0) ? dW : 0.;
		const double transmission = desc->is_specific_fuel_consumption_at_output(mi)
			? desc->get_transmission_factor(mi).to_double() : 1.;
		const double expected = (transmission > 0. ? sfc * positive / transmission : 0.) / 3600000.
			+ aux * step.seconds.to_double() / 3600.;
		const double charged = v->fuel_used_this_trip + v->fuel_remainder_milli[mi] / 1000.;
		fprintf(out, "%s,%d,%u,%d,%.2f,%.2f,%.1f,%d,%.2f,%.2f,%.4f,%.1f,%.1f,%.4f,%.0f,%.1f,%.4f,%.4f,%.4f\n",
			row.name, row.kmh, desc->get_topspeed(), row.friction, mass.weight / 1000.,
			mass.weight_sin.to_double(), slope, steps, step.distance.to_double(),
			9.80665 * convoy->get_adverse_summary().fr.to_double() * mass.weight / 1000.,
			convoy->get_adverse_summary().cf.to_double(),
			force, dW, step.seconds.to_double(), sfc, aux, expected, charged,
			expected > 0 ? charged / expected : 0);
		fflush(out);
	}
	fclose(out);
	// Section-by-section input to the land force law, for the heavy-vehicle check.
	{
		FILE *sections = fopen("../calibration-sections.csv", "w");
		fprintf(sections, "case,section,mass_kg,rolling_per_mille,air_resistance_per_mille\n");
		probe_case_t lorry = {"x", "lorry", "LeylandDAF95Artic", formation_lorry, 0, 21, 10, 85, 1, 0, 4, false, "mL/km"};
		probe_case_t trolley = {"x", "trolley", "karrier-e6", formation_single, 0, 2.1, 1, 48, 1, 0, 4, false, "Wh/km"};
		probe_case_t bus = {"x", "bus", "Routemaster", formation_single, 0, 3.03, 1, 45, 1, 0, 4, false, "mL/km"};
		for (const probe_case_t *c : {&lorry, &trolley, &bus})
		{
			convoi_t *convoy = new convoi_t(world->get_player(0));
			convoy->set_state(convoi_t::DRIVING);
			build_formation(world, convoy, *c);
			convoy->traction_mode = convoy->get_vehicle(0)->get_desc()->get_mode_engine_type(0);
			convoy->invalidate_weight_summary();
			convoy->invalidate_adverse_summary();
			const auto &mass = convoy->get_weight_summary();
			fprintf(sections, "%s,,,,total_mass_kg=%d,fuel_rolling_kg=%.2f,air_cf=%.4f\n",
				c->id[0] == 'x' ? c->label : c->id, mass.weight,
				9.80665 * convoy->get_adverse_summary().fr.to_double() * mass.weight / 1000.,
				convoy->get_adverse_summary().cf.to_double());
			for (unsigned i = 0; i < convoy->get_vehicle_count(); i++)
			{
				vehicle_t *v = convoy->get_vehicle(i);
				fprintf(sections, "%s,%s,%d,%.4f,%.4f\n", c->label, v->get_desc()->get_name(),
					v->get_total_weight(), v->get_desc()->get_rolling_resistance().to_double() * 1000.,
					v->get_desc()->get_air_resistance().to_double() * 1000.);
			}
		}
		fclose(sections);
	}
	// The displacement-hull speed response, evaluated directly through the engine's
	// medium-force function at 24 and 21 knots on a hull that reaches those speeds.
	{
		FILE *water = fopen("../calibration-water-law.csv", "w");
		fprintf(water, "model,speed_kn,speed_kmh,speed_ms,medium_force_N,per_km_g,ratio_to_24\n");
		const char *names[] = {"SRInvicta", "SRInvictaOil"};
		for (const char *name : names)
		{
			convoi_t *convoy = new convoi_t(world->get_player(0));
			convoy->set_state(convoi_t::DRIVING);
			vehicle_t *v = add_section(world, convoy, name);
			v->set_leading(true);
			v->sum_weight = (sint32)(v->get_desc()->get_fuel_ref_weight_kg());
			convoy->traction_mode = v->get_desc()->get_mode_engine_type(0);
			convoy->invalidate_weight_summary();
			convoy->invalidate_adverse_summary();
			const auto &mass = convoy->get_weight_summary();
			const uint8 mi = v->get_desc()->get_mode_index(convoy->traction_mode);
			(void)mi;
			double first = 0;
			for (double kn : {24., 21.})
			{
				const double ms = kn * 1852. / 3600.;
				const double force = convoy->get_adverse_summary().cf.to_double() * ms * ms;
				const double per_km = force * 1000. / 3600000.;
				if (first == 0) first = per_km;
				fprintf(water, "%s,%.1f,%.3f,%.3f,%.1f,%.1f,%.4f\n", name, kn, ms * 3.6, ms,
					force, per_km, per_km / first);
			}
		}
		fclose(water);
	}
}

struct accel_case_t {
	const char *id;
	const char *label;
	const char *first;
	formation_t formation;
	int sections;
	double payload_t;
	double target_kmh;
	double expected_seconds;
	const char *source;
	int base_friction;      // per mille, the way's own resistance (1 rail/tram, 4 road)
};

static void run_acceleration_cases(karte_t *world)
{
	FILE *out = fopen("../acceleration-results.csv", "w");
	fprintf(out, "id,label,mode,target_kmh,seconds,peak_kmh,expected_seconds,ratio,fuel_per_km,wheel_kwh_per_km,fuel_per_rail_kwh,source\n");
	const accel_case_t cases[] = {
		// 0-100 mph in 3 min 15 s (195 s) over 3.5 miles, 1976
		// York-Northallerton production-series trials, 2+7 formation.
		{"HST", "Class 43 HST 2+7 0-100 mph", "BR-Class43", formation_hst, 7, 0, 160.9, 195,
		 "Barnett 1992 p.34, 1976 York-Northallerton trials", 1},
		// Mass sensitivity: the source does not state the 2+7 load; its 2+8
		// note implies about 364 t, against the pakset formation's 393 t.
		{"HST364", "Class 43 HST 2+7 at 364 t 0-100 mph", "BR-Class43", formation_hst, 7, -29.0, 160.9, 195,
		 "Barnett 1992 p.34; mass sensitivity at the source's implied 364 t", 1},
		// 0-60 mph in 66 s: Avanti West Coast Pendolino technical table.
		{"390", "Class 390 nine-car 0-60 mph", "BR-390FrontCab", formation_unit390, 0, 0, 96.6, 66,
		 "Avanti West Coast Pendolino technical specification", 1},
		// Commercial Motor Road Test No. 370, 29 April 1949: Sunbeam F4.SD,
		// 115 hp at the 1-hour rating, 10 t 5 cwt gross. The maker limited the
		// acceleration for passenger comfort, so these times are upper bounds on
		// the full-power times. The Sunbeam S7 carries the same 86 kW motor and
		// 10.1 t tare; 0.15 t payload brings it to the test's 10.25 t gross.
		{"TROLLEY20", "Sunbeam S7 trolleybus 10.25 t 0-20 mph", "sunbeam-s7", formation_single, 0, 0.15, 32.0, 6.4,
		 "Commercial Motor 29 April 1949, Road Test No. 370 (comfort-limited); 20 mph = 32.19 km/h, commanded 32", 4},
		{"TROLLEY30", "Sunbeam S7 trolleybus 10.25 t 0-30 mph", "sunbeam-s7", formation_single, 0, 0.15, 48.0, 20.7,
		 "Commercial Motor 29 April 1949, Road Test No. 370 (comfort-limited); 30 mph = 48.28 km/h, commanded 48", 4},
		// Commercial Motor Road Test No. 10/69, 16 May 1969: Leyland Atlantean
		// PDR2/1, 153 bhp, 15 t gross, 0-30 mph in 27.9 s through the gears.
		// The pakset object has 112 kW and 10.0 t tare; 5.0 t payload gives 15 t.
		{"ATLANTEAN", "Leyland Atlantean PDR2/1 15 t 0-30 mph", "leyland-atlantean-pdr2-1-entrance", formation_single, 0, 5.0, 48.0, 27.9,
		 "Commercial Motor 16 May 1969, Road Test No. 10/69; 30 mph = 48.28 km/h, commanded 48", 4},
		// Class 99 with the 30-container freight formation, run in each traction
		// mode. No published time exists for this duty; the case records the time
		// and proves that each mode reaches its 80 km/h line speed under load.
		{"CL99F80", "Class 99 + 30 containers 0-80 km/h", "BR-Class99", formation_freight, 30, 513, 80.0, 0,
		 "derived duty: 30 containers, 513 t payload; no published time", 1},
	};
	for (const accel_case_t &c : cases)
	{
		convoi_t *convoy = new convoi_t(world->get_player(0));
		convoy->set_state(convoi_t::DRIVING);
		probe_case_t pc = {c.id, c.label, c.first, c.formation, c.sections, c.payload_t,
			50.0, c.target_kmh, 1, 0, c.base_friction, false, ""};
		build_formation(world, convoy, pc);
		const vehicle_desc_t *desc = convoy->get_vehicle(0)->get_desc();
		for (int mode = 0; mode < desc->get_traction_mode_count(); mode++)
		{
			convoy->traction_mode = desc->get_mode_engine_type(mode);
			convoy->invalidate_vehicle_summary();
			convoy->invalidate_adverse_summary();
			convoy->invalidate_weight_summary();
			leg_result_t r = run_leg(world, convoy, pc, mode);
			const double ratio = c.expected_seconds > 0 && r.time_to_limit > 0
				? r.time_to_limit / c.expected_seconds : 0;
			const double km = r.distance_m / 1000.;
			const double fuel_per_km = km > 0 ? r.fuel_units / km : 0;
			const double wheel_per_km = km > 0 ? r.wheel_kwh / km : 0;
			const double fuel_per_rail_kwh = r.wheel_kwh > 0 ? r.fuel_units / r.wheel_kwh : 0;
			fprintf(out, "%s,%s,%d,%.1f,%.3f,%.2f,%.1f,%.4f,%.3f,%.4f,%.3f,%s\n",
				c.id, c.label, mode, c.target_kmh, r.time_to_limit, r.peak_kmh,
				c.expected_seconds, ratio, fuel_per_km, wheel_per_km, fuel_per_rail_kwh, c.source);
			fflush(out);
		}
	}
	fclose(out);
}

/*
 * Fleet dump: every loaded vehicle descriptor and every traction mode, with the
 * engine's own reference fuel per km and tank capacity. This is the input to the
 * tank audit (range x reference fuel per km against the capacity the range pass
 * used) and to the movement-power audit (gear x power_output_ratio against the
 * published power basis).
 */
static void fleet_dump(karte_t *world)
{
	(void)world;
	FILE *out = fopen("../fleet-modes.csv", "w");
	if (out == NULL)
	{
		return;
	}
	fprintf(out, "name,waytype,mode,engine,power_kw,tractive_effort_kn,gear_pct,"
		"power_output_ratio_pct,force_output_ratio_pct,topspeed_kmh,weight_t,"
		"fuel_ref_weight_kg,range_km,fuel_per_kwh,reference_fuel_per_km,"
		"tank_capacity,effective_power_kw,effective_force_kn\n");
	for (int wt = 0; wt < 16; wt++)
	{
		for (const vehicle_desc_t *d : vehicle_builder_t::get_info((waytype_t)wt))
		{
			if (d == NULL)
			{
				continue;
			}
			const uint8 modes = d->get_traction_mode_count();
			for (uint8 m = 0; m < modes; m++)
			{
				const uint32 gear64 = d->get_mode_gear(m);
				const uint32 por64 = d->get_mode_power_output_ratio(m);
				const uint32 for64 = d->get_mode_force_output_ratio(m);
				const double factor = (gear64 / 64.0) * (por64 / 64.0);
				fprintf(out, "%s,%u,%u,%u,%u,%u,%.1f,%.1f,%.1f,%u,%u,%u,%u,%u,%u,%u,%.1f,%.1f\n",
					d->get_name() != NULL ? d->get_name() : "",
					(unsigned)wt, (unsigned)m, (unsigned)d->get_mode_engine_type(m),
					d->get_mode_power(m), d->get_mode_tractive_effort(m),
					gear64 * 100.0 / 64.0, por64 * 100.0 / 64.0, for64 * 100.0 / 64.0,
					d->get_mode_topspeed(m), d->get_weight(), d->get_fuel_ref_weight_kg(),
					d->get_mode_range(m), d->get_mode_fuel_per_kwh(m),
					d->get_reference_fuel_per_km(m), d->get_tank_capacity(m),
					d->get_mode_power(m) * factor,
					d->get_mode_tractive_effort(m) * gear64 / 64.0 * for64 / 64.0);
			}
		}
	}
	fclose(out);
}

static void run_probe(karte_t *world)
{
	world->current_month = 2026 * 12;
	run_cases(world);
	run_acceleration_cases(world);
	hand_checks(world);
	fleet_dump(world);
	fflush(NULL);
	std::_Exit(0);
}
