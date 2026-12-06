"""Run the gate-4 comparative checks (see New/ai/fuel/gate4-comparative-checks.md)."""

import os
from pathlib import Path
import shlex
import shutil
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ENGINE = ROOT.parent / "simutrans-extended-sources"
OBJECTS = ENGINE / "build/msys2-sdl3"
SCRATCH = ROOT / "ai/temp"
MSYS = Path("C:/msys64")


def build(work, env):
    compiler = MSYS / "mingw64/bin/g++.exe"
    flags_file = work / "flags.mk"
    flags_file.write_text("probe_flags:\n\t@echo $(CXXFLAGS)\n\t@echo $(LDFLAGS) $(LIBS)\n")
    make = [MSYS / "usr/bin/make.exe", "-s", "-f", "Makefile", "-f", flags_file,
            "CFG=msys2-sdl3", "BUILDDIR=build/msys2-sdl3", "WITH_REVISION=", "DUMMY=", "probe_flags"]
    lines = subprocess.check_output(make, cwd=ENGINE, env=env, text=True).splitlines()
    compile_flags, link_flags = [
        shlex.split(line.replace("-I/mingw64/", "-IC:/msys64/mingw64/")) for line in lines[-2:]
    ]

    original = (ENGINE / "simmain.cc").read_text(encoding="utf-8")
    insertion = 'printf( "MAP-GEN: PASS'
    if original.count(insertion) != 1:
        raise RuntimeError("The engine's headless map entry point has changed.")
    main = work / "simmain.cc"
    main.write_text('#include "calibration_probe.h"\n' +
                    original.replace(insertion, "run_probe(welt);\n\t\t" + insertion), encoding="utf-8")

    sources = {"simmain.o": main, "convoy.o": ENGINE / "convoy.cc",
               "simconvoi.o": ENGINE / "simconvoi.cc", "vehicle/vehicle.o": ENGINE / "vehicle/vehicle.cc"}
    objects = {p.relative_to(OBJECTS).as_posix(): p for p in OBJECTS.rglob("*.o")
               if "-makeobj" not in p.name and "-nettool" not in p.name}
    for relative, source in sources.items():
        target = work / relative.replace("/", "_")
        result = subprocess.run([compiler, *compile_flags, "-w", "-fno-access-control", "-I.", "-I", HERE,
                                 "-c", source, "-o", target], cwd=ENGINE, env=env,
                                capture_output=True, text=True)
        if result.returncode:
            print(result.stderr[-4000:])
            raise SystemExit(1)
        objects[relative] = target
    response = work / "link.rsp"
    response.write_text("\n".join([f'"{p.as_posix()}"' for p in objects.values()] + link_flags))
    subprocess.run([compiler, "@link.rsp", "-o", "probe.exe"], cwd=work, env=env, check=True)


def main():
    SCRATCH.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=SCRATCH, prefix="gate4-build-") as directory:
        work = Path(directory)
        env = dict(os.environ, PATH=f"{MSYS}/mingw64/bin;{MSYS}/usr/bin;" + os.environ["PATH"],
                   TEMP=str(work), TMP=str(work), SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
        build(work, env)
        data = work / "data"
        data.mkdir()
        for folder in ("config", "text", "font", "themes", "script", "pak128.Britain-Ex"):
            shutil.copytree(ENGINE / "simutrans" / folder, data / folder)
        subprocess.run([work / "probe.exe", "-use_workdir", "-singleuser", "-objects", "pak128.Britain-Ex",
                        "-generate_map", "-map_size", "32,32", "-map_towns", "0", "-map_factories", "0",
                        "-map_attractions", "0", "-nosound", "-nomidi", "-lang", "en"],
                       cwd=data, env=env, check=True, timeout=3600)
        output = SCRATCH / "gate4-raw"
        if output.exists():
            shutil.rmtree(output)
        output.mkdir()
        for filename in ("calibration-journeys.csv", "calibration-handcheck.csv",
                         "calibration-hand-arithmetic.csv", "calibration-sections.csv",
                         "calibration-water-law.csv", "acceleration-results.csv",
                         "fleet-modes.csv"):
            shutil.copyfile(work / filename, output / filename)
        print(f"Engine measurements: {output}")


if __name__ == "__main__":
    main()
