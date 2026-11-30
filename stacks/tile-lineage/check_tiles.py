#!/usr/bin/env python3
"""Run the tile checks that came with the closed proposal kody-w/rapp-1#25, exactly as they were.

Fetches two public files from the kept branch at one pinned commit, refuses either if its sha256 is not the
pinned one, runs them in a throwaway folder and prints one line: N of M. Nothing is installed and nothing is
kept. Python 3, standard library only. Exit 0 only when every check passes.
"""
import contextlib, hashlib, io, os, re, runpy, sys, tempfile, urllib.request

PIN = {"commit": "5384d2127c68edc4607d3617fd9dcf507ed6b9e0",
       "rapp.py": "52abf1078d0159ec5c892bb03c4b688f04ee5cfcc13747890f1f3f383bb0b7fb",
       "conformance.py": "d28af08ccd6d6047e2dcb2489dd24111ba99b900729807c66d3fa84ba0a8bc53"}
RAW = "https://raw.githubusercontent.com/kody-w/rapp-1/{commit}/{name}"
RUN = "conformance.py"
LINE = re.compile(r"(\d+) controlled checks \| (\d+) PASS \| (\d+) FAIL")


def main():
    with tempfile.TemporaryDirectory() as folder:
        for name in (n for n in PIN if n != "commit"):
            data = urllib.request.urlopen(RAW.format(commit=PIN["commit"], name=name), timeout=30).read()
            if hashlib.sha256(data).hexdigest() != PIN[name]:
                print(f"{name}: sha256 does not match the pin; refusing"); return 2
            with open(os.path.join(folder, name), "wb") as f:
                f.write(data)
        sys.path.insert(0, folder); os.chdir(folder)
        out, code = io.StringIO(), 0
        try:
            with contextlib.redirect_stdout(out):
                runpy.run_path(os.path.join(folder, RUN), run_name="__main__")
        except SystemExit as stop:
            code = stop.code if isinstance(stop.code, int) else (0 if stop.code is None else 1)
        found = LINE.findall(out.getvalue())
        if not found:
            print("no result line was printed; treat as not run"); return 1
        total, passed, failed = map(int, found[-1])
        print(f"tile checks at kody-w/rapp-1@{PIN['commit'][:12]}: {passed} of {total}")
        return 0 if code == 0 and failed == 0 and passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
