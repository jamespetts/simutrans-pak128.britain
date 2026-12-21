---
status: draft
verified: New master @ 92c7b701c; the 2026-11-28 makeobj/64-bit note checked on the New ex-15 working
  tree, 2026-11-28; release staging cross-link checked on New ex-15 @ fe31167f6, 2026-12-21
---
# Build and toolchain

**Covers**: how the pakset is compiled from `New/`, the build files, and makeobj.

## Initial facts

- Canonical build: run GNU make from inside `New/` via Git Bash / MSYS2. `New/mkpak.sh` first
  refreshes the makeobj binaries from the engine workspace (see below), then runs
  `make clean DESTDIR=../../simutrans-extended-sources/simutrans; make DESTDIR=... -j12`.
  `[CODE New master @ e36ec2321]`
- `New/Makefile` uses `MAKEOBJ ?= ./makeobj-extended` and `DESTDIR ?= .`; the pakset is written
  to `$(DESTDIR)/pak128.Britain-Ex`. `[CODE New master @ e36ec2321]`
- Each source folder is compiled as one `.pak` with a size class: `PAK32`, `PAK64`, `PAK128`,
  `PAK192`, `PAK224`, `PAK256` (the folder-to-size mapping is in the `DIRS32`/`DIRS64`/`DIRS128`
  and similar variables in `New/Makefile`). `[CODE New master @ e36ec2321]`
- The `copy` target copies `config/`, `text/`, `sound/`, `demo.sve`, `licence.txt`, `compat.tab`,
  and `symbol.BigLogo.pak` into the built pakset; these are used directly and not compiled.
  `[CODE New master @ e36ec2321]`
- `New/makeALL.mos` (MOScript, run with mose.py) is an alternative build: `!mose
  min_version 3` requires MOScript version 3 or newer, and `!size` sets the pak size class
  for the folders built after it. `New/parameter.mos`
  defines the absolute makeobj path (`!makeobj`) and output directory (`!OUTPUT`).
  `New/pak128Britain.bat` is a further Windows alternative taking destination and source
  arguments. `[CODE New master @ e36ec2321]`
- **The makeobj used must always be the latest build from the engine workspace.** The
  authoritative binary is `simutrans-extended-sources/simutrans/Makeobj-Extended.exe` (built
  there from the engine source). `New/mkpak.sh` copies it over `New/makeobj-extended` and
  `New/Makeobj-Extended-ex-15.exe` whenever it is newer, before building; when invoking
  makeobj directly (for example `LIST`), use `New/makeobj-extended`. A stale makeobj does not
  fail on unknown keys: it ignores them with an `Entry ... ignored (check spelling)` warning,
  silently dropping new fields (this happened with the citycar comfort fields on 2026-11-15,
  when `Makeobj-Extended-ex-15.exe` proved to be a 2023 build). Always check the compile log
  for `ignored` warnings. **Invocation pitfall:** `makeobj-extended` has no file extension, so
  PowerShell/CreateProcess appends `.exe` and silently runs `Makeobj-Extended.exe` instead —
  under PowerShell invoke `Makeobj-Extended-ex-15.exe` explicitly; under Git Bash the
  extension-less name runs correctly (as the canonical build does). `mkpak.sh` keeps all
  three names refreshed from the engine build so every resolution lands on the latest.
  Run the extension-less binary from Git Bash (`bash -c 'cd <source-folder> &&
  ../../New/makeobj-extended pak128 <out.pak> *.dat'`); PowerShell quoting of a Git Bash
  invocation proved unreliable (2026-11-15).
  `[CODE New ex-15 @ 0ba8d7fc6]` `[USER-DIRECTION:2026-11-15]`
- **Verify a new building field by compiling, not by searching the binary.** On 2026-11-27 the
  checked-in `makeobj-extended` (23 November 2026) silently dropped the new stop waiting fields
  even though the key strings were present in the executable. A makeobj rebuilt from the current
  ex-15 source wrote them. Compile a two-object test pak with and without the field and compare
  the building node size or bytes; the field is present only if the node grows by the field's
  width. Searching the executable for the key name does not prove that the writer supports it.
  The rebuilt binary is dynamically linked against MSYS2's `libpng16-16.dll` and `libstdc++-6.dll`;
  run the build with `C:\msys64\mingw64\bin` on `PATH`. A static relink was attempted and failed
  on the MSYS2 zlib link order, so the dynamic binary is the working build.
  `[CODE New ex-15 @ f60346f99 (working tree), 2026-11-27]`
- **The 2026-11-28 makeobj adds 64-bit cost fields.** The engine `Makeobj-Extended.exe` dated
  2026-11-28 22:24 writes a 69-byte way node with the appended 64-bit `cost` and `way_only_cost`;
  the old writer wrote 53 bytes. It was copied over `New/makeobj-extended`,
  `New/Makeobj-Extended-ex-15.exe` and `New/Makeobj-Extended.exe`. A test `.dat` with
  `cost=7600000000` compiled to `price64 = 7600000000`; the old writer wrote only the truncated
  32-bit field. A `.dat` cost above 2,147,483,647 is therefore written in full only with this
  makeobj or later. Run it with `C:\msys64\mingw64\bin` on `PATH`.
  `[EXECUTION-VERIFIED:2026-11-28]`
- **Folder argument separator.** A whole folder can be compiled directly from PowerShell with
  `.\makeobj-extended PAK128 pak128.Britain-Ex/citycars.pak citycars/` from `New/`. The source
  folder must end in a **forward slash**. Two wrong forms both fail without a useful message: a
  backslash path (`citycars\`) makes makeobj read the `.dat` files but fail to open
  `./images/...`; a path with no trailing separator (`citycars`) writes an empty pak (a few
  dozen bytes) and **exits 0**, so check the packed-object count or the file size, not just the
  exit code. The `make` binary lives at `C:\msys64\usr\bin\make.exe` when it is not on `PATH`.
  `[EXECUTION-VERIFIED:2026-11-15]`
- Several makeobj builds are present in `New/` (for example `Makeobj-Extended.exe`,
  `Makeobj-Extended-ex-15.exe`, `makeobj-extended`). makeobj binaries are ignored by
  `New/.gitignore`. `[CODE New master @ e36ec2321]`
- `New/Makefile` also has a `simutranslator` target that packages `.dat` and `.png` files into
  zips for upload to simutranslator. `[CODE New master @ e36ec2321]`

## Build destination and engine workspace

- `New/mkpak.sh` passes `DESTDIR=../../simutrans-extended-sources/simutrans` for both `make
  clean` and `make -j12`. The destination is the engine workspace in the directory adjacent to
  this base directory. `[CODE New master @ 92c7b701c]`
- `New/Makefile` defaults `DESTDIR` to the current directory and writes the pakset to the
  `pak128.Britain-Ex` subdirectory of the destination. `[CODE New master @ 92c7b701c]`
- `New/parameter.mos` defines the `!makeobj` executable path and the `!OUTPUT` directory as
  absolute paths inside the same engine workspace. `[CODE New master @ 92c7b701c]`
- Release builds stage the clean `pak128.Britain-Ex/` package from
  `simutrans-extended-sources/simutrans/pak128.Britain-Ex/` and publish it as a GitHub
  pre-release; the build, verification, archive and publication steps are in
  [releases-and-versioning](releases-and-versioning.md). `[CODE New ex-15 @ fe31167f6, 2026-12-21]`

## Alternative builds and observed differences

- `New/makeALL.mos` declares `!mose min_version 3` and sets `!size` per folder. Its copy set
  includes `readme.txt` in addition to the `New/Makefile` copy set of `config/`, `text/`,
  `sound/`, `demo.sve`, `licence.txt`, `compat.tab`, and `symbol.BigLogo.pak`.
  `[CODE New master @ 92c7b701c]`
- `New/pak128Britain.bat` takes a destination argument and a source argument. It compiles the
  `config/` folder into `BritConfig-Ex`, while `New/Makefile` copies `config/` directly without
  compiling. Its `PAK32` step writes `Holds256-Ex` from `boats/holds/`.
  `[CODE New master @ 92c7b701c]`
- `New/.gitignore` excludes `makeobj-extended*`, `*.exe`, `*.pak`, and `*.sve`. The makeobj
  binaries present in `New/` are therefore untracked. `[CODE New master @ 92c7b701c]`

## Testing the compiled pakset

- The ex-15 engine executable is `Simutrans-Extended-debug-optimised.exe` in the engine
  runtime dir (`../../simutrans-extended-sources/simutrans/` relative to `New/`); it reports
  "Simutrans 123.2 Extended Nightly development build 15.0" and supports `-generate_map`.
  `simutrans-extended.exe` in the same dir is build 14.23 (stale — not ex-15). Only a build
  15.0 exe that supports `-generate_map` is correct for this test.
  `[EXECUTION-VERIFIED:2026-09-24]`
- `New/test-pakset.ps1` (PowerShell) does the automated smoke test: it mirrors
  `New/pak128.Britain-Ex/` over the engine runtime's `pak128.Britain-Ex/` (an out-of-workspace
  write), then runs the ex-15 exe with
  `-objects pak128.Britain-Ex -generate_map -map_size 64,64 -log -nomidi -nosound` and reports
  PASS only on `MAP-GEN: PASS` plus exit code 0. `-generate_map` loads the whole pakset,
  initializes a blank world from the default settings, prints `MAP-GEN: PASS`, and quits
  without entering the game loop; it does NOT save a map or instantiate a specific vehicle.
  `[EXECUTION-VERIFIED:2026-09-24]`
- To confirm a specific new object actually compiled, use
  `./Makeobj-Extended-ex-15.exe LIST pak128.Britain-Ex/<name>.pak` and check the object line
  (e.g. `vehicle douglas-dc-8-10`, `vehicle ger-s69`).
  `[EXECUTION-VERIFIED:2026-09-24]`
- In-game behaviour testing is manual for now: Squirrel (scenario scripting, the usual
  automation path) has been broken and is in the process of being re-integrated. Until it is
  working, the `-generate_map` path neither applies `-startyear` nor
  saves. This needs a blank map at the vehicle's intro year and a person to buy/run it;
  `demo.sve` is 1943 and unsuitable for a 1911 or 1959 introduction.
  `[EXECUTION-VERIFIED:2026-09-24]`

## Planned sections

- Known build pitfalls.

## Open questions

- Should the `New/Makefile` `archives` target be repaired to archive `$(PAKDIR)`? The release
  archive is currently produced by the staging step in
  [releases-and-versioning](releases-and-versioning.md).
