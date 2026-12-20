"""Run the in-game coupling check against the built pak.

Stages tools/in_game_check.nut with the engine's empty-16x16.sve fixture into
the built pakset's scenario directory, runs the engine with -timeline 0, and
removes the staged scenario afterwards. Prints the engine's COUPLING-INGAME
lines and exits 0 on COUPLING-INGAME PASS.

Usage: py -3 New/ai/coupling/tools/run_in_game_check.py [--exe PATH] [--simutrans PATH] [--timeout SECONDS]
"""
import argparse
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
DEFAULT_SIMUTRANS = os.path.abspath(os.path.join(ROOT, "..", "simutrans-extended-sources", "simutrans"))
SCENARIO_NAME = "coupling-in-game"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--exe", default=None)
    parser.add_argument("--simutrans", default=DEFAULT_SIMUTRANS)
    parser.add_argument("--timeout", type=int, default=180)
    args = parser.parse_args()

    simutrans = os.path.abspath(args.simutrans)
    exe = os.path.abspath(args.exe) if args.exe else os.path.join(simutrans, "Simutrans-Extended-debug-optimised.exe")
    pakset = os.path.join(simutrans, "pak128.Britain-Ex")
    fixture = os.path.join(ROOT, "..", "simutrans-extended-sources", "tests", "empty-16x16.sve")
    source = os.path.join(HERE, "in_game_check.nut")
    scenario_dir = os.path.join(pakset, "scenario", SCENARIO_NAME)
    log_path = os.path.join(ROOT, "ai", "temp", "coupling-in-game.log")

    for path in (exe, fixture, source):
        if not os.path.exists(path):
            print("FAIL: missing " + path)
            return 1

    if os.path.isdir(scenario_dir):
        shutil.rmtree(scenario_dir)
    os.makedirs(scenario_dir)
    log_dir = os.path.dirname(log_path)
    if log_dir and not os.path.isdir(log_dir):
        os.makedirs(log_dir)

    process = None
    try:
        shutil.copyfile(source, os.path.join(scenario_dir, "scenario.nut"))
        shutil.copyfile(fixture, os.path.join(scenario_dir, "empty-16x16.sve"))
        args_list = [
            exe,
            "-use_workdir",
            "-singleuser",
            "-objects", "pak128.Britain-Ex",
            "-scenario", SCENARIO_NAME,
            "-debug", "1",
            "-nomidi",
            "-nosound",
            "-fast_forward",
            "-timeline", "0",
        ]
        startupinfo = None
        if os.name == "nt":
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            startupinfo.wShowWindow = 6
        with open(log_path, "wb") as log_fh:
            process = subprocess.Popen(args_list, cwd=simutrans, stdout=subprocess.DEVNULL, stderr=log_fh, startupinfo=startupinfo)
            start = time.time()
            stopped = False
            while process.poll() is None and time.time() - start < args.timeout:
                time.sleep(0.25)
                try:
                    with open(log_path, "r", encoding="utf-8", errors="replace") as probe:
                        text = probe.read()
                    if any(marker in text for marker in ("COUPLING-INGAME PASS", "COUPLING-INGAME FAIL", "Script error occurred")):
                        stopped = True
                        break
                except OSError:
                    pass
            if process.poll() is None:
                if stopped:
                    time.sleep(1.0)
                if process.poll() is None:
                    process.kill()
                process.wait()
        with open(log_path, "r", encoding="utf-8", errors="replace") as log_fh:
            log = log_fh.read()
        lines = [line for line in log.splitlines() if "COUPLING-INGAME" in line or "Incompatible pak file" in line]
        for line in lines:
            print(line)
        if "COUPLING-INGAME PASS" in log:
            print("PASS: coupling in-game check")
            return 0
        print("FAIL: coupling in-game check (full log: " + log_path + ")")
        return 1
    finally:
        if process is not None and process.poll() is None:
            process.kill()
            process.wait()
        shutil.rmtree(scenario_dir, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
