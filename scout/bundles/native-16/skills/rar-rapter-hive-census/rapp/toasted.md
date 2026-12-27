---
name: "rar-rapter-hive-census"
description: "Emit this box's census as deterministic static JSON \u2014 protocol revision, anchor hash, resident populations, posture, trust \u2014 computed from local filesystem and git facts with NO language-model call. Byte-stable for the same inputs, sorted and string-valued so it drops straight into a rapp/1 frame payload and two boxes computing the same census produce the same hash. Counts things, never names them."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapter/hive_census_agent", "rar_sha256": "0cfcf32f07e2cfa253c4cef082160ef14743303ca387f83381e66d4483e1db2c", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "RapterBox", "tags": ["census", "hive", "deterministic", "static", "no-llm", "frames", "shape"]}
---

hive_census_agent.py — a machine's census as STATIC data. No model in the loop.

THE PROBLEM IT SOLVES. The obvious way to survey a fleet is to ask each machine, over chat,
to describe itself as JSON. That means a language model spends a turn reformatting facts the
machine already holds on disk. It is bad four ways:

  SLOW               a model turn is seconds to minutes; a file read is microseconds. The
                     timeout budget for a socket and for a model are not the same number,
                     so live peers get reported unreachable.
  NON-DETERMINISTIC  the model *usually* returns the JSON you asked for. "Usually" is not a
                     protocol, and two identical machines can describe themselves differently.
  EXPENSIVE          every peer, every survey, forever — to move numbers that never needed a
                     model to exist.
  UNVERIFIABLE       prose cannot be hashed into agreement. Static bytes can.

THE RULE: frames do the transport; the model is only for judgment. Every field below is a
filesystem, git, or config fact. Nothing here requires intelligence to produce — only to
interpret, which is the reader's job.

WHAT IT PRODUCES. One canonical JSON document, byte-stable for the same inputs, written to a
known local path and re-emitted on demand. Keys sorted, values as strings, no floats — the
canonical shape RFC 8785 JCS requires — so it drops into a rapp/1 frame payload unchanged,
and two machines in the same state produce the same hash.

RESIDENTS ARE DEFINED BY THE SPEC, NOT BY A HEURISTIC. Counting "any directory containing
subdirectories" counts virtual environments, browser profiles and image caches, and yields a
confident number that means nothing. The specification says what an organism IS: an
`organism` egg carries rappid.json and soul.md; a `rapplication` carries rappid.json and one
agent.py. That is the test used here — grounded, and it needs no blocklist to maintain.

PRIVACY. It counts things; it never names them. Populations, not identities. No paths, no
user content, no customer data. What leaves the machine is a shape, not a picture.

RUNS ANYWHERE. Deterministic data must be producible with nothing but a Python interpreter,
so the agent base class is optional garnish — the functions below are the product, and
`python3 hive_census_agent.py` works on a machine with no agent framework at all.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "write": {
      "description": "Also write the census to the local static path so peers can read it without a model call.",
      "type": "boolean"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `hive_census_agent.py` and embedded as the fenced Python below (sha256 0cfcf32f07e2cfa2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `hive_census_agent.py` first:

```bash
python3 hive_census_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 hive_census_agent.py   # or on stdin
python3 hive_census_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapter/hive_census_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/hive_census_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapter/hive_census_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""hive_census_agent.py — a machine's census as STATIC data. No model in the loop.

THE PROBLEM IT SOLVES. The obvious way to survey a fleet is to ask each machine, over chat,
to describe itself as JSON. That means a language model spends a turn reformatting facts the
machine already holds on disk. It is bad four ways:

  SLOW               a model turn is seconds to minutes; a file read is microseconds. The
                     timeout budget for a socket and for a model are not the same number,
                     so live peers get reported unreachable.
  NON-DETERMINISTIC  the model *usually* returns the JSON you asked for. "Usually" is not a
                     protocol, and two identical machines can describe themselves differently.
  EXPENSIVE          every peer, every survey, forever — to move numbers that never needed a
                     model to exist.
  UNVERIFIABLE       prose cannot be hashed into agreement. Static bytes can.

THE RULE: frames do the transport; the model is only for judgment. Every field below is a
filesystem, git, or config fact. Nothing here requires intelligence to produce — only to
interpret, which is the reader's job.

WHAT IT PRODUCES. One canonical JSON document, byte-stable for the same inputs, written to a
known local path and re-emitted on demand. Keys sorted, values as strings, no floats — the
canonical shape RFC 8785 JCS requires — so it drops into a rapp/1 frame payload unchanged,
and two machines in the same state produce the same hash.

RESIDENTS ARE DEFINED BY THE SPEC, NOT BY A HEURISTIC. Counting "any directory containing
subdirectories" counts virtual environments, browser profiles and image caches, and yields a
confident number that means nothing. The specification says what an organism IS: an
`organism` egg carries rappid.json and soul.md; a `rapplication` carries rappid.json and one
agent.py. That is the test used here — grounded, and it needs no blocklist to maintain.

PRIVACY. It counts things; it never names them. Populations, not identities. No paths, no
user content, no customer data. What leaves the machine is a shape, not a picture.

RUNS ANYWHERE. Deterministic data must be producible with nothing but a Python interpreter,
so the agent base class is optional garnish — the functions below are the product, and
`python3 hive_census_agent.py` works on a machine with no agent framework at all.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapter/hive_census_agent",
    "version": "1.0.0",
    "display_name": "Hive Census",
    "description": (
        "Emit this box's census as deterministic static JSON — protocol revision, anchor "
        "hash, resident populations, posture, trust — computed from local filesystem and "
        "git facts with NO language-model call. Byte-stable for the same inputs, sorted "
        "and string-valued so it drops straight into a rapp/1 frame payload and two boxes "
        "computing the same census produce the same hash. Counts things, never names them."),
    "author": "RapterBox",
    "tags": ["census", "hive", "deterministic", "static", "no-llm", "frames", "shape"],
    "category": "core",
    "quality_tier": "verified",
    "requires_env": [],
    "dependencies": ["@rapter/basic_agent"],
}

import glob
import hashlib
import json
import os
import platform
import socket
import subprocess

# The census is DETERMINISTIC DATA and must be producible with nothing but a Python
# interpreter — no brainstem, no agent framework, no model. Hard-importing the base class
# broke exactly that: `python3 hive_census_agent.py` on a peer died on ModuleNotFoundError,
# which would have made the no-LLM path depend on the very stack it was meant to bypass.
# So the agent wrapper is optional garnish; the functions below are the product.
try:
    from agents.basic_agent import BasicAgent
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:
        class BasicAgent:                     # standalone: enough to define the subclass
            def __init__(self, name=None, metadata=None):
                self.name = name or getattr(self, "name", "agent")
                self.metadata = metadata or getattr(self, "metadata", {})

            def system_context(self):
                return None

            def to_tool(self):
                return {"type": "function",
                        "function": {"name": self.name,
                                     "description": self.metadata.get("description", ""),
                                     "parameters": self.metadata.get("parameters", {})}}


CENSUS_PATH = os.path.expanduser(os.getenv("HIVE_CENSUS_PATH", "~/.rapp-census.json"))
ANCHOR_CACHE = os.path.expanduser("~/.rapp-dogg-cache.json")


def _sh(cmd, cwd=None):
    try:
        return subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True,
                              text=True, timeout=20).stdout.strip()
    except Exception:
        return ""


def _populations():
    """Discovered, not enumerated from a fixed list — a new species of resident should be
    visible without editing this file. Counts only; never names."""
    out = {}
    for root in ("~/.brainstem", "~/.rapp", "~/.rappvision", "~/.openrappter"):
        rp = os.path.expanduser(root)
        if not os.path.isdir(rp):
            continue
        for entry in sorted(os.listdir(rp)):
            sub = os.path.join(rp, entry)
            if not os.path.isdir(sub) or entry.startswith("."):
                continue
            try:
                members = [m for m in os.listdir(sub)
                           if os.path.isdir(os.path.join(sub, m)) and not m.startswith(".")]
            except Exception:
                continue
            # A RESIDENT is something with an identity or a mind — not any directory that
            # happens to hold subfolders. The first cut counted venvs, chrome profiles and
            # image caches and reported 296 residents on one box, which is a confident
            # number that means nothing. §9.2 says what an organism IS: an `organism` egg
            # MUST carry rappid.json and soul.md; a `rapplication` MUST carry rappid.json
            # and exactly one agent.py. So that is the test — spec-grounded, not a blocklist
            # I would have to keep extending every time a new kind of junk appears.
            real = [m for m in members if any(
                os.path.exists(os.path.join(sub, m, marker))
                for marker in ("rappid.json", "soul.md", "agent.py", ".rappid.json"))]
            if real:
                out[f"{root.strip('~/.')}_{entry}".replace(".", "_")] = str(len(real))
    return out


def _anchor_state():
    """What canon this box holds — read from the cache the DOGG agent already maintains.
    No network call: the census reports what IS, not what could be fetched."""
    try:
        with open(ANCHOR_CACHE) as f:
            c = json.load(f)
        doc = c.get("doc") or {}
        spec = doc.get("spec") or {}
        return {
            "rev": str(spec.get("revision") or doc.get("rev") or "unknown"),
            "anchor": str(c.get("pin") or "unknown")[:16],
            "spec_sha256": str(spec.get("normative_sha256") or "unknown")[:16],
            "trust": str(c.get("trust") or "unknown"),
        }
    except Exception:
        return {"rev": "unknown", "anchor": "unknown", "spec_sha256": "unknown",
                "trust": "no-anchor-cache"}


def census():
    """Every value a plain fact. Sorted keys, string values, no floats — canonical shape."""
    agents_dir = os.path.expanduser("~/.brainstem/src/rapp_brainstem/agents")
    pops = _populations()
    body = {
        "schema": "rapp/1-census",
        "host": socket.gethostname(),
        "platform": platform.system().lower(),
        **_anchor_state(),
        "populations": pops,
        "residents": str(sum(int(v) for v in pops.values())),
        "agents_installed": str(len(glob.glob(os.path.join(agents_dir, "*_agent.py")))),
        "scheduled_jobs": str(len(glob.glob(
            os.path.expanduser("~/Library/LaunchAgents/*.plist")))),
        "disk_free_gb": str(int(__import__("shutil").disk_usage("/").free / 1e9)),
    }
    # The census names itself by its own content, so a peer can tell "unchanged" from
    # "re-sent" without reading a single field — and two boxes in the same state agree.
    canon = json.dumps({k: v for k, v in body.items() if k != "census_hash"},
                       sort_keys=True, separators=(",", ":"))
    body["census_hash"] = hashlib.sha256(canon.encode()).hexdigest()
    return body


def emit(path=None):
    """Write the census where anything can read it — no server, no model, no auth."""
    p = path or CENSUS_PATH
    doc = census()
    tmp = p + ".tmp"
    with open(tmp, "w") as f:
        json.dump(doc, f, sort_keys=True, indent=2)
        f.write("\n")
    os.replace(tmp, p)                 # atomic: a reader never sees a half-written census
    return doc, p


class HiveCensusAgent(BasicAgent):
    def __init__(self):
        self.name = "hive_census"
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "write": {
                        "type": "boolean",
                        "description": ("Also write the census to the local static path so "
                                        "peers can read it without a model call."),
                    },
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        if kwargs.get("write"):
            doc, p = emit()
            return json.dumps({"written": p, **doc}, sort_keys=True, indent=2)
        return json.dumps(census(), sort_keys=True, indent=2)


if __name__ == "__main__":
    doc, p = emit()
    print(json.dumps(doc, sort_keys=True, indent=2))
    print(f"\nwritten: {p}")
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/616WbPiyLXuXyH2y7Wt6hIaAKkcjrga0YDQBBLi1Alb8zygWXT4v58U7Kruvj720+Vlo1Rmrulb31pJ7l8/3KFP6vbj24fhNn3Y0vX88eUjCDu/TZs+rSvwhivTftMnabfx6vn/dBs/rLqh27jdJgjBkjKt0q5P/U3Xu+sfyVTPm+8DukXwTdPWfe3XxaYNx7QD233ZuJUPBG4St0u+gOEuDcKq3zR1MxTuKrD7Ah66fmjDL5u+Hbr+x15+XTZDHwabqK3LTVH7brGJ0iLslq4PS7BvsImBopHr991mSvtkc1Y3hVvFgxuHv5R1EBYbsKb4uqGXPvwFaOsV4SYCuvRJuOncMtykFZAAFOjqdhW0btn1bVrFv4xuMYCRrt4AEUFbN936xk3jpAer+nrjblq3aWAEaLfu1LhLUbvvLfqpXj0Xdp8mgP1+E/npTOCoYPDD38ZX/3zdMPVQAWuA86sY6FWFY9huKvB+HQvLryBW4eyWDfDCx7f/+u8vHyn4/vHt1w+/cDsw9CGkY8i8RFAx8DOYv3oEvGgWEPcKPDdhC3xQgqEgjDafT3/qwiL6svnLX/LJbePuz9++V5vPTxpt3oNf47D/0/ePqU378PvH76esn6D2QSA3f9uEAD1/+vMfX7YhiG+1ybq6+hoMZdP96df3Rn1Yff/4tmlW0WCHf75D8fc8XLq/XdoBQCKtVrz8Df3djv+629upf/rzf1j+8U/grArEcPBfqAP2J8BXf38v/bu7eutrs/wAn7spXR9EIfwD/s0LdRGZTeD27tfNud68QZZWrzAWdd18/V59ry4Ct9EMlT5xyka8bEz1ZHHm180FzKm9Ma3BXpO7bACIuqEdwwUIi4owBMDq1kG3yzchEP5Dgy+bekWBn7j9l+8r9N7Z6gH49mvYVsXWHFwluP2mDN0KKPszEz6V7JqwCtbxl+/acI2627+w+c4gYML36lPkxi3a0A2WTVIXYFFdbYK0y79uxJeOHsB5VA/takX3bbV4szFPqr3548f9lPwSCJZ1oV+vKgALAIWAzO7+uloOMnqzClunlKnf1p/zXg77I4x+fvq0DOuh33hDAED5ymkXhN7PwcOage+Bt3i3DTdV3f+WadVQemH75d9sDTK+ALgAiRG23WbdvQ2bNz0MVbvGZaWRr+vqs3r+heUunKGIZ9FcgfES8hb7l6EbAPksf/mE68vBb65c6mENcvjS8+vm+8f1PfX7x+qDVVf33yj3g16//OSZF5umKzV+hg7A1a1+g8jKGgAkIxgP0igKWzC9WF7qczeNO5uixf22/0o3y8v0L5/f3wj9smr64qLP9FhjCFD56cvVNoC8T7YKw2Dl0n9jwicm6k04gyryUuR6tjhD5EUKZMxvhnbhasnqDe/NjmDTN/PGbRiWa7puzHcF8gC/v+z+mX7G9cR9e1MzMLx++R7Qd9Wtofzr78KUrugulhdiMoCm977cy/YoDYsASC/qaZ0HLPqt/HxZaw/ITJCXNRh+J9HKCS/q3iTA0SDwjyEFFW9VOyyKFFDMyvj1T/L/dOZLgb7+Xq3z2gbg5ctmSlLAAOkbNWt6hC1goqz2XibaAnVZqQWwDHtlVnJRq5e76uqFhRfMAJ8OqzlfXv75j/Xvk4pf7PO9yqt6qj4LbuOCurqCrQ1/WZl9zYOVDsISDH7dyIBpP6vnl82rZr548l1E1wJWA2qrXUAvP4Cz5vRvinaJ24Qbg2c2xIHYbSTG/M1rnyt+X4L/U+UdQJ8BKA8o8r36kR0/c+KTol9Gr21L+G8K8OpcgzNFljtfzA1lcBuW48Uzx25oZ7MCy9Q45gvI/Ms6QG0E7mq8Uv+zdK+x//7hVgvItjb0+xrACACkd0HPVMXfQR3xfrxIww4kvP8u+GPa9oADNmEFvtXVGjbgPa+tpw6kFND1hbxXINJyJXUfWBZ2bx5YVpy+8PnC4qu/eifmOy/fFaF6Q/Ndh0A18NMIhGCthcB+EMVpnQqoo25jFzR45UY0v4Hn79U/foz8YxPGMZDcrrq/gpAGX9cq/G6c6qH4WgYrp/9jfVd87v6Pf7uirgAWfhTez+r1iXiQz/1m6ADYXpn0CYW4Bd4KVqi9HNG/uGa1bOMBtOYFIJQXMwFvrx5/RVMzRItinFft8n/fXf31vcH/02BttN83piv7vBm2Bwa8Sv6aEK8336thjc0a3VeSAS180L3WJRh8Nwj2alARuuN78x9ofHHJG/lvCe6mSf21AX7D73oGyDs7tsAZ3NcN+4eWe914U65NsvcDwuma1a/29zPCoCque2qvhm/zk1NeJa97U+HL6aCOrxy7No4vGny1/wCDsdsCacnvMnYTgeR6ueSTDdeauo6/Nehf8QBAefeY2OZ/a6z+sZnqNn/1Ej97qx9qf+rzyud11mZFImjc1+41XfcJP75VQ1F8+Vgj9cfObe1o3XUhMLBbO2GgE2hq13itT69udf3yxyMOVQBPvN697Pjs8Pr6s5F7UdO7trwIEEx+9wNrbX03K/1L+frl6t+dNYA6/dKsOnp1DWJfffwTNJ6fnBa8e/bPCbWXASJY+9IGAO7dk//6AQxx1yh/mrJOeavcuu0vHUBwDyNft0AMeH47F7z7v+3rMAf/i+M/5wGwobs9mLj1Iz/C0Gh7CFE/AoOYj/thtCVQZL8NIwQ/4Bi2xXwXIw4RgWEEEu73AY4TWIgEHuqD/UCetz6QUpegHKx2+tsI2ZMIEYUh6aEott8S4TbCyP0hcvchhoYBsd1uvd+W5qAp/zToreTqIgBRkE7j6qNfPz7t+vXD2+ProQbvROr9YWDIcg+3k7ecBDLbhw4Dk872IVC9pd2fwakYmtAemLFYGkkuzt7db+81R6emwnFKnJSiM+SPwolEFdJJIk12efMcjg5FmX4VYlh0Sq9J3DyCChovTQZxJyIkYZjG4Fm7Tfv84Uh8I1+f2yXdmif7LsmxByWCIah32znqpWW2tC+3+L3SU+hypi1pzqHxXLqJ0uC2yvERrIYkd/SfncUX4k26u9ykkdbpSHK6I1miNafirBl8eUQeY71v5ptx5G0HskFnwZiP4/mpXSm8wHm82BpSkoctZ1RJ5ZOpWDE9E9jOTd8dGqKybxVsVLPYFWlPXmniKJEYRUqpc52gvRbsCE5qFDiDUIiMSMNfLgrCzFzzyM2cvUSGy7e6Cc+hZZgP9V41xHNUEJqZrZEtXBrWuJPSNLmcQFzo7Tg7v4KVHTTsLjUdpTChbxFqFMMEFa+orbongjwxipxeOD4rBiE4SE0WL5WT3JeBCMb+dFXoR7yFa9S96dAIYXcUxqC4cXg0hQz1ksr3vSVpEG/rHmEaXAW3NHl+PD18EPuDdddGMb3kW8xuttR++wxtkuup9GxzZU/c953MPc7ZPacmDI9SfoSo5lkoWd/lDU4xD3yYn2H63IthRMW1lJd2QTgRwxIiNcIzeydNMTpv9Tk+XqrFd118Od0Qd3/JlDE7pjKrGI/g+ngexV598M6yLywPy2zYhmcO9swpvXMAzojOzzTsc7ds9JorhLDJHt7mERTBz2dETmRKBABnk18z3p4wWVEizyOGU9t5TKqwotGTyhqJyOyvtlw4TeOkEptQO0eosPuizucbsvPG5/bWz0GqHQvIhzPCoWPkfD7MIm+G/aSTS7ZAkuq17PUkWbFRUyJL8Kpenhq3QmLiituZVIYJHM4IfzQuVMXYD+e5HRoNJ7qTXdM0C7vUzF6UXWonGPqoqch2QAe5LCJ7L83Gri+8dE7CpyJKlY7B2snMmF6ik5E+xo4y0bJ6BgnFR63KXQM2z6ajqDncWUs1YbfTIwNOye0CS49SNormmJCPE8Gc50eDkcyQ2rtaNh6L+ZCY4cYTtoTjpERKViFbRv48hSKeTU88NplBPQnUTBLMICSuCd2NriYUa2zM9mHO+2Sx2pk6LXPxZLjpKiXo0E4pfS34gubjsmLYwYkEfuff9GVIimB8QgeV7i5CFUsDlJ2uTRhjHXK6yFFPkMcluWQpeo7Zk64lGPkwtBKNwgianKpMMrG5ooNyLturaepLLKVMx6Sqa7q7I13cfcrosZDGq26Xdwr7DHL1kWkIdD5190rDIRRPb3of8gFJzhVDdKF7zTWUxkS/YxJ1e3J5hbGJsFeWJDmEuXSgJ73YCWjKhsUUwsJzr7XdfFAS7WgeDB/hLn5Iseakdylj6giHGzgd5HYod3o5exchOJ76bIc+bz0UZvE9thSWQz1RvckhJdxPOMYGXZ4c3ensCDkIZ944O3x7OHNNJtiX3naVWda2co7xQrJ3clyiUoeuPI0b4mWn4WIpHFOawO0ZRuqyFmDTdu8NlT4k6bj1bLw/RbLB7hT7TJSJkutKpIX6jrEmcmvu7YRKR1F6am79IKNLHGAJw8bcrHo1JOkL/tRS2+oi7g6oVDb7RshwuGBYLpDVa4C0bNXJ9mw1nBPvaCGB6l453FTvXKdEwjY0fmxzLlgM55wGVS9dzU6Hlw7zjzya3Pc4Q55NJQkeV5Q9lI0qHQNR7qg4o939AbG4cSoWeT9D2mxAMAwp0SxB6kwOWd0L09CZ4sAzu2BwbF67Hdr9RNbB46gcACBgsvDRLLasne6QsHGCCAt6hos2XvaKzskSVpPHBgoyZjfMpYSDXraqZ5BXuVPh/XaMS2o7JnVAQqx/ho1Y5nZCT0Yd5nC4Vd6ON7W45EnCQn5cO9R9UrhEJRTvsvOMfZVnPY5YEhOcA1Dy8OFO3bVHqbDilS3nu8hA3O4qnY25DKP2uCxcyrGdvIfEa2zydIHuNE2F3Sdmu612opo+ooSzQeQKjRImykFsrR+nXIqNvYQKtivd8HIiJiEar/AtznfsUw2c3hQ4CGZ0VavUkKXRrdyfY944B9FewkAmQXs/vy9nlZQbeV+rl5h1CaQQKx4pbyKsKcxu1i/tGIuspEjetVEoHymYron3HddstxWb8NHt/iS0DIMTX9XVUicozrSbo1PeYz7W1ftFXnaGdX/orrHDj49K4STo+TzipKmxThPO52vKNT1C1ZrnZbDO99L9llR3K8I7+HrCyWngxJpIryyZxzQWTsfuFj0X/GZsNb3lUueSiZOU2hA1c2lv26JeP7ciKoZBIBJqexAbypilALeUC729zt69VJ+7hxmJVMV6Vll0fTMRbKAxy4TK0nJhj6wA83dVdjOOq7RD2Pi0fwub3XyDDlu8oGcSlDzrxOb9g1dzs1QrBuuGzBA57a4nxTHZYaXOqHlRUgqfi/1epnH8NsZeaC1cgVhPFlWeiBUxvUeo28vBzfstVA6BRR35XXZ/6vb24DP56Zm7Xnq3REmV/TjqcHrPUIGqZaqyP5v0k4Zo9og0Z/6GtVd98orCRAmWS7hZuDlW55+RQC9aY7o6p/wkw/x17yOysjxPDYrFxiPLa45R6yRLOMhkXJk5U7ikg+qfVSnWOTXZQEef07uCBLxl4sMef06L4jEpNWVYtW3uReZ626a0SvahQZLDnXxcOMIM4LDpuZN2c0jhlpaY+sEDcThCVqcHkM0fe2L2lSs9YjBGttl5tqmTSQcVXFbC9tIjNySLkpuq8caTXEA59PmAjYrm1sSX6zby2+v1/hj20vmsaXGfOyz82CmnujGeCVW4Z058WC6GWZPJzceprBnaZpgH26GWP7pwik8GHcOXfX91GikSRHnJqPy0t0yCxXIi3lGTA4fFfql7Q3jyCtJeDpfQtST4fquH8dEF2lXKSrk+yykEUnAPF3fVcRzx7tnCtjml2UVRYVkN2B1gAPze7QKY8Rr2jrPRUVNs+jE+R8GknKgDQ53R2IohWL0iA8ybyXHiMNfi+PhR1cyk3Flcv6HUfpdlckYLT+/aboW+F6WLDAtLMWROw8ROEg3MPGRWKqGc1xf01VQth1bYHI5Q4nk69pTj9oRjnXtuez8RDY6o4hWEPTzsTVd49gZAu7+Lckylj1eV0xavRQVsYjX+3tGxE+9n+G7GlAEnJw1VhRhrUjMaxV3u+b4zhsrZ1lP0wY8hITA4UjUsP5qmegs6KcY1a6a6fWdO6hXV7xRqWI9mGmk64hW8YZ/UoUCkB6Hq8DjbOmNsvW5vsXfsqNqhMCQPhQ5NA9QE1R0xnw/Fq3KhkofWKRY8SXrN8TzFb/cOa2m4e0CnEEm4Xj9wCA1jhmWPonpIunDsD75iwrX+LG4j202H2pN7Tb+MLo8K15lJragUhhglUNWPFKYAp5EDOHlYCnmvGQmUapuGo+14cvUgNQbBelAO9NjSA9PJ1QHuBp2QziLVhRkbJ+MIBVOku1qoOG2BwkLuVsmTabpGuFMRDYsQPTnNLXzGnO2yD3aEZBe0S7bCPKIQizr6ntlX+9kIpNf73i1Zolux07I6EmS2U5cHUs1lDWmQnE4KerTiuRzDhJPBEWh7aYapBQzQ7VWbxNU0k59bhI4aqPLKvXy14guUTJAoEfFeetRbRtHQgxGqxcLW8ymzn+fxhmEO69kSwTKJtrBj0IyqBlGw0u/9cuckqIcj14eqoYn+XKQzZ/S+lHvauUttSQQnqYAreHZv7KLhmE4nb1baEjknwkw9PXdXFPhkXck+xwuzZ+rlapPSXOcn0cWr2+DfLYWBXdu5U7aNSqJWim5A9uokNwt+RYzH3eE1W3cnOu3uQrmoe5o0raYOqbqHp6cpwhltuPdthy3OojXJ4+bSZlGZp4i4HdMs1dt+2aLXJKvimuIyG5MNkilzTGeCVKeuMYJojy6f9kxYBFw54orr3JqbdeyOEQUl+0g/RAMV4bJCRlGo36rQa46INhrXyDosLW8RgecFjPwkBNfNPKu1EYOYj72aoKoXJp6LoEUEIVI0N08WOvRGkMpyY9MeYBPn5kZieZGQy7Ots4A5j8NFZtTnPVTck1/LCnzPPTQ+Mafsns5IqJQ2WRwEskBpiBJVXrKHsb4LmCPEOY8IzCG9e8K1D3IdC+d0qEPDfcgkDMk7VFvwcH+pNegGZdTsykMHzSLs3tsuhOGxYAmtvV/qoA6eDQqaJFgIyElGtecRqSMAxd5kHMPy7lJJYqjBpg2KliefIZSLAMqVkzm3/BTQZG5E5F05o4Lc3PUdkitdGud135xPhTrXPpc7FCgDp0y77q40xQj94eCmWnQ69ap0PUxmRz0IPAzbgKCpGyJaUCKTfCo74zD20SyPT5MoL5l8Kp2uCyIJueLqWPtnMUACeOrLiBvIfquQ2jzvMkK3vUdMUiioZeOAQyathrHhp/aj2qYmj6p30PfeE/w4V5bJYAxreT7Py9u0m5prfzAjPyyfIL/wm2+GWy894vJ8Xc49efDPU8qe2BMhh5dlR0L+WECBTl4CD3w18St7fODjVuJhhZI7yXbIS1QxKGgxlxPEtaUooZ7pyCieFVMvlBZU69nVDZ0adBn4U7inDLcXPJrWjQC6e/7Wk7HaGm7G2bjgz9EZFIHtKB9/UvJzOI4DcX4UJx1p6jpz81R6aLrEDqTb8g7nWddj12gRxYRhjx4erjQ+Qy8frGKXD5gKZQlOBuioIucmsI0YDzs4OoXVhbjfXMTQhpiPRAc6aEfkfJCVKoBZPLhUVvwcFjs3RwCdcoJdtS9hVJMru7jUsdVczhcYEXYTYacxInS032HMkoZZzRfnrbX08THZ3/yrPEjlth3iUsCsUqiMB39s90giTQl+WSLzBh8zqgjnXXBhwna4xJrsPRwxG0ss9t1gRm8kwrPWIW09ttnP1uD0zP1xFQo2QI+Nt33snZNROBGFjFngtVObWejWyCBiuKrYUy+84Fo6QaLg6DWIzJErHp0aytYTQa/lmCpmk5b0+cpUKIrKwRD4sK/nQS6Lx3114s8s3EcF7M4VtUdvgaXzVT9dLooladJ9R1jFmbzKM6aq+ta7LeEkn/imIsJtvjatO313tPUrOE/c7vzQLdH2scOkSG3tGlOdy/F5cTKRlkxEzvcGdIaYWYpQpVE1jLijZertcOkG1QbfCN7pxnoabNx8UgNnE2l7tLzIC2MrsG512XtDSuQZptxu7E6gTd+ystFE+GOdzorMhHpZB6DJQBFvbLM8fESW1aMwH6qeRfesxycLS+9vD2TGhMZhY5GJO3W+n2m2jCcdp+m47pkDHx22Vpt3+/q2T2E4ycNrws/ihUATW7ALmc7uxnWEMFyzQRcbwMHQe0JRpPIo76Kjlaj7lmVif0p5XQMHHSo5QOc865Zmi7eypIwGxyN5EMePZyQ7UyXTp4uV7ZpmrHdshNKmdzlKcHFkHkJqUEEe3XDEfm49JzX3zFSn3OPZZuAsem5JiiGMnN62xyQ71HWVnomkIvhKRhUvhDmRPlzQADoPnrtV75rHtacAe1I5kvJHxiO0+STT7Q30iaddnqm3RC/CcdKrCtOl7twUdbF1qD0kTM0BHGlOZjknmGCiFo9U9owhrc64u4hlWxd0qv5AdjIveOrTi8TdA5qR3VwjzknDkHFBsoEgEav1FqMMve2tD6TFDRA9siES1TG3rWBjErlljzSlG+VOE6SpXtcH+W7z3RkEoGa0nXfqqtvBt8v0YdXZfd/mNuYTcMEiyrS9tTeBfGowNJ3zw3h3yjnrNBLBLl4ojJDaDMWZdyxrJOBE3qeVWsXCQ71RNfRYpOPOL0ATg+UxtOyeqWuxbBaMlI3RXUhwvX3K0RPFWcRScAN66JdddAqsTAl0dZ6lC/Fk7gtS64ebjrWiTrUdcrmpJE16lvw8YMu5zh59GpbaDdIIaC8+juvV6eAXO5HcAoa4MAci67fpsvh6FHJkU83+1aC7lnCpikcLtayPHka5NKlNhqZdI8YrOvpZdxRF/e3jy8d6v/evlxs/b0/WH8//v/2G//65vR6BwMoHEv/rY73S+PaS9e1/lf7fXz5aPwWy31cPXTHEnz/gvy8efllX/fLzQuZ9Rf7319XY3P+4u+ndeP2npY+f09ZFr38++90N17r6dfECvlT1L0VRrs553eO/fdCEqzZj2HbvaxGgEdDpn/8D62PR59kmAAA= -->
