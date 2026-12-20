//
// In-game regression check of the 2026-12-20 coupling pass against the built
// pak128.Britain-Ex pak. Run through tools/run_in_game_check.py, which stages
// this file with empty-16x16.sve into the pakset scenario directory and runs
// the engine with -timeline 0 so that every vehicle type is buyable at one
// date. The twelve formations and their expected verdicts are those of
// test_coupling_design.py. Each formation is tested with the engine's own
// vehicle descriptor predicates (the same predicates convoi_t::check_validity
// and the Consist Order window use), the valid formations are assembled in a
// depot through depot_x.append_vehicle, and the guard headcount is read from
// the assembled consists.
//

map.file = "empty-16x16.sve"

function check(condition, message)
{
	if (!condition)
	{
		print("COUPLING-INGAME FAIL: " + message)
		world.quit_game()
		throw "COUPLING-INGAME FAIL: " + message
	}
}

function check_tool(result, what)
{
	if (result == null || result == true)
	{
		return
	}
	print("COUPLING-INGAME FAIL: " + what + ": " + result)
	world.quit_game()
	throw "COUPLING-INGAME FAIL: " + what + ": " + result
}

function convoy_ids()
{
	local ids = []
	foreach (cnv in world.get_convoy_list())
	{
		if (cnv.is_valid())
		{
			ids.append(cnv.id)
		}
	}
	return ids
}

function find_new_convoy(before)
{
	foreach (cnv in world.get_convoy_list())
	{
		if (cnv.is_valid() && before.find(cnv.id) == null)
		{
			return cnv
		}
	}
	return null
}

function build_rail_depot(pl)
{
	local rail = way_desc_x.get_available_ways(wt_rail, st_flat)[0]
	check(rail != null, "no rail way available")
	check_tool(command_x.build_way(pl, coord3d(1, 1, 0), coord3d(6, 1, 0), rail, false), "build rail way")

	local depot_desc = null
	local list = building_desc_x.get_building_list(building_desc_x.depot)
	foreach (building in list)
	{
		if (building.get_type() == building_desc_x.depot && building.get_waytype() == wt_rail && building.is_available(world.get_time()))
		{
			depot_desc = building
			break
		}
	}
	check(depot_desc != null, "no rail depot available")
	check_tool(command_x.build_depot(pl, coord3d(1, 1, 0), depot_desc), "build rail depot")
	local depot = depot_x(1, 1, 0)
	check(depot != null, "depot not found after building")
	return depot
}

function get_desc(name)
{
	local d = vehicle_desc_x(name)
	check(d != null, "vehicle descriptor not loaded: " + name)
	return d
}

// The engine's oriented pairing rule for a whole formation: the head's
// leading face, every adjacent pair through can_couple, and the tail's
// trailing face. This is the predicate set of convoi_t::check_validity().
function formation_oracle(formation)
{
	local descs = []
	foreach (vehicle in formation.vehicles)
	{
		descs.append(get_desc(vehicle.name))
	}
	local head_ok = formation.vehicles[0].reversed ? descs[0].can_be_first_when_reversed() : descs[0].can_be_first()
	if (!head_ok)
	{
		return false
	}
	for (local i = 0; i + 1 < descs.len(); i++)
	{
		if (!descs[i].can_couple(descs[i + 1], formation.vehicles[i].reversed, formation.vehicles[i + 1].reversed, true))
		{
			return false
		}
	}
	local last = descs.len() - 1
	local tail_ok = formation.vehicles[last].reversed ? descs[last].can_be_last_when_reversed() : descs[last].can_be_last()
	return tail_ok
}

// The Consist Order window's unoriented compatibility predicate: a Consist
// Order records vehicle types without their facing, so a bidirectional
// vehicle may be turned round to satisfy the slot. This mirrors
// consist_order_t.cc::vehicle_fits() and get_constraint_state_color().
function consist_order_fits(a, b)
{
	if (!a.can_lead(b, false, false))
	{
		return false
	}
	if (b.can_follow(a, false, false))
	{
		return true
	}
	return b.is_bidirectional() && b.can_lead(a, false, false)
}

function consist_order_color_check(formation)
{
	local descs = []
	foreach (vehicle in formation.vehicles)
	{
		descs.append(get_desc(vehicle.name))
	}
	if (!descs[0].can_be_first())
	{
		return false
	}
	for (local i = 0; i + 1 < descs.len(); i++)
	{
		if (!descs[i].can_lead(descs[i + 1], false, false) || !descs[i + 1].can_follow(descs[i], false, false))
		{
			return false
		}
	}
	local last = descs.len() - 1
	return descs[last].can_be_last()
}

function make_formation(name, expected, vehicles)
{
	local vs = []
	foreach (v in vehicles)
	{
		if (typeof v == "string")
		{
			vs.append({ name = v, reversed = false })
		}
		else
		{
			vs.append({ name = v[0], reversed = v[1] })
		}
	}
	return { title = name, expected = expected, vehicles = vs }
}

function assemble_in_depot(depot, pl, formation)
{
	local before = convoy_ids()
	check_tool(depot.append_vehicle(pl, convoy_x(0), get_desc(formation.vehicles[0].name)), "add the first vehicle of " + formation.title)
	local cnv = find_new_convoy(before)
	check(cnv != null, "the consist was not found after adding its first vehicle: " + formation.title)
	for (local i = 1; i < formation.vehicles.len(); i++)
	{
		// The depot buys a locomotive's compulsory trailer (for example its
		// tender) together with it. Skip a formation slot that the engine has
		// already added in the right place.
		local current = cnv.get_vehicles()
		if (current.len() > i && current[i].get_name() == formation.vehicles[i].name)
		{
			continue
		}
		check(current.len() == i, formation.title + " has " + current.len() + " vehicles before slot " + i + ", expected " + i)
		check_tool(depot.append_vehicle(pl, cnv, get_desc(formation.vehicles[i].name)), "add vehicle " + (i + 1) + " of " + formation.title)
	}
	local vehicles = cnv.get_vehicles()
	check(vehicles.len() == formation.vehicles.len(), formation.title + " has " + vehicles.len() + " vehicles, expected " + formation.vehicles.len())
	for (local i = 0; i < vehicles.len(); i++)
	{
		check(vehicles[i].get_name() == formation.vehicles[i].name, formation.title + " slot " + i + " is " + vehicles[i].get_name() + ", expected " + formation.vehicles[i].name)
	}
	return cnv
}

function destroy_consist(pl, cnv)
{
	check(cnv.destroy(pl) == true, "could not destroy the assembled consist")
}

function check_vehicle_staff_totals(cnv, staff_type, what)
{
	local sum = 0
	for (local i = 0; i < cnv.get_vehicles().len(); i++)
	{
		sum += cnv.get_vehicle_staff_count(i, staff_type)
	}
	check(sum == cnv.get_staff_count(staff_type), what + ": per-vehicle staff cells sum to " + sum + ", total is " + cnv.get_staff_count(staff_type))
}

// The twelve forms of test_coupling_design.py, with the objects the oracle
// selects from the current classification.
local FORMATIONS = [
	make_formation("T1 partly braked freight train: engine, braked wagon, through-piped wagon, unbraked wagon, brake van", true,
		["BR-4MT-2-6-0", "BR-4MT-Tender", "4-wheel-1870s-fast-freight-fitted", "BrakeBR-piped", "4-wheel-1860s-fast-freight", "BrakeBR"]),
	make_formation("T2 the pipe ends at a braked wagon", true,
		["BR-4MT-2-6-0", "BR-4MT-Tender", "4-wheel-1870s-fast-freight-fitted", "4-wheel-1860s-fast-freight", "BrakeBR"]),
	make_formation("T3 a braked wagon behind an unbraked wagon is refused", false,
		["BR-4MT-2-6-0", "BR-4MT-Tender", "4-wheel-1860s-fast-freight", "4-wheel-1870s-fast-freight-fitted"]),
	make_formation("T4 a braked wagon behind an engine without its brake is refused", false,
		["JennyLind", "JennyLind-Tender", "4-wheel-1870s-fast-freight-fitted"]),
	make_formation("T5 vacuum-braked and air-braked wagons do not stand together", false,
		["BR-4MT-2-6-0", "BR-4MT-Tender", "4-wheel-1870s-fast-freight-fitted", "Air Braked Tanker (TTA)"]),
	make_formation("T6 simple and automatic vacuum stock do not stand together", false,
		["BR-4MT-2-6-0", "BR-4MT-Tender", "4-wheel-1870s-brake-fitted", "GNR-6Wheel-First"]),
	make_formation("T7 a chain-braked carriage stands behind a chain-fitted engine", true,
		["LNWR-17in-coal-engine", "LNWR-Cauliflower-tender", "LNWR-6wheel-radial", "LNWR-6wheel-radial-brake-third"]),
	make_formation("T8 a chain-braked carriage is not coupled to a vacuum-braked engine and carriage", false,
		["BR-4MT-2-6-0", "BR-4MT-Tender", "4-wheel-1870s-brake-fitted", "LNWR-6wheel-radial"]),
	make_formation("T9 the engine-side rule: a braked wagon turned round is tested against its neighbour on the other side", false,
		["BR-4MT-2-6-0", "BR-4MT-Tender", ["4-wheel-1870s-fast-freight-fitted", true], "4-wheel-1860s-fast-freight"]),
	make_formation("T10 through-piped wagon between two braked wagons", true,
		["BR-4MT-2-6-0", "BR-4MT-Tender", "4-wheel-1870s-fast-freight-fitted", "BrakeBR-piped", "4-wheel-1870s-brake-fitted"]),
	make_formation("T11 unbraked train behind a braked engine", true,
		["BR-4MT-2-6-0", "BR-4MT-Tender", "4-wheel-1860s-fast-freight", "BrakeBR"]),
	make_formation("T12 a braked engine hauls a fitted train", true,
		["BR-4MT-2-6-0", "BR-4MT-Tender", "4-wheel-1870s-brake-fitted", "4-wheel-1870s-brake-fitted"]),
]

function is_scenario_completed(pl)
{
	return 0
}

function start()
{
	local pl = player_x(0)
	check(pl.is_valid(), "player 0 is not valid")
	check(world.use_timeline() == false, "the check must run with timeline disabled")

	for (local i = 0; i < FORMATIONS.len(); i++)
	{
		local f = FORMATIONS[i]
		local oracle = formation_oracle(f)
		check(oracle == f.expected, f.title + ": engine pairing rule gave " + oracle + ", expected " + f.expected)
		print("COUPLING-INGAME T" + (i + 1) + " oracle=" + (oracle ? "valid" : "refused"))
	}

	// The coaching-stock reconciliation of 2026-12-20: read the changed
	// categories back from the built pak. Category bits: drawhook 0, vacuum 9,
	// air 11, electric supply 15.
	local VACUUM = 1 << 9
	local AIR = 1 << 11
	local ETS = 1 << 15
	local mk2_pullman = get_desc("BR-Mk2-PFP")
	check((mk2_pullman.get_coupling_mask(false, 0) & VACUUM) != 0 && (mk2_pullman.get_coupling_mask(false, 0) & AIR) == 0, "BR-Mk2-PFP front does not provide vacuum only")
	check((mk2_pullman.get_coupling_mask(false, 0) & ETS) != 0, "BR-Mk2-PFP front does not provide the electric train supply")
	check((mk2_pullman.get_coupling_mask(false, 1) & VACUUM) != 0 && (mk2_pullman.get_coupling_mask(false, 1) & AIR) == 0, "BR-Mk2-PFP front does not require vacuum only")
	local pullman_1908 = get_desc("pullman-1908-parlour-first")
	check((pullman_1908.get_coupling_mask(false, 0) & AIR) != 0 && (pullman_1908.get_coupling_mask(false, 0) & VACUUM) == 0, "pullman-1908-parlour-first front does not provide air only")
	check((pullman_1908.get_coupling_mask(false, 1) & AIR) != 0 && (pullman_1908.get_coupling_mask(false, 1) & VACUUM) == 0, "pullman-1908-parlour-first front does not require air only")
	local open_platform = get_desc("pullman-open-platform-parlour")
	check((open_platform.get_coupling_mask(false, 0) & AIR) != 0 && (open_platform.get_coupling_mask(false, 0) & VACUUM) == 0, "pullman-open-platform-parlour front does not provide air only")
	local open_unfitted = get_desc("pullman-open-platform-parlour-unfitted")
	check((open_unfitted.get_coupling_mask(false, 0) & (AIR | VACUUM)) == 0, "pullman-open-platform-parlour-unfitted provides a continuous brake")
	local k_type = get_desc("pullman-k-type-parlour-first")
	check((k_type.get_coupling_mask(false, 0) & VACUUM) != 0 && (k_type.get_coupling_mask(false, 0) & AIR) == 0, "pullman-k-type-parlour-first front does not provide vacuum only")
	local mk3_dvt = get_desc("BR-Mk3-DVT")
	check((mk3_dvt.get_coupling_mask(false, 0) & AIR) != 0 && (mk3_dvt.get_coupling_mask(false, 0) & VACUUM) == 0, "BR-Mk3-DVT front does not provide air only")
	local mk5a = get_desc("BR-Mk5a-TFO")
	check((mk5a.get_coupling_mask(false, 0) & AIR) != 0 && (mk5a.get_coupling_mask(false, 0) & VACUUM) == 0, "BR-Mk5a-TFO front does not provide air only")

	// Conversion checks: the later vacuum and dual-brake objects (2026-12-20
	// follow-up). Category bits: vacuum 9, simple vacuum 10, air 11.
	local SIMPLE_VACUUM = 1 << 10
	local ger_base = get_desc("ger-s69")
	local ger_dual = get_desc("ger-s69-dual")
	local ger_tender = get_desc("GER-Claud-Hamilton-Tender")
	local ger_tender_dual = get_desc("GER-Claud-Hamilton-Tender-dual")
	check((ger_base.get_coupling_mask(false, 0) & AIR) != 0 && (ger_base.get_coupling_mask(false, 0) & VACUUM) == 0, "ger-s69 front is not air only")
	check((ger_dual.get_coupling_mask(false, 0) & (AIR | VACUUM)) == (AIR | VACUUM), "ger-s69-dual front does not provide air and vacuum")
	check((ger_tender.get_coupling_mask(false, 0) & AIR) != 0 && (ger_tender.get_coupling_mask(false, 0) & VACUUM) == 0, "GER-Claud-Hamilton-Tender front is not air only")
	check((ger_tender_dual.get_coupling_mask(false, 0) & (AIR | VACUUM)) == (AIR | VACUUM), "GER-Claud-Hamilton-Tender-dual front does not provide air and vacuum")
	local ger_base_train = make_formation("air-braked GER engine with a vacuum carriage", false,
		["ger-s69", "GER-Claud-Hamilton-Tender", "4-wheel-1870s-brake-fitted"])
	local ger_dual_train = make_formation("dual-braked GER engine with a vacuum carriage", true,
		["ger-s69-dual", "GER-Claud-Hamilton-Tender-dual", "4-wheel-1870s-brake-fitted"])
	check(formation_oracle(ger_base_train) == false, "ger-s69 with its base tender is not refused behind an air-only tender")
	check(formation_oracle(ger_dual_train) == true, "ger-s69-dual with its dual tender is refused behind a vacuum carriage")
	check(formation_oracle(make_formation("dual GER engine with the base tender", false,
		["ger-s69-dual", "GER-Claud-Hamilton-Tender"])) == false, "ger-s69-dual accepts the base tender")
	check(formation_oracle(make_formation("base GER engine with the dual tender", false,
		["ger-s69", "GER-Claud-Hamilton-Tender-dual"])) == false, "ger-s69 accepts the dual tender")
	check((get_desc("gnr-658-class").get_coupling_mask(false, 0) & SIMPLE_VACUUM) != 0, "gnr-658-class front does not provide simple vacuum")
	check((get_desc("gnr-658-class-vacuum").get_coupling_mask(false, 0) & VACUUM) != 0 && (get_desc("gnr-658-class-vacuum").get_coupling_mask(false, 0) & SIMPLE_VACUUM) == 0, "gnr-658-class-vacuum front is not automatic vacuum only")
	check(formation_oracle(make_formation("simple-vacuum GNR engine with a vacuum carriage", false,
		["gnr-658-class", "4-wheel-1870s-brake-fitted"])) == false, "gnr-658-class is not refused with an automatic vacuum carriage")
	check(formation_oracle(make_formation("automatic-vacuum GNR engine with a vacuum carriage", true,
		["gnr-658-class-vacuum", "4-wheel-1870s-brake-fitted"])) == true, "gnr-658-class-vacuum is refused with an automatic vacuum carriage")
	check(formation_oracle(make_formation("simple-vacuum MET Jubilee with a vacuum train", false,
		["BR-4MT-2-6-0", "BR-4MT-Tender", "met-jubilee-first", "met-jubilee-brake-rear"])) == false, "simple-vacuum MET Jubilee is not refused behind an automatic vacuum tender")
	check(formation_oracle(make_formation("automatic-vacuum MET Jubilee with a vacuum train", true,
		["BR-4MT-2-6-0", "BR-4MT-Tender", "met-jubilee-first-vacuum", "met-jubilee-brake-rear-vacuum"])) == true, "automatic-vacuum MET Jubilee is refused behind an automatic vacuum tender")

	local depot = build_rail_depot(pl)

	// Valid formations: assemble in a depot through depot_x.append_vehicle.
	for (local i = 0; i < FORMATIONS.len(); i++)
	{
		local f = FORMATIONS[i]
		if (!f.expected)
		{
			continue
		}
		local cnv = assemble_in_depot(depot, pl, f)
		print("COUPLING-INGAME T" + (i + 1) + " assembled in depot, " + cnv.get_vehicles().len() + " vehicles")
		if (i == 0)
		{
			// T1 has a through-piped brake van (staff[2]=1) and a hand-brake
			// brake van (staff[2]=1); both pay a guard per vehicle.
			check(cnv.get_staff_count(2) == 2, "T1 guard headcount is " + cnv.get_staff_count(2) + ", expected 2")
			check(cnv.get_consist_staff_count(2) == 0, "T1 per-consist guard count is " + cnv.get_consist_staff_count(2) + ", expected 0")
			check_vehicle_staff_totals(cnv, 2, "T1")
		}
		if (i == 11)
		{
			// T12 has two continuously braked brake carriages, each declaring
			// consist_staff[2]=1; the guard is paid once per consist.
			check(cnv.get_staff_count(2) == 1, "T12 guard headcount is " + cnv.get_staff_count(2) + ", expected 1")
			check(cnv.get_consist_staff_count(2) == 1, "T12 per-consist guard count is " + cnv.get_consist_staff_count(2) + ", expected 1")
			check(cnv.get_vehicle_staff_count(2, 2) == 1 && cnv.get_vehicle_staff_count(3, 2) == 0, "T12 per-consist guard is not carried once by the first brake carriage")
			check_vehicle_staff_totals(cnv, 2, "T12")
			check(cnv.get_salaries(100) > 0, "T12 monthly salaries are not positive")
		}
		destroy_consist(pl, cnv)
	}

	// Two unfitted hand-brake brake vans: each declares staff[2]=1, so the
	// consist pays two guards.
	local unfitted = make_formation("two unfitted brake vans", true,
		["BR-4MT-2-6-0", "BR-4MT-Tender", "BrakeGWR", "BrakeGWR"])
	check(formation_oracle(unfitted) == true, "two unfitted brake vans are refused by the pairing rule")
	local unfitted_cnv = assemble_in_depot(depot, pl, unfitted)
	check(unfitted_cnv.get_staff_count(2) == 2, "two unfitted brake vans guard headcount is " + unfitted_cnv.get_staff_count(2) + ", expected 2")
	check(unfitted_cnv.get_consist_staff_count(2) == 0, "two unfitted brake vans per-consist guard count is " + unfitted_cnv.get_consist_staff_count(2) + ", expected 0")
	check_vehicle_staff_totals(unfitted_cnv, 2, "two unfitted brake vans")
	destroy_consist(pl, unfitted_cnv)

	// Consist Order window: the unoriented predicates used by the window's
	// compatibility colours and slot filtering. T9 is the oriented exception:
	// the window cannot record the reversed wagon, so it accepts the
	// unreversed types; the oriented oracle refuses it above.
	for (local i = 0; i < FORMATIONS.len(); i++)
	{
		local f = FORMATIONS[i]
		local color_ok = consist_order_color_check(f)
		local fits_all = true
		for (local j = 0; j + 1 < f.vehicles.len(); j++)
		{
			if (!consist_order_fits(get_desc(f.vehicles[j].name), get_desc(f.vehicles[j + 1].name)))
			{
				fits_all = false
			}
		}
		print("COUPLING-INGAME T" + (i + 1) + " order_window=" + (color_ok ? "compatible" : "incompatible") + " slot_fit=" + (fits_all ? "accepted" : "refused"))
		check(color_ok == f.expected, "T" + (i + 1) + " Consist Order colour predicate gave " + color_ok + ", expected " + f.expected)
	}

	print("COUPLING-INGAME PASS")
	world.quit_game()
}

function get_rule_text(pl)
{
	return ttext("Coupling in-game check")
}

function get_goal_text(pl)
{
	return ttext("Wait for the check to finish.")
}

function get_info_text(pl)
{
	return ttext("Running.")
}

function get_result_text(pl)
{
	return get_info_text(pl)
}

function is_tool_allowed(pl, tool_id, wt)
{
	return true
}
