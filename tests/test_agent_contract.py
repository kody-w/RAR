"""
Contract tests — parametrized over ALL agents.
Validates manifest, class structure, perform() return type, and standalone execution.
"""

import ast
import hashlib
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

REQUIRED_MANIFEST_FIELDS = [
    "schema", "name", "version", "display_name",
    "description", "author", "tags", "category",
]

CALLABLE_OPERATION_SCHEMA_PACKAGES = {
    "@aibast-agents-library/client_health_score": {
        "record_id", "client_id",
    },
    "@aibast-agents-library/contract_risk_review": {
        "record_id", "contract_id",
    },
    "@aibast-agents-library/inventory_rebalancing": {"sku"},
    "@aibast-agents-library/maintenance_scheduling": {"equipment_id"},
    "@aibast-agents-library/order_status_communication": {"order_id"},
    "@aibast-agents-library/production_line_optimization": {"line_id"},
    "@aibast-agents-library/resource_utilization": {
        "record_id", "consultant_id",
    },
    "@aibast-agents-library/supplier_risk_monitoring": {"supplier_id"},
    "@aibast-agents-library/time_entry_billing": {
        "record_id", "entry_id",
    },
}


def test_filename_is_snake_case(agent_info):
    mod, cls, path = agent_info
    stem = path.stem.replace('.py', '')  # handle .py.card
    assert '-' not in stem, (
        f"{path.name}: filename uses dashes — must be snake_case "
        f"(rename to {stem.replace('-', '_')}.py)"
    )


def test_has_manifest(agent_info):
    mod, cls, path = agent_info
    assert hasattr(mod, "__manifest__"), f"{path.name}: missing __manifest__"
    assert isinstance(mod.__manifest__, dict), f"{path.name}: __manifest__ is not a dict"


def test_manifest_required_fields(agent_info):
    mod, cls, path = agent_info
    manifest = getattr(mod, "__manifest__", {})
    for field in REQUIRED_MANIFEST_FIELDS:
        assert field in manifest, f"{path.name}: __manifest__ missing '{field}'"


def test_manifest_name_format(agent_info):
    mod, cls, path = agent_info
    manifest = getattr(mod, "__manifest__", {})
    name = manifest.get("name", "")
    assert name.startswith("@"), f"{path.name}: name must start with @, got '{name}'"
    assert "/" in name, f"{path.name}: name must contain /, got '{name}'"


def test_class_inherits_basic_agent(agent_info):
    mod, cls, path = agent_info
    assert cls is not None, f"{path.name}: no BasicAgent subclass found"
    from basic_agent import BasicAgent
    assert issubclass(cls, BasicAgent), f"{path.name}: {cls.__name__} does not inherit BasicAgent"


def test_instantiation(agent_info):
    mod, cls, path = agent_info
    assert cls is not None, f"{path.name}: no agent class found"
    instance = cls()
    assert instance is not None


def test_runtime_name_is_tool_safe(agent_info):
    mod, cls, path = agent_info
    assert cls is not None, f"{path.name}: no agent class found"
    instance = cls()
    name = getattr(instance, "name", "")
    assert re.fullmatch(r"[A-Za-z0-9_-]+", name), (
        f"{path.name}: runtime name {name!r} is not a valid function name"
    )
    assert instance.metadata.get("name", name) == name, (
        f"{path.name}: metadata name must match runtime name {name!r}"
    )


def test_perform_returns_str(agent_info):
    mod, cls, path = agent_info
    assert cls is not None, f"{path.name}: no agent class found"
    instance = cls()
    # Get the first operation from metadata enum if available
    ops = []
    meta = getattr(instance, "metadata", {})
    params = meta.get("parameters", {})
    props = params.get("properties", {})
    op_prop = props.get("operation", {})
    ops = op_prop.get("enum", [])

    if ops:
        result = instance.perform(operation=ops[0])
    else:
        result = instance.perform()

    assert isinstance(result, str), (
        f"{path.name}: perform() returned {type(result).__name__}, expected str"
    )


def test_all_operations_return_nonempty(agent_info):
    mod, cls, path = agent_info
    assert cls is not None, f"{path.name}: no agent class found"
    instance = cls()

    meta = getattr(instance, "metadata", {})
    params = meta.get("parameters", {})
    props = params.get("properties", {})
    op_prop = props.get("operation", {})
    ops = op_prop.get("enum", [])

    if not ops:
        # Agent doesn't use operation enum — just call perform()
        result = instance.perform()
        assert isinstance(result, str) and len(result) > 0, (
            f"{path.name}: perform() returned empty or non-str"
        )
        return

    for op in ops:
        result = instance.perform(operation=op)
        assert isinstance(result, str), (
            f"{path.name}: perform(operation='{op}') returned {type(result).__name__}"
        )
        assert len(result) > 0, (
            f"{path.name}: perform(operation='{op}') returned empty string"
        )


def test_standalone_execution(agent_info):
    mod, cls, path = agent_info
    result = subprocess.run(
        [sys.executable, str(path)],
        capture_output=True, text=True, timeout=30,
    )
    assert result.returncode == 0, (
        f"{path.name}: standalone execution failed (exit {result.returncode})\n"
        f"stderr: {result.stderr[:500]}"
    )


def test_v111_operations_are_exposed_as_tool_parameters(agent_info):
    mod, cls, path = agent_info
    manifest = getattr(mod, "__manifest__", {})
    package_id = manifest.get("name")
    if package_id not in CALLABLE_OPERATION_SCHEMA_PACKAGES:
        return

    instance = cls()
    metadata = instance.metadata
    operations = metadata.get("operations")
    parameters = metadata.get("parameters", {})
    properties = parameters.get("properties", {})

    # Contract introduced at 1.1.1 — holds for that version and everything after.
    version_key = tuple(int(p) for p in manifest.get("version", "0.0.0").split("."))
    assert version_key >= (1, 1, 1)
    assert isinstance(operations, list) and operations
    assert properties.get("operation", {}).get("type") == "string"
    assert properties["operation"].get("enum") == operations
    assert "operation" not in parameters.get("required", [])
    assert set(properties) == {
        "operation", *CALLABLE_OPERATION_SCHEMA_PACKAGES[package_id],
    }
    for selector in CALLABLE_OPERATION_SCHEMA_PACKAGES[package_id]:
        assert properties[selector].get("type") == "string"


def test_store_associate_evidence_id_matrix(agent_info):
    mod, cls, path = agent_info
    if getattr(mod, "__manifest__", {}).get("name") != (
        "@aibast-agents-library/store_associate_copilot"
    ):
        return

    instance = cls()
    for operation, capability in mod.EVIDENCE_CAPABILITIES.items():
        key_field = capability["key_field"]
        record_id = str(capability["records"][0][key_field])

        omitted = instance.perform(operation=operation)
        assert "Worked examples" in omitted
        assert "Simulated Write Receipt" not in omitted

        exact = instance.perform(operation=operation, key=record_id.lower())
        assert "Exact match" in exact
        assert record_id in exact
        assert ("Simulated Write Receipt" in exact) is capability["write"]

        normalized = instance.perform(
            operation=operation,
            key=f"({record_id.lower()})",
        )
        assert "Exact match" in normalized
        assert record_id in normalized
        assert ("Simulated Write Receipt" in normalized) is capability["write"]

        embedded = instance.perform(
            operation=operation,
            user_input=f"Use exact record {record_id}.",
        )
        assert "Exact match" in embedded
        assert record_id in embedded
        assert ("Simulated Write Receipt" in embedded) is capability["write"]

        for malformed in (f"x{record_id}y", f"{record_id}0"):
            for parameter in ("key", "user_input"):
                rejected = instance.perform(
                    operation=operation,
                    **{parameter: malformed},
                )
                assert "No record matched" in rejected
                assert record_id not in rejected
                assert "Simulated Write Receipt" not in rejected


def test_prior_authorization_evidence_id_matrix():
    path = (
        REPO_ROOT / "agents" / "@aibast-agents-library" / "healthcare_stacks"
        / "prior_authorization_stack" / "prior_authorization_agent.py"
    )
    templates = REPO_ROOT / "agents" / "@aibast-agents-library" / "templates"
    if str(templates) not in sys.path:
        sys.path.insert(0, str(templates))
    spec = importlib.util.spec_from_file_location("prior_authorization_matrix", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    instance = mod.PriorAuthorizationAgent()
    for operation, capability in mod.CAPABILITIES.items():
        key_field = capability["key_field"]
        record_id = str(capability["records"][0][key_field])

        omitted = instance.perform(operation=operation)
        assert "**Error:**" not in omitted
        assert "Simulated Write Receipt" not in omitted
        assert omitted == instance.perform(operation=operation)

        exact = instance.perform(operation=operation, key=record_id.swapcase())
        assert "**Error:**" not in exact
        assert record_id in exact
        assert ("Simulated Write Receipt" in exact) is capability["write"]
        assert exact == instance.perform(operation=operation, key=record_id.swapcase())

        normalized = instance.perform(
            operation=operation,
            key=f"({record_id.swapcase()})",
        )
        assert "**Error:**" not in normalized
        assert record_id in normalized
        assert ("Simulated Write Receipt" in normalized) is capability["write"]

        embedded = instance.perform(
            operation=operation,
            user_input=f"Use exact record [{record_id.swapcase()}], now.",
        )
        assert "**Error:**" not in embedded
        assert record_id in embedded
        assert ("Simulated Write Receipt" in embedded) is capability["write"]

        for malformed in (f"x{record_id}y", f"{record_id}0"):
            for parameter in ("key", "user_input"):
                rejected = instance.perform(
                    operation=operation,
                    **{parameter: malformed},
                )
                assert "**Error:** No record found" in rejected
                assert "Simulated Write Receipt" not in rejected
                assert "Receipt ID:" not in rejected
                assert rejected == instance.perform(
                    operation=operation,
                    **{parameter: malformed},
                )


def why_a_brainstem_cannot_use(source):
    """The rule of the standard Brainstem (0.6.16, load_agents), read from the code and never run.

    It makes one of every public class that can perform(), and refuses the file when two of them say
    the same name. It never awaits. It only looks at files called *_agent.py, so that is the name
    under which the line in the file's header has to save it.
    """
    why = [f"its header saves it as {name}" for name in re.findall(r"^#.* -o \S+/agents/(\S+)$", source, re.M)
           if not name.endswith("_agent.py")]
    try:
        top = ast.parse(source).body
    except SyntaxError as error:
        return [*why, f"it cannot be read: {error}"]
    classes = {node.name: node for node in top if isinstance(node, ast.ClassDef)}

    def assigned(nodes, of=""):
        return {of + ast.unparse(target): ast.unparse(node.value) for node in nodes
                if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value
                for target in getattr(node, "targets", None) or [node.target]}

    def family(cls):  # the class after its bases in this file
        bases = [classes.get(ast.unparse(base), cls) for base in cls.bases]
        return [c for base in bases if base.lineno < cls.lineno and base.name != "BasicAgent" for c in family(base)] + [cls]

    constants, seen = assigned(top), {}
    public = {**classes, **{name: classes[value] for name, value in constants.items() if value in classes}}
    for name, cls in sorted(public.items()):
        members = [member for c in family(cls) for member in c.body]
        performs = [member for member in members if getattr(member, "name", "") == "perform"]
        is_agent = performs or any("BasicAgent" in ast.unparse(base) for c in family(cls) for base in c.bases)
        if name.startswith("_") or name == "BasicAgent" or not is_agent:
            continue
        if performs and isinstance(performs[-1], ast.AsyncFunctionDef):
            why.append(f"{name}.perform is async")
        known = {**constants, **assigned(members, "self.")}
        for init in (member for member in members if getattr(member, "name", "") == "__init__"):
            for node in sorted(ast.walk(init), key=lambda node: getattr(node, "lineno", 0)):
                known.update(assigned([node]))
                if isinstance(node, ast.Call) and ast.unparse(node.func).endswith(".__init__"):
                    given = [word.value for word in node.keywords if word.arg == "name"] or node.args
                    given = [text for text in map(ast.unparse, given) if text != "self"]
                    if given and given[0] != "self.name":
                        known["self.name"] = given[0]
        said = "self.name"
        while said in known:
            said = known.pop(said)
        if not re.match(r"""['"]|__manifest__\[""", said):  # made while it runs: only the same class says the same
            said = f"that of the class {cls.name}"
        if said in seen:
            why.append(f"{seen[said]} and {name} have the same name, {said}")
        seen[said] = name
    return why


ONE = """class One(BasicAgent):
    def __init__(self):
        super().__init__("One", {})
    def perform(self, **kwargs):
        return "x"
"""


@pytest.mark.parametrize("source,refused", [
    (ONE, False),
    (ONE + "class OneAgent(One):\n    pass\n", True),
    (ONE + "OneAgent = One\n", True),
    (ONE + "_OneAgent = One\n", False),
    (ONE + ONE.replace("class One", "class Two"), True),
    (ONE + ONE.replace("One", "Two"), False),
    (ONE.replace("def perform", "async def perform"), True),
    ("# curl one.py -o ~/.brainstem/src/rapp_brainstem/agents/one.py\n" + ONE, True),
    ("# curl one.py -o ~/.brainstem/src/rapp_brainstem/agents/one_agent.py\n" + ONE, False),
])
def test_the_rule_refuses_what_a_brainstem_refuses(source, refused):
    assert bool(why_a_brainstem_cannot_use(source)) is refused


# The line in the header of these three saves them under a name that no Brainstem looks at. RAR can only take
# their next version once it writes the new line itself, so exactly these files may stay until then.
OLDER_LINE = {
    "b14a4f23984fbc61acc1bde61ae592e16e8732ba287a78134d71361130011663",  # @kody-w/buzzsaw 1.0.0
    "ece05fd7f282eb9dc85f002df0fd03cd09ba82cfcb8c2acb1a54eaf83279747d",  # @kody-w/prompt_extractor 1.0.1
    "f381aedc272544bba4bac2329153244c037376b964bb2978fd9092306caae8c8",  # @borg/borg_agent 1.1.0
}

# Two classes in each of these answer to one name, so a Brainstem refuses the file. Only their maker, @rarbookworld,
# can publish a mended version. The shelf says that they can't run yet; a new version has to pass.
WAITING_FOR_THEIR_MAKER = {
    "d7d3f898475786ff89b880d2c3dd777f8960836c689822fa32c06269f1a25f06",  # @rarbookworld/bookfactory
    "7c0330f8e2a55cce2e58e26cce883b2218f146536d13e23bd5af47e5986bebaf",  # @rarbookworld/momentfactory
}

# The two swarms have the same fault, and RAR has no approval through which a swarm could change.
SWARMS_WITHOUT_A_WAY_IN = {
    "701beef6a75cee1c79dc3e7f6fb80c3a2652273a59f05526df989911d997fcb4",  # swarms/@rapp/bookfactory_agent.py 0.3.0
    "903da182e152e6db55774c8e4cddcdc7fbfbd9115a9bc2a80d802553419b6ca3",  # swarms/@rapp/momentfactory_agent.py 0.1.0
}


def test_a_brainstem_can_use_every_skill():
    """Agents, swarms and the agents of the stacks: whoever takes one has to get it in the chat."""
    refused = {}
    for path in sorted(path for shelf in ("agents", "swarms", "stacks") for path in (REPO_ROOT / shelf).rglob("*.py*")):
        source = path.read_bytes()
        if path.name.endswith("_agent.py") or (path.suffix != ".stub" and b"RAPP ticket" in source):
            why = why_a_brainstem_cannot_use(source.decode("utf-8"))
            if why and hashlib.sha256(source).hexdigest() not in OLDER_LINE | WAITING_FOR_THEIR_MAKER | SWARMS_WITHOUT_A_WAY_IN:
                refused[str(path.relative_to(REPO_ROOT))] = why
    assert not refused, "\n".join(f"{path}: {'; '.join(why)}" for path, why in refused.items())


def test_the_base_class_has_all_that_a_brainstem_asks_of_it():
    """Saved in a Brainstem it takes the place of the engine's own: with one of these missing, no skill is offered any more."""
    tree = ast.parse((REPO_ROOT / "agents/@rapp/basic_agent.py").read_text(encoding="utf-8"))
    [base] = [node for node in tree.body if isinstance(node, ast.ClassDef)]
    assert {"perform", "system_context", "to_tool"} <= {getattr(node, "name", "") for node in base.body}
