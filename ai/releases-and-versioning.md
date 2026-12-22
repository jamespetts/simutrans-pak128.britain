---
status: draft
verified: New ex-15 @ 586a35d23 (development version string after the 1.0.0-beta.1 release),
  2026-12-22
---
# Releases and versioning

**Covers**: the pakset version string, release build and verification, release archive contents,
GitHub pre-release publication, the supporting GitHub Actions workflows, and the local testing
copy.

## Version string and version scheme

- The **pakset version string** is the value of `copyright` in
  `New/pak1file/128/outside.dat`, in the form
  `copyright=Pak128.Britain-Ex-<version>`. The `make` rule for `pak1file/128` compiles that
  directory into `ground.Outside.pak`, which stores the string in the compiled pakset.
  `[CODE New ex-15 working tree, 2026-12-21]`
- `New/grounds/outside-old.dat` carries the same value on a commented `#copyright=` line.
  `New/Makefile` does not compile an object from `New/grounds/outside-old.dat`; keep the value
  in step with `New/pak1file/128/outside.dat`. `[CODE New ex-15 working tree, 2026-12-21]`
- The commented `VERSION_STRING` assignment near the top of `New/Makefile` is documentation
  text. No rule in `New/Makefile` reads or exports that variable, so editing the comment alone
  leaves the compiled pakset version unchanged. `[CODE New ex-15 working tree, 2026-12-21]`
- A beta release uses a version tag of the form
  `<major>.<minor>.<patch>-beta.<n>` and sets the pakset version string to
  `Pak128.Britain-Ex-<major>.<minor>.<patch>-beta.<n>`. The version change is committed with a
  `VERSION:` commit message. `[CODE New ex-15 working tree, 2026-12-21]`
- Development commits between releases carry a development version string. The working tree
  after the `1.0.0-beta.1` release carries `Pak128.Britain-Ex-1.0.0-beta.1.dev` in the same
  three files. The development string is written once, by a `VERSION:` commit immediately
  after the release is published, and every ordinary commit up to the next release leaves it
  unchanged; the next release's `VERSION:` commit replaces it with the release version.
  Development builds are published on the `Nightly` GitHub release, and the compiled string
  states the source state rather than the publishing channel. `[CODE New ex-15 @
  586a35d23, 2026-12-22]`
- The development string sorts above the release it follows and below every candidate next
  release under Semantic Versioning 2.0.0 precedence: `1.0.0-beta.1` < `1.0.0-beta.1.dev` <
  `1.0.0-beta.2` < `1.0.0-rc.1` < `1.0.0`. The value names no particular next release, so one
  string serves whether the next release is a beta, a release candidate or the final release.
  A `.dev` suffix on a final release would sort below that release, so development after a
  final release takes the next version number with a `-dev` suffix instead (for example
  `1.0.1-dev` after `1.0.0`). The engine stores the string in `ground.Outside.pak` and
  publishes it as display text in its server announcement (`simworld.cc`); no code parses or
  compares it. `[CODE New ex-15 @ 586a35d23, 2026-12-22]`
  `[CODE simutrans-extended ex-15 working tree, 2026-12-22]`
- `New/readme.txt` holds the historic readme and release history through 2011. Current release
  records are the GitHub releases. `[CODE New ex-15 working tree, 2026-12-21]`

## Release build and verification

The canonical compile path is GNU `make` in `New/` with
`DESTDIR=../../simutrans-extended-sources/simutrans`, using a `makeobj-extended` binary refreshed
from the current engine workspace. See [build-and-toolchain](build-and-toolchain.md) for the
toolchain and the `makeobj` version checks.

1. Set the pakset version string, commit the change with the `VERSION:` prefix, and push the
   release branch. The 15.x beta line uses branch `ex-15`.
2. Refresh `New/makeobj-extended` from
   `simutrans-extended-sources/simutrans/Makeobj-Extended.exe`, then run
   `make DESTDIR=../../simutrans-extended-sources/simutrans -j12` in `New/`. The compiled
   pakset is written to the **debug pakset folder**,
   `simutrans-extended-sources/simutrans/pak128.Britain-Ex/`.
3. Check the build log for zero `ignored` makeobj warnings. An `ignored` warning means that the
   `makeobj` binary does not know a `.dat` key and drops it from the compiled object.
4. Run the release checks and require each command to exit 0:
   - `py -3 New/ai/validate_field_semantics.py` — the field-semantics gate
     ([verification-protocol](verification-protocol.md)); require zero live errors and zero
     live warnings.
   - `py -3 New/ai/cost-balancing/validate_traction_maintenance.py` — require zero failures.
   - `py -3 New/ai/cost-balancing/validate_staff_timescale.py` — require `RESULT: PASS`.
   - `py -3 New/ai/cost-balancing/audit_capital_proportional.py` — require zero unexplained
     rows.
   - Headless engine load from `simutrans-extended-sources/simutrans/`:
     `Simutrans-Extended-debug-optimised.exe -use_workdir -singleuser -objects pak128.Britain-Ex -generate_map -map_size 64,64 -map_towns 2 -map_factories 4`;
     require `MAP-GEN: PASS`.
   - `py -3 New/ai/coupling/tools/run_in_game_check.py` — require `COUPLING-INGAME PASS`.
5. Record the version string, verification commands and results in the GitHub release notes.
6. Commit the development version string for the commits after the release, as stated in
   "Version string and version scheme", with a `VERSION:` commit message, and push it before
   any further work is committed.

The debug pakset folder can hold developer test scenarios under its `scenario/` directory,
including `automated-tests` and `pending-runtime-*` scenarios that exist only in the engine
runtime folder. `make clean DESTDIR=...` removes the whole `pak128.Britain-Ex/` directory,
including those scenarios. Use `make DESTDIR=...` without `clean`, or preserve and restore
`scenario/`, when the local test scenarios must survive a rebuild. `New/scenario/` in the
source tree contains `.gitkeep`.

## Release archive

The release archive has one top-level directory, `pak128.Britain-Ex/`, containing:

- every `.pak` file in the debug pakset folder (`*.pak`);
- `config/`, `text/` and `sound/` from the build copy target;
- `scenario/` from `New/scenario/` (containing `.gitkeep`), excluding the developer test
  scenarios under the debug pakset folder;
- `compat.tab`, `demo.sve` and `licence.txt`.

Stage the clean package under `ai/temp/`, for example
`ai/temp/release-stage/pak128.Britain-Ex/`, and create
`pak128.Britain-Ex-<version>.zip` with the staged `pak128.Britain-Ex/` directory at the archive
root. Confirm that the archive excludes `automated-tests`, contains `ground.Outside.pak` with the
expected version string, includes `config/staff.tab`, and passes its archive integrity check.
Use that zip as the GitHub pre-release asset.

## GitHub pre-release

Publish the archive as a GitHub pre-release on `jamespetts/simutrans-pak128.britain`:

```text
gh release create <version-tag> <pak128.Britain-Ex-<version>.zip> \
  --target <release-commit> \
  --title "Pak128.Britain-Ex <version>" \
  --prerelease \
  --notes-file <notes-file>
```

A GitHub pre-release is a GitHub release created with the pre-release flag set. The Git tag has
the version tag name, and `<release-commit>` is the pushed `ex-15` commit; record the package
build commit in the release notes when the tag points to a later workflow-only commit. Sync the
tag locally with `git fetch origin tag <version-tag>`.

The release notes state engine compatibility ([pakset-compatibility](pakset-compatibility.md)),
the archive contents, the verification commands and results, installation steps and the
Pak128.Britain forum board link (`https://forum.simutrans.com/index.php/board,75.0.html`).

## GitHub Actions workflows

- `.github/workflows/deploy-live.yml` runs on every push and calls
  `.github/workflows/build.yml@master` with `pakset_ref: ${{ github.ref }}`. Its `simutrans_ref`
  expression selects the pinned engine commit for branch `ex-15` and `Nightly` for other refs.
  The workflow uploads the compiled pakset as the `pak128.britain-ex` artifact; it does not
  create a GitHub release.
- `.github/workflows/deploy-nightly.yml` is the nightly deployment workflow for the master line.
  It builds against the engine commit supplied by the caller and creates or updates the
  `Nightly` GitHub release. Beta pre-releases use the local build and publication steps above.
- The `simutrans_ref` pin in `.github/workflows/deploy-live.yml` selects an engine commit whose
  successful `ci.yml` run provides a `makeobj` artifact for the pak descriptor formats in
  [pakset-compatibility](pakset-compatibility.md). When the engine `ex-15` head has a successful
  `ci.yml` run, replace the pinned commit in the expression with `ex-15`.

## Local testing copy

- The canonical debug pakset folder is
  `simutrans-extended-sources/simutrans/pak128.Britain-Ex/`, loaded by the debug executables in
  `simutrans-extended-sources/simutrans/`.
- `New/pak128.Britain-Ex/` is a separate local copy in the source tree. `New/test-pakset.ps1`
  mirrors `New/pak128.Britain-Ex/` over the engine runtime's `pak128.Britain-Ex/` with
  `robocopy /MIR`, then runs the headless map-generation check. The `/MIR` copy replaces the
  runtime folder and removes files that exist only in the runtime folder, including its
  runtime-only scenarios. Keep `New/pak128.Britain-Ex/` refreshed from the canonical debug
  pakset folder when using that script.

## Tooling limitations

- `New/Makefile` has an `archives` target and `DESTFILE ?= simupak128.Britain-Ex`, but its `tar`
  and `zip` commands archive `$(DESTDIR)` instead of `$(PAKDIR)`. The target therefore packages
  the directory named by `DESTDIR` rather than the `pak128.Britain-Ex/` package. The beta
  release archive is produced by the staging step in "Release archive" above.

## Open questions

- Should the `New/Makefile` `archives` target be repaired to archive `$(PAKDIR)` and create the
  versioned zip directly?
- When should the `simutrans_ref` pin in `.github/workflows/deploy-live.yml` be replaced by
  `ex-15`?
