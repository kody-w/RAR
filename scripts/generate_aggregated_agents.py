#!/usr/bin/env python3
"""Convert aggregated third-party catalog entries into native RAR agents.

The thesis
----------
A bare skill entry in someone's library is a name, a blurb and a download.
An ``agent.py`` in RAR is a versioned, hashed, manifest-bearing, contract-tested,
provenance-carrying artifact with a public feedback thread and a review record.
Same content, better container.

So RAR generates the container. For every entry in an aggregated source it emits
a real agent file that lives natively in the registry — earning a content hash,
a receipt, a Discussion thread and the seven-channel feedback surface — and that
file points back at the upstream entry as the content authority.

The upstream library is improved by this without lifting a finger: its entries
gain structure, versioning, discoverability and public review they never had,
and every one of them links home.

Version locking — the part that matters
---------------------------------------
The generated manifest carries RAR's container version while
``source.upstream_version`` records the upstream value verbatim. If upstream
metadata changes without a version bump, RAR advances the existing container's
patch version so published bytes remain immutable. ``source.content_digest``
fingerprints the upstream record, and ``--check`` turns any drift into a build
failure rather than silent rot.

What is NOT copied
------------------
The upstream skill body, prompt, bundle and source files are never copied here.
``perform()`` says so first and gives the link, then general steps for that kind
of work — a pointer, not a reproduction. That keeps this on the footing of a catalog entry rather than a
redistribution, which is the only stance that is safe when a source's licence
differs from RAR's or, as with the first source, cannot even be read.

Usage
-----
    python scripts/generate_aggregated_agents.py                 # write files
    python scripts/generate_aggregated_agents.py --only cat-agent-skills
    python scripts/generate_aggregated_agents.py --limit 3       # sample first
    python scripts/generate_aggregated_agents.py --check         # CI drift gate
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import importlib.util
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
AGG_FILE = REPO_ROOT / "state" / "aggregated.json"
AGENTS_DIR = REPO_ROOT / "agents"
REGISTRY_FILE = REPO_ROOT / "registry.json"

# The toaster. Aggregated entries are not shells: the engine infers the shape of
# each upstream capability from the metadata we hold and generates RAR's own
# method for that shape. Same rules-as-data analysis the curator engine uses for
# reviews — deterministic, so regeneration is byte-stable.
_TOASTER_PATH = AGENTS_DIR / "@kody-w" / "skill_toaster_agent.py"
_spec_mod = importlib.util.module_from_spec(
    importlib.util.spec_from_file_location("_skill_toaster", _TOASTER_PATH)
)
importlib.util.spec_from_file_location("_skill_toaster", _TOASTER_PATH).loader.exec_module(_spec_mod)
toast_skill = _spec_mod.toast_skill

# RAR's own category vocabulary. Upstream tags are mapped in, and anything
# unrecognised lands in "general" rather than inventing a category — the
# registry's category list is a fixed vocabulary, not a free-text field.
CATEGORY_HINTS = [
    ("devtools", {"scripts", "python", "code", "developer", "runtime", "diagnostics", "cli"}),
    ("productivity", {"documents", "presentations", "powerpoint", "word", "excel", "notes", "email"}),
    ("pipeline", {"data", "etl", "transform", "convert", "export", "import"}),
    ("integrations", {"mcp", "connector", "api", "integration", "teams", "sharepoint"}),
    ("analysis", {"analysis", "research", "assessment", "report", "insights", "chart"}),
    ("creative", {"design", "image", "video", "brand", "creative", "visual"}),
]
INDUSTRY_FIELDS = (
    "process_tags",
    "process_roots",
    "recipe_type",
    "difficulty",
    "mutates_data",
    "deprecated",
    "verification_status",
    "last_verified_on",
    "plugin",
    "uses_skills",
    "recipe_category",
    "upstream_path",
)


def slug_to_class(slug: str) -> str:
    """agent_harness_explorer -> AgentHarnessExplorer (a legal Python name)."""
    parts = [p for p in re.split(r"[^a-zA-Z0-9]+", slug) if p]
    name = "".join(p[:1].upper() + p[1:] for p in parts)
    if not name or not name[0].isalpha():
        name = "Agent" + name
    return name


def pick_category(item: dict) -> str:
    tags = {str(t).lower() for t in item.get("tags", [])}
    for category, hints in CATEGORY_HINTS:
        if tags & hints:
            return category
    return "general"


def content_digest(item: dict) -> str:
    """Fingerprint of the upstream record. Any upstream change moves this, which
    is what makes drift detectable rather than invisible."""
    basis = {
        k: item.get(k) for k in
        ("source_slug", "name", "description", "version", "tags",
         "platforms", "author", "kind", "url")
    }
    for key in INDUSTRY_FIELDS:
        if key in item:
            basis[key] = item.get(key)
    if isinstance(item.get("recipe"), dict):
        basis["recipe"] = item["recipe"]  # a carried body is part of the record
    canon = json.dumps(basis, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()[:16]


def quality_tier(item: dict) -> str:
    if "verification_status" not in item:
        return "frontier"
    return (
        "verified"
        if item.get("verification_status") == "verified"
        else "community"
    )


def py_lit(value) -> str:
    """Deterministic PYTHON literal — stable across runs, so an unchanged
    source produces a byte-identical file and no spurious diff.

    json.dumps is not sufficient: it emits `true`/`false`/`null`, which parse
    as bare identifiers in Python. That survives ast.parse (they are legal
    names) but fails ast.literal_eval — which is exactly how build_registry.py
    reads the manifest — and NameErrors at runtime. repr() gives Python's own
    literal forms; sort_keys is preserved for dicts via a manual walk so the
    output stays byte-stable.
    """
    if isinstance(value, bool) or value is None:
        return repr(value)
    if isinstance(value, (int, float, str)):
        return repr(value)
    if isinstance(value, (list, tuple)):
        return "[" + ", ".join(py_lit(v) for v in value) + "]"
    if isinstance(value, dict):
        return "{" + ", ".join(f"{py_lit(k)}: {py_lit(v)}"
                               for k, v in sorted(value.items())) + "}"
    return repr(value)


CLASS_TEMPLATE = '''try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


# The toasted capability, generated by @kody-w/skill_toaster_agent. A licensed
# recipe entry carries the upstream recipe verbatim (with attribution) in
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
_SPEC = __SPEC__


class __CLS__(BasicAgent):
    """__VERB__ agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = __CLSLIT__
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": __PROPS__,
                "required": ["operation"],
            },
        }
        super().__init__(self.name, self.metadata)

    # ── helpers ─────────────────────────────────────────────────────────

    def _subject(self, kwargs):
        for key in ("subject", "input", "target", "topic"):
            value = str(kwargs.get(key) or "").strip()
            if value:
                return value
        return ""

    def _header(self, subject):
        label = subject or f"<no {_SPEC['subject_label']} supplied>"
        return f"{_SPEC['verb']}: {label}"

    def _context(self, kwargs):
        extras = []
        for key in _SPEC["params"]:
            if key == "subject":
                continue
            value = str(kwargs.get(key) or "").strip()
            if value:
                extras.append(f"{key}: {value}")
        return extras

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

    def _plan(self, subject, kwargs):
        lines = [self._header(subject)]
        extras = self._context(kwargs)
        if extras:
            lines += ["", "Context:"] + [f"  {e}" for e in extras]
        lines += ["", "Procedure:"]
        lines += [f"  {i}. {step}" for i, step in enumerate(_SPEC["steps"], 1)]
        if not subject:
            lines += [
                "",
                f"Pass subject=\\u0022...\\u0022 to bind this procedure to a "
                f"specific {_SPEC['subject_label']}.",
            ]
        return lines

    def _checklist(self):
        return ["Acceptance checks:"] + [f"  [ ] {c}" for c in _SPEC["checks"]]

    def _provenance(self):
        src = __manifest__["source"]
        lines = [
            f"{__manifest__['display_name']} (v{__manifest__['version']})",
            "",
            __manifest__["description"],
            "",
            f"Capability shape: {_SPEC['archetype']} "
            f"(confidence {_SPEC['confidence']})",
        ]
        platforms = __manifest__.get("platforms") or []
        if platforms:
            lines.append("Runs on:          " + ", ".join(platforms))
        lines += [
            "",
            f"Indexed from:     {src['source_name']}",
            f"Upstream entry:   {src['upstream_url']}",
            f"Upstream author:  {__manifest__['author']}",
            "",
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
        ]
        return lines

    # ── recipe entries: the upstream recipe, verbatim, deterministic ─────

    def _recipe_context(self, kwargs):
        extras = []
        subject = self._subject(kwargs)
        if subject:
            extras.append(f"subject: {subject}")
        for key in _SPEC["params"]:
            value = str(kwargs.get(key) or "").strip()
            if value:
                extras.append(f"{key}: {value}")
        return extras

    def _recipe_prompt(self, kwargs):
        r = _SPEC["recipe"]
        lines = [r["prompt"]]
        extras = self._recipe_context(kwargs)
        if extras:
            lines += ["", "Context supplied by the caller:"] + [f"- {e}" for e in extras]
        return lines

    def _recipe_attribution(self):
        src = __manifest__["source"]
        r = _SPEC["recipe"]
        who = ", ".join(r.get("authors") or []) or __manifest__["author"]
        return [
            f"Recipe: {__manifest__['display_name']} — by {who}, {src['source_name']} "
            f"({src['license']}). Source: {src['upstream_url']}",
        ]

    def _perform_recipe(self, op, kwargs):
        r = _SPEC["recipe"]
        ref = _SPEC.get("refinement") or {}
        if op == "prompt":
            return "\\n".join(self._recipe_prompt(kwargs) + [""] + self._recipe_attribution())
        if op == "plan":
            lines = [f"Steps for {__manifest__['display_name']} on {r['platform']}:"]
            lines += [f"  {i}. {s}" for i, s in enumerate(r["steps"], 1)]
            return "\\n".join(lines + [""] + self._recipe_attribution())
        if op == "checklist":
            lines = ["Before you run it:"] + [f"  [ ] {p}" for p in r["prerequisites"]]
            if r.get("expected_output"):
                lines += ["", "Done when:", f"  [ ] {r['expected_output']}"]
            return "\\n".join(lines + [""] + self._recipe_attribution())
        if op == "describe":
            lines = self._provenance()
            if ref.get("when_to_use"):
                lines += ["", f"When to use: {ref['when_to_use']}"]
            if ref.get("example_request"):
                lines += [f"Ask for it like: {ref['example_request']}"]
            if ref.get("inputs"):
                lines += ["", "It will ask you for:"] + [f"  - {i['name']}: {i['description']}" for i in ref["inputs"]]
            if r.get("business_value"):
                lines += ["", f"Why it matters: {r['business_value']}"]
            return "\\n".join(lines)
        if op == "run":
            lines = [f"{__manifest__['display_name']} — run on {r['platform']}", ""]
            if r.get("what_it_does"):
                lines += [r["what_it_does"], ""]
            lines += [f"Prompt (paste into {r['platform']}):", ""] + self._recipe_prompt(kwargs) + [""]
            lines += ["Procedure:"] + [f"  {i}. {s}" for i, s in enumerate(r["steps"], 1)] + [""]
            lines += ["Acceptance checks:"] + [f"  [ ] {c}" for c in _SPEC["checks"]] + [""]
            lines += [f"Deliverable: {_SPEC['deliverable']}", ""]
            if r.get("tenant_caveat"):
                lines += [f"Verified upstream: {r['tenant_caveat']}", ""]
            return "\\n".join(lines + self._recipe_attribution())
        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )

    # ── entry point ─────────────────────────────────────────────────────

    def perform(self, **kwargs):
        """Run the toasted capability. Always returns a string."""
        op = str(kwargs.get("operation") or "run").strip().lower()
        subject = self._subject(kwargs)

        if _SPEC.get("recipe"):
            return self._perform_recipe(op, kwargs)

        if op == "describe":
            return "\\n".join(self._provenance())

        if op == "checklist":
            return "\\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
            lines += [""] + self._checklist()
            lines += ["", f"Deliverable: {_SPEC['deliverable']}"]
            lines += ["", f"Source: {__manifest__['source']['upstream_url']}"]
            return "\\n".join(lines)

        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )


if __name__ == "__main__":
    print(__CLS__().perform(operation="run"))
'''


# ── container versioning ────────────────────────────────────────────────────
#
# Two versions live in every aggregated agent and they are not the same thing.
#
#   source.upstream_version — the upstream entry's own version, recorded verbatim.
#   version                 — THIS container's version, which RAR publishes.
#
# They have to be separate because the registry enforces content immutability:
# a given name+version must always hash to the same bytes (build_registry.py,
# check_version_immutability). Callers depend on that the way they depend on an
# npm tarball never changing under a published version.
#
# So when the toaster itself changes — new archetype, reworded procedure — every
# generated agent's content changes, and republishing that under the old version
# would break the immutability promise. Bumping TOAST_GENERATION offsets the
# container's MAJOR version instead, which is also semantically honest: the
# callable interface changed, and that is what a major bump means.
#
# Offsetting the major (rather than the patch) keeps this collision-free as
# upstream evolves: upstream 1.0.0 → container 2.0.0, upstream 1.1.0 → 2.1.0.
# A future generation 2 moves the whole set to 3.x. Monotonic, never colliding.
#
#   1 — toasted: agents gained real operations, parameters and procedures,
#       replacing the original link-only container.
#   2 — recipes carried: licensed entries run the upstream recipe verbatim
#       (prompt, prerequisites, steps, expected output) with attribution, and
#       model refinements from the local Brainstem are rendered when cached.
TOAST_GENERATION = 2


def container_version(upstream_version: str) -> str:
    """RAR's own version for the container holding an upstream capability."""
    major, minor, patch = (int(x) for x in upstream_version.split("."))
    return f"{major + TOAST_GENERATION}.{minor}.{patch}"


def normalized_upstream_version(item: dict) -> str:
    version = item.get("version") or "0.1.0"
    return version if re.fullmatch(r"\d+\.\d+\.\d+", version) else "0.1.0"


def generated_manifest(source: str) -> dict | None:
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return None
    manifests = []
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        if not any(
            isinstance(target, ast.Name)
            and target.id == "__manifest__"
            for target in node.targets
        ):
            continue
        try:
            manifest = ast.literal_eval(node.value)
        except (TypeError, ValueError):
            return None
        if not isinstance(manifest, dict):
            return None
        manifests.append(manifest)
    return manifests[0] if len(manifests) == 1 else None


def generated_version(source: str) -> str | None:
    manifest = generated_manifest(source)
    version = manifest.get("version") if manifest else None
    return (
        version
        if isinstance(version, str)
        and re.fullmatch(r"\d+\.\d+\.\d+", version)
        else None
    )


def doc_fragment(value: object) -> str:
    text = str(value)
    if '"""' not in text:
        return text
    return text.replace("\\", "\\\\").replace('"', '\\"')


def latest_container_version(*versions: str | None) -> str | None:
    valid = [
        version
        for version in versions
        if isinstance(version, str)
        and re.fullmatch(r"\d+\.\d+\.\d+", version)
    ]
    return max(
        valid,
        key=lambda version: tuple(
            int(value) for value in version.split(".")
        ),
    ) if valid else None


def published_versions() -> dict[str, str]:
    if not REGISTRY_FILE.exists():
        return {}
    try:
        registry = json.loads(REGISTRY_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}
    return {
        agent["name"]: agent["version"]
        for agent in registry.get("agents", [])
        if isinstance(agent, dict)
        and isinstance(agent.get("name"), str)
        and isinstance(agent.get("version"), str)
        and re.fullmatch(r"\d+\.\d+\.\d+", agent["version"])
    }


def choose_container_version(
    upstream_version: str,
    existing_version: str | None,
    existing_matches: bool,
) -> str:
    default = container_version(upstream_version)
    if not existing_version:
        return default
    if existing_matches:
        return existing_version
    default_key = tuple(int(value) for value in default.split("."))
    existing_key = tuple(int(value) for value in existing_version.split("."))
    if default_key > existing_key:
        return default
    major, minor, patch = existing_key
    return f"{major}.{minor}.{patch + 1}"


def render_removed(manifest: dict, version: str) -> str:
    name = str(manifest["name"])
    slug = name.split("/", 1)[1]
    cls = slug_to_class(slug)
    display = str(manifest.get("display_name") or cls)
    source = dict(manifest.get("source") or {})
    source["upstream_removed"] = True
    tags = list(dict.fromkeys([
        *[str(tag) for tag in manifest.get("tags") or []],
        "deprecated",
        "upstream_removed",
    ]))
    removed_manifest = {
        **manifest,
        "version": version,
        "tags": tags,
        "quality_tier": "community",
        "deprecated": True,
        "source": source,
    }
    upstream_url = str(source.get("upstream_url") or "")
    return f'''"""{doc_fragment(display)} — deprecated upstream pointer.

The upstream catalog no longer lists this entry. RAR preserves the published
path under Constitution Article XXIII, marks it deprecated, and refuses to
pretend the former upstream behavior is still available.
"""

__manifest__ = {py_lit(removed_manifest)}


try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


class {cls}(BasicAgent):
    """Deprecated pointer retained to preserve the permanent public URL."""

    def __init__(self):
        self.name = {py_lit(cls)}
        self.metadata = {{
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {{
                "type": "object",
                "properties": {{
                    "operation": {{
                        "type": "string",
                        "enum": ["status", "describe"],
                    }},
                }},
            }},
        }}
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs):
        operation = str(kwargs.get("operation") or "status").strip().lower()
        if operation not in {{"status", "describe"}}:
            return "Error: this deprecated entry supports status or describe only."
        return (
            f"{{__manifest__['display_name']}} is deprecated because its "
            "upstream catalog entry is no longer present. RAR preserved this "
            "path instead of deleting it. Last upstream URL: "
            + {py_lit(upstream_url)}
        )


if __name__ == "__main__":
    print({cls}().perform())
'''


def render(
    item: dict,
    source: dict,
    *,
    version_override: str | None = None,
) -> str:
    slug = item["ref"].split("/", 1)[1]
    cls = slug_to_class(slug)
    display = item["name"]
    desc = item["description"] or f"{display} — aggregated from {source['display_name']}."
    upstream_version = normalized_upstream_version(item)
    version = version_override or container_version(upstream_version)
    author = item.get("author") or source.get("display_name", "Unknown")
    tags = [re.sub(r"[^a-z0-9_]+", "_", str(t).lower()) for t in item.get("tags", [])][:8]
    tags = [t for t in tags if t] or ["aggregated"]
    platforms = item.get("platforms", [])
    digest = content_digest(item)
    spec = toast_skill(item)
    archetype = spec["archetype"]
    recipe = spec.get("recipe") or {}
    refinement = spec.get("refinement") or {}
    if refinement.get("description"):
        desc = refinement["description"]
    if not recipe:
        # The sentence an AI picks a skill by. It must not promise what this file can't do.
        desc = f'Points to "{display}" in "{source["display_name"]}" and doesn\'t do it itself: {desc}'
    if recipe:
        method_para = (
            "This entry carries the upstream recipe itself, under its licence and with\n"
            "attribution: the prompt verbatim, the prerequisites, the step-by-step and\n"
            "the expected output. Toasting made it deterministic — the same call returns\n"
            "the same recipe every time — and callable from any Brainstem. The upstream\n"
            "library remains the authority for the recipe and links home for the source."
        )
    else:
        method_para = (
            "This file doesn't do the job. It points to the real one, and says so first in\n"
            "every answer. Nothing from upstream is reproduced here: the steps it adds are\n"
            f"general ones for this shape of work ({archetype}), made from the metadata we index."
        )
    tier = quality_tier(item)
    industry_context = {
        key: item.get(key)
        for key in INDUSTRY_FIELDS
        if key in item
    }
    tier_literal = py_lit(tier) if industry_context else '"frontier"'
    industry_manifest = (
        f'    "industry_context": {py_lit(industry_context)},\n'
        if industry_context
        else ""
    )
    source_details = {
        key: source.get(key)
        for key in (
            "repository_url",
            "taxonomy_url",
            "license_url",
            "license_note",
        )
        if industry_context and source.get(key)
    }
    source_details_manifest = (
        f'        "details": {py_lit(source_details)},\n'
        if source_details
        else ""
    )

    header = f'''"""
{doc_fragment(display)} — {doc_fragment(desc)}

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

{method_para}

  Source library : {doc_fragment(source['display_name'])} ({doc_fragment(source.get('publisher') or 'independent')})
  Upstream entry : {doc_fragment(item['url'])}
  Upstream author: {doc_fragment(author)}
  Upstream version: {upstream_version}
  Licence        : {doc_fragment(source.get('license', 'unverified'))}{'' if source.get('license_verified') else ' (unverified — indexed, never republished)'}

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {{
    "schema": "rapp-agent/1.0",
    "name": {py_lit(item['ref'])},
    "version": {py_lit(version)},
    "display_name": {py_lit(display)},
    "description": {py_lit(desc)},
    "author": {py_lit(author)},
    "tags": {py_lit(tags)},
    "category": {py_lit(pick_category(item))},
    "quality_tier": {tier_literal},
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {{
        "aggregated": True,
        "source_id": {py_lit(source['id'])},
        "source_name": {py_lit(source['display_name'])},
        "source_url": {py_lit(source.get('home_url', ''))},
        "upstream_slug": {py_lit(item['source_slug'])},
        "upstream_url": {py_lit(item['url'])},
        "upstream_version": {py_lit(upstream_version)},
        "license": {py_lit(source.get('license', 'unverified'))},
        "license_verified": {py_lit(bool(source.get('license_verified')))},
{source_details_manifest}\
        "content_digest": {py_lit(digest)},
    }},
{industry_manifest}\
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": {py_lit(platforms)},
}}
'''

    props = {
        "operation": {
            "type": "string",
            "description": "What to do: " + ", ".join(spec["operations"]) + ".",
            "enum": spec["operations"],
        },
    }
    for key, description in spec["params"].items():
        props[key] = {"type": "string", "description": description}

    body = CLASS_TEMPLATE
    body = body.replace("__SPEC__", py_lit(spec))
    body = body.replace("__PROPS__", py_lit(props))
    body = body.replace("__CLSLIT__", py_lit(cls))
    body = body.replace("__VERB__", spec["verb"])
    body = body.replace("__CLS__", cls)
    return header + "\n\n" + body


# Every committed agent carries the RAPP ticket (tools/stamp_ticket.py). The generator
# owns these files, so it reads them without the ticket and writes them with it: a
# regenerated agent is then byte-identical to the committed one, and nothing downstream
# (receipts, the registry, the drift gate) ever sees an unstamped copy.
sys.path.insert(0, str(REPO_ROOT))
from tools.stamp_ticket import stamp_source, strip_ticket  # noqa: E402


def _ticket_identity(dest: Path) -> dict:
    # The ticket depends only on the agent's own namespace and file name, never on where
    # the agents folder sits (tests point AGENTS_DIR at a temporary one).
    return {"name": f"{dest.parent.name}/{dest.name[:-len('_agent.py')]}",
            "_file": f"agents/{dest.parent.name}/{dest.name}"}


def read_generated(dest: Path) -> str:
    raw = dest.read_bytes()
    return strip_ticket(raw, _ticket_identity(dest)).decode("utf-8")


def write_generated(dest: Path, body: str) -> None:
    dest.write_bytes(stamp_source(body.encode("utf-8"), _ticket_identity(dest)))


def load() -> tuple[dict, list[dict]] | None:
    if not AGG_FILE.exists():
        print("[gen-agents] state/aggregated.json missing; run crawl_sources.py first.",
              file=sys.stderr)
        return None
    data = json.loads(AGG_FILE.read_text(encoding="utf-8"))
    sources = {s["id"]: s for s in data.get("sources", [])}
    return sources, data.get("items", [])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--only", help="restrict to one source id")
    ap.add_argument("--limit", type=int, help="generate at most N (sampling)")
    ap.add_argument("--check", action="store_true",
                    help="verify no generated agent has drifted; write nothing")
    args = ap.parse_args()

    loaded = load()
    if loaded is None:
        return 1
    sources, items = loaded
    all_items = list(items)
    if args.only:
        items = [i for i in items if i["source_id"] == args.only]
    if args.limit:
        items = items[: args.limit]
    if not items and args.limit:
        print("[gen-agents] no items matched.", file=sys.stderr)
        return 0

    written, unchanged, drifted = 0, 0, []
    registry_versions = published_versions()
    for item in items:
        source = sources.get(item["source_id"])
        if not source:
            continue
        ns, slug = item["ref"].split("/", 1)
        dest = AGENTS_DIR / ns / f"{slug}_agent.py"
        existing = (
            read_generated(dest)
            if dest.exists()
            else None
        )
        file_version = generated_version(existing) if existing else None
        existing_version = latest_container_version(
            file_version,
            registry_versions.get(item["ref"]),
        )
        existing_matches = bool(
            existing
            and file_version == existing_version
            and render(
                item,
                source,
                version_override=existing_version,
            ) == existing
        )
        version = choose_container_version(
            normalized_upstream_version(item),
            existing_version,
            existing_matches,
        )
        body = render(item, source, version_override=version)

        if existing == body:
            unchanged += 1
            continue
        if args.check:
            drifted.append(item["ref"])
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        write_generated(dest, body)
        written += 1

    if not args.limit:
        expected_items = items if args.only else all_items
        expected_paths = {
            AGENTS_DIR
            / item["ref"].split("/", 1)[0]
            / f"{item['ref'].split('/', 1)[1]}_agent.py"
            for item in expected_items
        }
        for dest in sorted(AGENTS_DIR.glob("@*/*_agent.py")):
            if dest in expected_paths:
                continue
            existing = read_generated(dest)
            manifest = generated_manifest(existing)
            manifest_source = (
                manifest.get("source")
                if isinstance(manifest, dict)
                else None
            )
            if (
                not isinstance(manifest_source, dict)
                or manifest_source.get("aggregated") is not True
            ):
                continue
            source_id = manifest_source.get("source_id")
            if args.only and source_id != args.only:
                continue
            identity = str(manifest.get("name") or dest.stem)
            file_version = generated_version(existing)
            existing_version = latest_container_version(
                file_version,
                registry_versions.get(identity),
            )
            if existing_version is None:
                drifted.append(identity)
                continue
            expected_removed = render_removed(
                manifest,
                existing_version,
            )
            if existing == expected_removed:
                unchanged += 1
                continue
            major, minor, patch = (
                int(value)
                for value in existing_version.split(".")
            )
            body = render_removed(
                manifest,
                f"{major}.{minor}.{patch + 1}",
            )
            if args.check:
                drifted.append(identity)
                continue
            write_generated(dest, body)
            written += 1

    if args.check:
        if drifted:
            print(f"[gen-agents] DRIFT: {len(drifted)} aggregated agent(s) no longer "
                  f"match their source. Re-run without --check.", file=sys.stderr)
            for ref in drifted[:10]:
                print(f"  - {ref}", file=sys.stderr)
            return 1
        print(f"[gen-agents] no drift; {unchanged} aggregated agent(s) match source.")
        return 0

    print(f"[gen-agents] wrote {written}, unchanged {unchanged}.")
    if written:
        # Changed agent bytes need lifecycle evidence or build-registry.yml
        # rejects the push. This is the maintainer bulk path for exactly this
        # kind of template regeneration.
        print("[gen-agents] next: python3 scripts/mint_maintainer_receipts.py "
              '--note "regenerated aggregated agents"')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
