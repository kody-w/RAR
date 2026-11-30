#!/usr/bin/env python3
"""Run the Hive release rehearsal that came with the closed proposal kody-w/rapp-1#45, exactly as it was.

Fetches three public files from the kept branch at one pinned commit, refuses any whose sha256 is not the
pinned one, runs the rehearsal in a throwaway folder and prints one line: N of M. The rehearsal builds a
made-up estate from unsigned drafts, so a pass is a rehearsal and never authority. Nothing is installed and
nothing is kept. Python 3, standard library only. Exit 0 only when every step passes.
"""
import contextlib, hashlib, io, os, runpy, sys, tempfile, urllib.request

PIN = {"commit": "9646957221e34b5f86ead92f3688e668d71ba1c0",
       "rapp.py": "1a04362b02f14c1e37b70c6b4f72d79e92df1cc9c2b5b394e8e1b141fc0b6050",
       "rapp_registry.py": "f8eceb7364a5a4b0abb576ab5d841b8a551d7f18230062a391f7c6ebce5364a8",
       "examples/09_distributed_hive_lts.py": "de2b1f590abc5285b1a0ea4bc4473e12eb06d37a470feea018088940e5f4f4a0"}
RAW = "https://raw.githubusercontent.com/kody-w/rapp-1/{commit}/{name}"
RUN = "examples/09_distributed_hive_lts.py"
STEPS = 43  # the steps the rehearsal printed when this pin was taken


def main():
    with tempfile.TemporaryDirectory() as folder:
        for name in (n for n in PIN if n != "commit"):
            data = urllib.request.urlopen(RAW.format(commit=PIN["commit"], name=name), timeout=30).read()
            if hashlib.sha256(data).hexdigest() != PIN[name]:
                print(f"{name}: sha256 does not match the pin; refusing"); return 2
            path = os.path.join(folder, name)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
        os.chdir(folder)
        out, code = io.StringIO(), 0
        try:
            with contextlib.redirect_stdout(out):
                runpy.run_path(os.path.join(folder, RUN), run_name="__main__")
        except SystemExit as stop:
            code = stop.code if isinstance(stop.code, int) else (0 if stop.code is None else 1)
        lines = out.getvalue().splitlines()
        passed = sum(1 for line in lines if line.lstrip().startswith("[OK]"))
        stopped = [line.strip() for line in lines if line.lstrip().startswith("[--]")]
        print(f"hive release rehearsal at kody-w/rapp-1@{PIN['commit'][:12]}: {passed} of {STEPS}")
        for line in stopped:
            print("stopped at:", line)
        return 0 if code == 0 and passed == STEPS and not stopped else 1


if __name__ == "__main__":
    raise SystemExit(main())
