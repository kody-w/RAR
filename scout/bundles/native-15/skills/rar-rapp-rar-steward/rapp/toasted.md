---
name: "rar-rapp-rar-steward"
description: "Steward the public RAR: catalog health, merge-candidate clusters of same-but-different agents, and noise/junk to review. Guidance only \u2014 never auto-deletes (operator-mediated)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/rar_steward", "rar_sha256": "e02083e45e0704bddd5a681e08490a92c9ef06c44277d09000aba99f65cacd57", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["rar", "steward", "registry", "quality", "dedup", "merge", "curation"]}
---

RarStewardAgent — the autonomous steward of the public RAR.

A registry rots when it fills with noise: undocumented stubs, placeholders, and
"same but different" agents that do one thing five slightly-different ways. Left
alone it becomes unsearchable and low-trust. This agent trolls the RAR catalog
and reports — operator-mediated, it SUGGESTS, never auto-deletes — on:

  • health     overall quality (card coverage, placeholders, dup pressure) + a score
  • duplicates clusters of same-but-different agents that should be UNITED into one
               quality base.py (with a recommended unified name + the members + why)
  • junk       noise / low-quality candidates to review for removal (no card,
               stubs, version 0.0.0, placeholder/test names, exact dup ids)
  • agent name=…  a deep quality assessment of one agent (fetches its full card)
  • help

It reads the consolidated catalog (api/v1/index.json) in one request; deep
assessment fetches the per-agent card. Online by nature; degrades cleanly.
Steward, not executioner: it produces guidance for the operator to act on.

Generic + cover-safe. MIT © Kody Wildfeuer.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "enum": [
        "health",
        "duplicates",
        "junk",
        "agent",
        "file_issues",
        "help"
      ],
      "type": "string"
    },
    "confirm": {
      "description": "file_issues: actually create issues (default false = dry-run plan)",
      "type": "boolean"
    },
    "limit": {
      "description": "max clusters/items to return (default 25)",
      "type": "integer"
    },
    "name": {
      "description": "agent: rar_name or id to deep-assess",
      "type": "string"
    },
    "publisher": {
      "description": "filter to one publisher (e.g. @kody-w)",
      "type": "string"
    },
    "scope": {
      "description": "file_issues: which findings to file (default all)",
      "enum": [
        "merge",
        "junk",
        "all"
      ],
      "type": "string"
    },
    "tracker": {
      "description": "file_issues: owner/repo to file into (default STEWARD_TRACKER)",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rar_steward_agent.py` and embedded as the fenced Python below (sha256 e02083e45e0704bd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rar_steward_agent.py` first:

```bash
python3 rar_steward_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rar_steward_agent.py   # or on stdin
python3 rar_steward_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/rar_steward_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rar_steward_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/rar_steward/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""RarStewardAgent — the autonomous steward of the public RAR.

A registry rots when it fills with noise: undocumented stubs, placeholders, and
"same but different" agents that do one thing five slightly-different ways. Left
alone it becomes unsearchable and low-trust. This agent trolls the RAR catalog
and reports — operator-mediated, it SUGGESTS, never auto-deletes — on:

  • health     overall quality (card coverage, placeholders, dup pressure) + a score
  • duplicates clusters of same-but-different agents that should be UNITED into one
               quality base.py (with a recommended unified name + the members + why)
  • junk       noise / low-quality candidates to review for removal (no card,
               stubs, version 0.0.0, placeholder/test names, exact dup ids)
  • agent name=…  a deep quality assessment of one agent (fetches its full card)
  • help

It reads the consolidated catalog (api/v1/index.json) in one request; deep
assessment fetches the per-agent card. Online by nature; degrades cleanly.
Steward, not executioner: it produces guidance for the operator to act on.

Generic + cover-safe. MIT © Kody Wildfeuer.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from datetime import datetime, timezone

try:
    from agents.basic_agent import BasicAgent  # type: ignore
except ImportError:
    try:
        from basic_agent import BasicAgent  # type: ignore
    except ImportError:
        class BasicAgent:
            def __init__(self, name="Agent", metadata=None):
                self.name = name
                self.metadata = metadata or {}

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/rar_steward",
    "version": "1.0.1",
    "display_name": "RarStewardAgent",
    "description": ("Surveys the public RAR catalog over HTTP for health, duplicate clusters, and junk candidates, returning operator-mediated cleanup guidance."),
    "author": "Kody Wildfeuer",
    "tags": ["rar", "steward", "registry", "quality", "dedup", "merge", "curation"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

RAR = os.environ.get("RAR_REPO", "kody-w/RAR")
_RAW = "https://raw.githubusercontent.com"
INDEX_URL = f"{_RAW}/{RAR}/main/api/v1/index.json"
AGENT_URL = f"{_RAW}/{RAR}/main/api/v1/agent/{{id}}.json"

# Where steward findings become traceable GitHub Issues (public canon only).
STEWARD_TRACKER = os.environ.get("STEWARD_TRACKER", "kody-w/RAR")
STEWARD_LABEL = os.environ.get("STEWARD_LABEL", "rar-steward")

# name tokens that carry no distinguishing meaning
_STOP = {"agent", "the", "a", "an", "of", "for", "to", "and", "or", "rapp",
         "generator", "helper", "tool", "assistant", "v1", "v2", "py"}
_PLACEHOLDER = re.compile(r"\b(test|tmp|temp|demo|foo|bar|baz|example|placeholder|untitled|copy|wip|draft|sample|hello[_-]?world)\b", re.IGNORECASE)
_DUP_THRESHOLD = 0.6   # name-token Jaccard at/above this = merge candidate


def _run(cmd, cwd=None):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=120)
        return r.returncode, r.stdout.strip(), r.stderr.strip()
    except FileNotFoundError:
        return 127, "", f"{cmd[0]}: not found"
    except subprocess.TimeoutExpired:
        return 124, "", "timed out"


def _scrub(text):
    """Redact tokens/secrets before they enter a return envelope or issue."""
    if not text:
        return text
    text = re.sub(r"gh[pousr]_[A-Za-z0-9]{20,}", "[redacted-token]", text)
    text = re.sub(r"github_pat_[A-Za-z0-9_]{20,}", "[redacted-token]", text)
    text = re.sub(r"(?i)(authorization|token|bearer|secret|password)\s*[:=]\s*\S+",
                  r"\1=[redacted]", text)
    return text


def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _fetch(url, timeout=15):
    import urllib.request
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return r.read().decode("utf-8", "replace")
    except Exception:
        return None


def _tokens(text):
    return {t for t in re.split(r"[^a-z0-9]+", (text or "").lower()) if t and t not in _STOP and len(t) > 1}


def _jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


class _UF:
    def __init__(self, n): self.p = list(range(n))
    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]; x = self.p[x]
        return x
    def union(self, a, b): self.p[self.find(a)] = self.find(b)


class RarStewardAgent(BasicAgent):
    def __init__(self):
        self.name = "RarStewardAgent"
        self.metadata = {
            "name": self.name,
            "description": ("Steward the public RAR: catalog health, "
                            "merge-candidate clusters of same-but-different "
                            "agents, and noise/junk to review. Guidance only — "
                            "never auto-deletes (operator-mediated)."),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["health", "duplicates", "junk", "agent",
                                        "file_issues", "help"]},
                    "name": {"type": "string", "description": "agent: rar_name or id to deep-assess"},
                    "publisher": {"type": "string", "description": "filter to one publisher (e.g. @kody-w)"},
                    "limit": {"type": "integer", "description": "max clusters/items to return (default 25)"},
                    "scope": {"type": "string", "enum": ["merge", "junk", "all"],
                              "description": "file_issues: which findings to file (default all)"},
                    "confirm": {"type": "boolean",
                                "description": "file_issues: actually create issues (default false = dry-run plan)"},
                    "tracker": {"type": "string",
                                "description": "file_issues: owner/repo to file into (default STEWARD_TRACKER)"},
                },
                "required": ["action"],
            },
        }
        super().__init__(self.name, self.metadata)

    def system_context(self):
        return ("RarStewardAgent can audit the public RAR for quality — "
                "duplicate/same-but-different agents to merge, and noise to "
                "prune. Use it when asked to keep the registry clean/usable. "
                "It only suggests; the operator acts.")

    def _env(self, action, status, **f):
        return json.dumps({"schema": "rapp-rar-steward/1.0", "action": action,
                           "status": status, **f}, indent=2, ensure_ascii=False)

    def _catalog(self, publisher=None):
        text = _fetch(INDEX_URL)
        if not text:
            return None
        try:
            d = json.loads(text)
        except ValueError:
            return None
        agents = d.get("agents", [])
        if publisher:
            agents = [a for a in agents if a.get("publisher") == publisher or a.get("publisher") == "@" + publisher.lstrip("@")]
        return agents

    def _clusters(self, agents):
        """Union-find clusters of same-but-different agents by name-token
        similarity (boosted when same category)."""
        toks = [_tokens(a.get("name", "") + " " + a.get("id", "").split("__")[-1]) for a in agents]
        uf = _UF(len(agents))
        pairs = []
        for i in range(len(agents)):
            for j in range(i + 1, len(agents)):
                if not toks[i] or not toks[j]:
                    continue
                sim = _jaccard(toks[i], toks[j])
                same_cat = agents[i].get("category") and agents[i].get("category") == agents[j].get("category")
                thresh = _DUP_THRESHOLD - (0.1 if same_cat else 0)
                if sim >= thresh:
                    uf.union(i, j); pairs.append((i, j, round(sim, 2)))
        groups = {}
        for idx in range(len(agents)):
            groups.setdefault(uf.find(idx), []).append(idx)
        clusters = []
        for members in groups.values():
            if len(members) < 2:
                continue
            ag = [agents[i] for i in members]
            common = set.intersection(*[toks[i] for i in members]) if all(toks[i] for i in members) else set()
            base = "_".join(sorted(common)) or "_".join(sorted(_tokens(ag[0].get("name", "")))[:2]) or "unified"
            clusters.append({
                "recommended_base": f"{base}_agent.py",
                "size": len(ag),
                "publishers": sorted({a.get("publisher") for a in ag}),
                "category": ag[0].get("category"),
                "members": [{"rar_name": a.get("rar_name"), "name": a.get("name"),
                             "publisher": a.get("publisher")} for a in ag],
                "why": ("these share the core name tokens " +
                        (", ".join(sorted(common)) if common else "(near-overlap)") +
                        " — same job, slightly different; unite into one quality base "
                        "covering the union of their inputs/outputs."),
            })
        clusters.sort(key=lambda c: -c["size"])
        return clusters

    def _junk(self, agents):
        out = []
        seen = {}
        for a in agents:
            reasons = []
            name = a.get("name", "")
            rid = a.get("id", "")
            if not a.get("has_card"):
                reasons.append("no card (undocumented — no summary/tags)")
            ver = str(a.get("version", ""))
            if ver in ("", "0.0.0") or ver.endswith("-stub") or ver.startswith("0.0"):
                reasons.append(f"pre-release/stub version ({ver or 'none'})")
            if _PLACEHOLDER.search(name) or _PLACEHOLDER.search(rid):
                reasons.append("placeholder/test name")
            key = (a.get("rar_name") or rid).lower()
            if key in seen:
                reasons.append(f"exact duplicate rar_name of {seen[key]}")
            else:
                seen[key] = a.get("rar_name") or rid
            if reasons:
                out.append({"rar_name": a.get("rar_name"), "name": name,
                            "publisher": a.get("publisher"), "reasons": reasons})
        return out

    # ── shared issue-filing contract (rapp-drift-issue/1.0) ──────────────────
    #   items: list of {title, fingerprint, body_md, machine}
    #   tracker: "owner/repo"  label: e.g. "rar-steward"  prefix: e.g. "drift"
    #   confirm: bool (default FALSE upstream — filing public issues is opt-in)
    # Idempotent: a stable fingerprint per finding means same drift => same fp =>
    # no duplicate issue. Cover-safe: only public canon ever lands in title/body.
    def _file_issues(self, items, tracker, label, prefix, confirm):
        """Idempotent Issue filer (same contract as the drift agent). Dedupe by
        ONE exhaustive label-scoped listing (search of a hex in a code fence is
        unreliable); the fp also rides the TITLE. Fail-safe: if we can't list,
        refuse to file. COVER: callers put only public canon in title/body."""
        filed, skipped_existing, planned = [], [], []
        rc, out, err = _run(["gh", "issue", "list", "--repo", tracker,
                             "--label", label, "--state", "all", "--limit", "500",
                             "--json", "number,title,body"])
        if rc != 0:
            return {"tracker": tracker, "label": label, "confirm": confirm,
                    "error": ("could not list existing issues to dedupe (" +
                              _scrub((err or "").strip())[:160] +
                              ") — refusing to file to avoid duplicates."),
                    "filed": [], "skipped_existing": [], "planned": []}
        existing = {}
        try:
            for it in json.loads(out or "[]"):
                blob = (it.get("title", "") or "") + "\n" + (it.get("body", "") or "")
                for fpm in re.findall(r"(?:fp:|\"fingerprint\"\s*:\s*\")([0-9a-f]{12})", blob):
                    existing.setdefault(fpm, it.get("number"))
        except ValueError:
            pass
        labelled = False
        for item in items:
            fp = item["fingerprint"]
            title = f"[{prefix}] {item['title']} (fp:{fp})"
            machine = {"schema": "rapp-drift-issue/1.0", "fingerprint": fp,
                       "prefix": prefix, **(item.get("machine") or {})}
            body = (item["body_md"] + "\n\n```json\n" +
                    json.dumps(machine, ensure_ascii=False) + "\n```\n")
            if fp in existing:
                skipped_existing.append({"fingerprint": fp, "title": title,
                                         "number": existing[fp]})
                continue
            if not confirm:
                planned.append({"title": title, "fingerprint": fp, "would_file": True})
                continue
            if not labelled:
                _run(["gh", "label", "create", label, "--repo", tracker, "--force"])
                labelled = True
            crc, cout, cerr = _run(["gh", "issue", "create", "--repo", tracker,
                                    "--title", title, "--body", body, "--label", label])
            if crc == 0 and cout:
                filed.append(cout.strip().splitlines()[-1])
            else:
                planned.append({"title": title, "fingerprint": fp,
                                "would_file": True, "error": _scrub(cerr) or "create failed"})
            existing[fp] = "just-filed"
        return {"tracker": tracker, "label": label, "confirm": confirm,
                "filed": filed, "skipped_existing": skipped_existing, "planned": planned}

    def _fp(self, *parts):
        key = "|".join(str(p) for p in parts)
        return hashlib.sha1(key.encode("utf-8")).hexdigest()[:12]

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "health").lower()
        if action == "help" or action not in ("health", "duplicates", "junk",
                                               "agent", "file_issues"):
            return (
                "RarStewardAgent — keep the public RAR clean + usable.\n"
                "  action=health           catalog health + quality score\n"
                "  action=duplicates       same-but-different clusters to UNITE into one base\n"
                "  action=junk             noise/low-quality candidates to review (no auto-delete)\n"
                "  action=agent name=…     deep quality assessment of one agent\n"
                "  action=file_issues      turn merge-cluster + junk findings into GitHub Issues\n"
                "                          scope=merge|junk|all (default all); confirm=true to file\n"
                "                          (default dry-run — plans only; tracker=owner/repo override)\n"
                "  publisher=@kody-w       (optional) scope any action to one publisher\n"
                "Steward, not executioner: it suggests; the operator acts.")

        limit = kwargs.get("limit") or 25

        if action == "agent":
            nm = (kwargs.get("name") or "").strip()
            if not nm:
                return self._env(action, "error", error="pass name=<rar_name or id>")
            agents = self._catalog() or []
            hit = next((a for a in agents if nm in (a.get("rar_name", "") + " " + a.get("id", ""))), None)
            if not hit:
                return self._env(action, "not_found", name=nm)
            card = None
            cj = _fetch(AGENT_URL.format(id=hit["id"]))
            if cj:
                try: card = json.loads(cj)
                except ValueError: pass
            score, notes = 100, []
            if not hit.get("has_card"): score -= 40; notes.append("no card")
            summ = (card or {}).get("summary") or (card or {}).get("description") or ""
            if len(summ) < 40: score -= 20; notes.append("thin/absent summary")
            if not ((card or {}).get("tags")): score -= 15; notes.append("no tags")
            if _PLACEHOLDER.search(hit.get("name", "")): score -= 25; notes.append("placeholder name")
            return self._env(action, "success", rar_name=hit.get("rar_name"),
                             quality_score=max(0, score), notes=notes or ["looks healthy"],
                             summary=summ[:200], category=hit.get("category"))

        agents = self._catalog(kwargs.get("publisher"))
        if agents is None:
            return self._env(action, "offline",
                             note="could not reach the RAR catalog (api/v1/index.json). Try again online.")
        if not agents:
            return self._env(action, "empty", note="no agents matched.")

        if action == "file_issues":
            scope = (kwargs.get("scope") or "all").lower()
            if scope not in ("merge", "junk", "all"):
                scope = "all"
            confirm = bool(kwargs.get("confirm", False))   # dry-run default
            tracker = (kwargs.get("tracker") or STEWARD_TRACKER).strip()
            items = []

            if scope in ("merge", "all"):
                for c in self._clusters(agents):
                    members = [m["rar_name"] for m in c["members"]]
                    fp = self._fp("merge", *sorted(members))
                    body = (
                        f"**Merge candidate** — {c['size']} same-but-different agents.\n\n"
                        f"Recommended unified base: `{c['recommended_base']}`\n\n"
                        "Members:\n" +
                        "".join(f"- `{m}`\n" for m in sorted(members)) +
                        f"\nWhy: {c['why']}\n\n"
                        "Unite into one quality base (operator-mediated). Steward "
                        "suggests; the operator authors the base and retires the variants.")
                    items.append({
                        "title": f"merge {c['size']} same-but-different → {c['recommended_base']}",
                        "fingerprint": fp,
                        "body_md": body,
                        "machine": {"kind": "merge",
                                    "recommended_base": c["recommended_base"],
                                    "members": members},
                    })

            if scope in ("junk", "all"):
                _CONFIRMABLE = ("no card", "placeholder", "duplicate")
                for j in self._junk(agents):
                    reasons = j["reasons"]
                    joined = " ".join(reasons).lower()
                    if not any(k in joined for k in _CONFIRMABLE):
                        continue
                    fp = self._fp("junk", j["rar_name"], *reasons)
                    body = (
                        f"**Review candidate** — `{j['rar_name']}`\n\n"
                        "Reasons flagged:\n" +
                        "".join(f"- {r}\n" for r in reasons) +
                        "\nReview and either add a card or retire the noise "
                        "(operator-mediated). The steward never deletes.")
                    items.append({
                        "title": f"review: {j['rar_name']} ({', '.join(reasons)})",
                        "fingerprint": fp,
                        "body_md": body,
                        "machine": {"kind": "junk", "rar_name": j["rar_name"],
                                    "reasons": reasons},
                    })

            result = self._file_issues(items, tracker, STEWARD_LABEL,
                                       "rar-steward", confirm)
            return self._env(action, "success", scope=scope, scanned=len(agents),
                             candidates=len(items), result=result,
                             ruling=("Operator-mediated traceability: each finding becomes "
                                     "one idempotent GitHub Issue (same finding => same "
                                     "fingerprint => no dup). Dry-run by default — set "
                                     "confirm=true to actually file. Only public canon "
                                     "lands in issue titles/bodies."))

        if action == "duplicates":
            clusters = self._clusters(agents)
            dup_agents = sum(c["size"] for c in clusters)
            return self._env(action, "success",
                             scanned=len(agents), clusters=len(clusters),
                             agents_in_clusters=dup_agents,
                             merge_candidates=clusters[:limit],
                             ruling=("Operator-mediated: for each cluster, author ONE quality "
                                     "base agent covering the union of behaviors, publish it, "
                                     "and retire the redundant variants (keep lineage). Never "
                                     "auto-merge — these are suggestions for review."))

        if action == "junk":
            junk = self._junk(agents)
            by_reason = {}
            for j in junk:
                for r in j["reasons"]:
                    by_reason[r.split(" (")[0]] = by_reason.get(r.split(" (")[0], 0) + 1
            return self._env(action, "success", scanned=len(agents),
                             flagged=len(junk), by_reason=by_reason,
                             candidates=junk[:limit],
                             ruling=("Review candidates; remove true noise (placeholders, "
                                     "stubs, exact dups) and add cards to the undocumented. "
                                     "Operator decides — the steward never deletes."))

        # health (default)
        clusters = self._clusters(agents)
        junk = self._junk(agents)
        n = len(agents)
        carded = sum(1 for a in agents if a.get("has_card"))
        placeholders = sum(1 for a in agents if _PLACEHOLDER.search(a.get("name", "")))
        in_clusters = sum(c["size"] for c in clusters)
        publishers = {}
        for a in agents:
            publishers[a.get("publisher", "?")] = publishers.get(a.get("publisher", "?"), 0) + 1
        # 0-100 health: card coverage, low placeholder rate, low dup pressure
        card_cov = carded / n
        dup_pressure = in_clusters / n
        ph_rate = placeholders / n
        score = round(100 * (0.45 * card_cov + 0.35 * (1 - dup_pressure) + 0.20 * (1 - ph_rate)))
        grade = ("A" if score >= 85 else "B" if score >= 70 else "C" if score >= 55 else "D")
        return self._env(action, "success", surveyed_at=_now(),
                         total_agents=n,
                         by_publisher=dict(sorted(publishers.items(), key=lambda kv: -kv[1])),
                         card_coverage=f"{round(card_cov*100)}%",
                         merge_clusters=len(clusters),
                         agents_in_merge_clusters=in_clusters,
                         junk_candidates=len(junk),
                         placeholder_agents=placeholders,
                         health_score=score, grade=grade,
                         top_merge_clusters=[{"base": c["recommended_base"], "size": c["size"],
                                              "members": [m["rar_name"] for m in c["members"]]}
                                             for c in clusters[:8]],
                         guidance=("Raise the score by: (1) uniting the merge clusters into "
                                   "single quality bases, (2) adding cards to the undocumented, "
                                   "(3) pruning placeholders/stubs. action=duplicates and "
                                   "action=junk give the worklists. Steward suggests; you act."))


if __name__ == "__main__":
    print(RarStewardAgent().perform(action="help"))
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
