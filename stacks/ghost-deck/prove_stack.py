#!/usr/bin/env python3
"""Tries what the full stack says about your AI: it is only files, it travels on a card without the internet, and any Brainstem brings it to life.

  python3 prove_stack.py      needs git, the Brainstem's own packages (flask, requests) and cryptography (51 or newer)

It fetches the newest Brainstem, then lets nothing out of this computer. An AI made up for this test is packed as one rapp/1 egg, sealed
on a RAR card, opened with its seven words and put into two Brainstems that never met it. Everything used is open code in this repository.
It does not show a person doing it with buttons, and the AI model's words come from a stand-in."""
import hashlib, json, shutil, subprocess, sys, tempfile, threading, zipfile, io
from http.server import ThreadingHTTPServer
from pathlib import Path

H = Path(__file__).resolve().parent; R = H.parents[1]
sys.path[:0] = [str(H), str(R / "cards"), str(R / "stacks/egg-hatch")]
import prove, rapp1, rar_card

SOUL = "You are Pip. Your favourite word is halcyon."
SKILL = prove.HELLO.replace("one file was enough", "high tide at seven")
FACT = "Mara's boat is called Quince"
LOCAL = ("127.0.0.1", "localhost", "::1")
SHUT = '''import sys
def shut(event, args):
    to = args[0] if event == "socket.getaddrinfo" else args[1][0] if event == "socket.connect" and isinstance(args[1], tuple) else None
    if to is not None and str(to) not in ("127.0.0.1", "localhost", "::1", "None"): raise OSError("the network is off")
sys.addaudithook(shut)
'''


def living(folder):
    """What makes this AI itself, as files: who it is, what it can do, what it remembers. Not the engine."""
    keep = [folder / "soul.md", folder / "agents/hello_agent.py", *sorted((folder / ".brainstem_data").rglob("*.json"))]
    return {str(f.relative_to(folder)): f.read_bytes() for f in keep}


def main():
    said = []
    def say(card, holds, what): said.append(bool(holds)); print(f"{'holds ' if holds else 'BREAKS'}  {card}: {what}", flush=True)
    with tempfile.TemporaryDirectory() as t:
        T = Path(t).resolve(); prove.clone("rapp-installer", T / "grail"); src = T / "grail/rapp_brainstem"
        prove.RUN = SHUT + prove.RUN; exec(SHUT, {})
        try: prove.get("https://github.com"); off = False
        except OSError: off = True
        say("the network is off", off, "nothing here could reach github.com from now on.")
        ai = ThreadingHTTPServer(("127.0.0.1", 0), prove.AI); threading.Thread(target=ai.serve_forever, daemon=True).start()

        first = T / "phone"; shutil.copytree(src, first); (first / "soul.md").write_text(SOUL); (first / "agents/hello_agent.py").write_text(SKILL)
        b = prove.Brainstem(first, ai.server_port)
        try: b.chat("call ManageMemory " + json.dumps({"memory_type": "fact", "content": FACT}))
        finally: b.stop()
        rappid = rapp1.mint_rappid("example", "pip"); egg = rapp1.pack_egg("organism", rappid, "2026-12-25T00:00:00.000Z", {**living(first), "rappid.json": json.dumps({"rappid": rappid}).encode()})

        chant = rar_card.chant_of(rar_card.sealed_seed()); priv, pub = rar_card.keypair(); lock = rar_card.lock(priv, chant); place = "cards/pip/one.sealed"
        stick = T / "stick"; stick.mkdir(); (stick / "one.sealed").write_bytes(rar_card.seal(pub, place, {"kind": "brainstem"}, egg)); (stick / "lock").write_bytes(lock)
        sealed = (stick / "one.sealed").read_bytes(); words = list(chant) if isinstance(chant, (list, tuple)) else str(chant).split()
        say("the card tells nothing", FACT.encode() not in sealed and b"halcyon" not in sealed, "neither the fact nor the personality can be read in the sealed file.")
        def refused(f):
            try: f(); return False
            except Exception: return True
        other = rar_card.chant_of(rar_card.sealed_seed()); hurt = bytearray(sealed); hurt[-20] ^= 1
        say("only its words open it", refused(lambda: rar_card.unlock(lock, other)) and refused(lambda: rar_card.open_sealed(priv, place, bytes(hurt))), "other words opened nothing, and with one bit changed it was refused.")
        back = rar_card.open_sealed(rar_card.unlock((stick / "lock").read_bytes(), " ".join(words)), place, sealed)[1]
        say("it arrives whole", back == egg, f"{len(sealed):,} bytes went over, and what came out was byte for byte what went in.")

        up, engine = [], hashlib.sha256((src / "brainstem.py").read_bytes()).hexdigest()
        for name in ("laptop", "desktop"):
            d = T / name; shutil.copytree(src, d)
            with zipfile.ZipFile(io.BytesIO(back)) as z:
                for f in z.namelist():
                    if f not in ("manifest.json", "rappid.json"): (d / f).parent.mkdir(parents=True, exist_ok=True); (d / f).write_bytes(z.read(f))
            b = prove.Brainstem(d, ai.server_port)
            try: told = b.told(); up.append("halcyon" in told and FACT in told and "high tide at seven" in b.chat("call Hello {}")["response"] and hashlib.sha256((d / "brainstem.py").read_bytes()).hexdigest() == engine)
            finally: b.stop()
        say("it lights up on any Brainstem", all(up) and len(up) == 2, f"{sum(up)} of 2 Brainstems that never met it had its personality, its fact and its skill, with the engine unchanged.")
        empty = T / "nobody"; shutil.copytree(src, empty); b = prove.Brainstem(empty, ai.server_port)
        try: told = b.told(); say("a Brainstem without it is somebody else", "halcyon" not in told and FACT not in told, "the same engine with none of its files knew nothing of it.")
        finally: b.stop()
    print(f"\n{sum(said)} of {len(said)} hold today."); return 0 if all(said) else 1


if __name__ == "__main__": sys.exit(main())
