---
name: "rar-kody-w-predictive-asset-maintenance-intelligence"
description: "End-to-end predictive asset maintenance pipeline for grid infrastructure. Aggregates telemetry, scores asset health, ranks failure probability across 30/90/180-day horizons, drafts Field Service work orders + parts procurement for at-risk assets, and produces a multi-year capex replacement pipeline \u2014 all in one call. Use this when the user wants the whole predictive maintenance run; use the individual agents for a single step."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/predictive_asset_maintenance_intelligence", "rar_sha256": "0d74c48db5b63727319d7514b0743c1db08214d20c27560ebcd4902b205eeeed", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["energy", "predictive-maintenance", "asset-management", "grid", "field-service"]}
---

Predictive Asset Maintenance Intelligence — single-file RAPP agent stack.

Energy Utilities. One portable file that bundles an entire predictive
maintenance pipeline for critical grid infrastructure. Drop this one file into
any RAPP brainstem `agents/` directory and the LLM gains eight specialist
agents PLUS a top-level orchestrator that runs the whole pipeline end to end.

The eight specialists (the LLM can compose them; no orchestrator required):

  1. AssetSensorAggregatorAgent    — normalize IoT/SCADA telemetry per asset
  2. AssetHealthScorerAgent        — anomaly + health score, condition band, RUL
  3. FailureProbabilityRankerAgent — rank fleet by p(fail) over 30/90/180 days
  4. MaintenanceWorkOrderAgent     — draft D365 Field Service work orders
  5. PartsPlannerAgent             — consolidate parts, flag long-lead, PR triggers
  6. FieldExecutionCaptureAgent    — capture Power Apps mobile closeout
  7. AssetRegisterWritebackAgent   — stage AMS + ERP fixed-asset register updates
  8. LifecycleCapexPlannerAgent    — multi-year capex replacement pipeline

Plus:

  *. PredictiveAssetMaintenanceIntelligenceAgent — runs 1->2->3 then fans out to
     work-order/parts drafting and the capex pipeline in a single call.

    sensors -> [1 aggregator] -> [2 scorer] -> [3 ranker] -+-> [4 WO] -> [5 parts]
                                                           |     |
                                                           |     +-> [6 capture] -> [7 register]
                                                           +-> [8 capex planner]

No PII. Synthetic, domain-shaped outputs. Deterministic where it matters
(per-asset telemetry is seeded so demos and code reviews are reproducible).
Every perform() returns a JSON string per the RAR single-file contract.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "asset_class": {
      "description": "Restrict the run to a single asset class.",
      "enum": [
        "transformer",
        "switchgear",
        "underground_cable",
        "overhead_line"
      ],
      "type": "string"
    },
    "asset_ids": {
      "description": "Specific asset IDs to run. If omitted, a synthetic fleet sample is used.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "current_fiscal_year": {
      "description": "Current FY for the capex pipeline. Defaults to current year.",
      "type": "integer"
    },
    "horizon_days": {
      "description": "Ranking + work-order horizon. Defaults to 90.",
      "enum": [
        30,
        90,
        180
      ],
      "type": "integer"
    },
    "sample_size": {
      "description": "Fleet sample size when asset_ids is omitted. Defaults to 25.",
      "type": "integer"
    },
    "substation": {
      "description": "Restrict the run to a single substation (e.g. SUB-44).",
      "type": "string"
    },
    "top_n": {
      "description": "How many ranked assets to carry forward. Defaults to 25.",
      "type": "integer"
    },
    "work_order_threshold": {
      "description": "Failure-probability threshold for drafting work orders (0.0-1.0). Defaults to 0.30.",
      "type": "number"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `predictive_asset_maintenance_intelligence_agent.py` and embedded as the fenced Python below (sha256 0d74c48db5b63727…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `predictive_asset_maintenance_intelligence_agent.py` first:

```bash
python3 predictive_asset_maintenance_intelligence_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 predictive_asset_maintenance_intelligence_agent.py   # or on stdin
python3 predictive_asset_maintenance_intelligence_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/predictive_asset_maintenance_intelligence_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/predictive_asset_maintenance_intelligence_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/predictive_asset_maintenance_intelligence/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Predictive Asset Maintenance Intelligence — single-file RAPP agent stack.

Energy Utilities. One portable file that bundles an entire predictive
maintenance pipeline for critical grid infrastructure. Drop this one file into
any RAPP brainstem `agents/` directory and the LLM gains eight specialist
agents PLUS a top-level orchestrator that runs the whole pipeline end to end.

The eight specialists (the LLM can compose them; no orchestrator required):

  1. AssetSensorAggregatorAgent    — normalize IoT/SCADA telemetry per asset
  2. AssetHealthScorerAgent        — anomaly + health score, condition band, RUL
  3. FailureProbabilityRankerAgent — rank fleet by p(fail) over 30/90/180 days
  4. MaintenanceWorkOrderAgent     — draft D365 Field Service work orders
  5. PartsPlannerAgent             — consolidate parts, flag long-lead, PR triggers
  6. FieldExecutionCaptureAgent    — capture Power Apps mobile closeout
  7. AssetRegisterWritebackAgent   — stage AMS + ERP fixed-asset register updates
  8. LifecycleCapexPlannerAgent    — multi-year capex replacement pipeline

Plus:

  *. PredictiveAssetMaintenanceIntelligenceAgent — runs 1->2->3 then fans out to
     work-order/parts drafting and the capex pipeline in a single call.

    sensors -> [1 aggregator] -> [2 scorer] -> [3 ranker] -+-> [4 WO] -> [5 parts]
                                                           |     |
                                                           |     +-> [6 capture] -> [7 register]
                                                           +-> [8 capex planner]

No PII. Synthetic, domain-shaped outputs. Deterministic where it matters
(per-asset telemetry is seeded so demos and code reviews are reproducible).
Every perform() returns a JSON string per the RAR single-file contract.
"""

import os
import json
import math
import random
import hashlib
from datetime import datetime, timedelta

# ═══════════════════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by the RAR registry builder.
# ═══════════════════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/predictive_asset_maintenance_intelligence",
    "version": "1.0.1",
    "display_name": "Predictive Asset Maintenance Intelligence",
    "description": (
        "Simulates a grid predictive-maintenance pipeline \u2014 telemetry scoring, failure ranking, work-order and capex drafts \u2014 from seeded synthetic demo data."
    ),
    "author": "Kody Wildfeuer",
    "tags": [
        "energy",
        "predictive-maintenance",
        "asset-management",
        "grid",
        "field-service",
    ],
    "category": "energy",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════════════════


# ── Portable BasicAgent import ───────────────────────────────────────────────
# Works inside a RAPP brainstem (agents.basic_agent / basic_agent shims) and
# standalone (inline fallback) so this file is shareable with zero setup.
try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    try:
        from basic_agent import BasicAgent
    except ModuleNotFoundError:
        class BasicAgent:
            """Minimal inline fallback base. The brainstem's real BasicAgent
            supersedes this when present; discovery ignores classes named
            'BasicAgent', so this is never registered as an agent itself."""

            def __init__(self, name=None, metadata=None):
                if name is not None:
                    self.name = name
                elif not hasattr(self, "name"):
                    self.name = "BasicAgent"
                if metadata is not None:
                    self.metadata = metadata
                elif not hasattr(self, "metadata"):
                    self.metadata = {
                        "name": self.name,
                        "description": "Base agent -- override this.",
                        "parameters": {"type": "object", "properties": {}, "required": []},
                    }

            def perform(self, **kwargs):
                return "Not implemented."

            def system_context(self):
                return None

            def to_tool(self):
                return {
                    "type": "function",
                    "function": {
                        "name": self.name,
                        "description": self.metadata.get("description", ""),
                        "parameters": self.metadata.get(
                            "parameters", {"type": "object", "properties": {}}
                        ),
                    },
                }


def _ok(agent, message, data):
    return {"status": "success", "agent": agent, "message": message, "data": data}


# ═════════════════════════════════════════════════════════════════════════════
# 1. Asset Sensor Aggregator
#    Pulls and normalizes IoT/SCADA telemetry across grid assets (transformers,
#    switchgear, cables, overhead lines). Produces a time-aligned health snapshot
#    per asset so downstream agents can score, rank and act.
# ═════════════════════════════════════════════════════════════════════════════

ASSET_CLASSES = ["transformer", "switchgear", "underground_cable", "overhead_line"]


def _stable_seed(*parts) -> int:
    h = hashlib.sha256("|".join(str(p) for p in parts).encode()).hexdigest()
    return int(h[:8], 16)


def _synth_asset(asset_id, asset_class=None):
    rng = random.Random(_stable_seed(asset_id))
    asset_class = asset_class or rng.choice(ASSET_CLASSES)
    age_years = rng.randint(3, 42)

    base = {
        "transformer": {"temp_c": rng.uniform(55, 95), "load_pct": rng.uniform(40, 110),
                        "oil_dga_ppm": rng.uniform(20, 800), "partial_discharge_pc": rng.uniform(5, 1200)},
        "switchgear": {"temp_c": rng.uniform(25, 70), "load_pct": rng.uniform(30, 95),
                       "operations_count": rng.randint(50, 4000), "sf6_ppm": rng.uniform(0.1, 8.0)},
        "underground_cable": {"temp_c": rng.uniform(20, 65), "load_pct": rng.uniform(35, 105),
                              "moisture_index": rng.uniform(0.05, 0.85), "partial_discharge_pc": rng.uniform(3, 950)},
        "overhead_line": {"temp_c": rng.uniform(15, 55), "load_pct": rng.uniform(25, 90),
                          "sag_cm": rng.uniform(10, 220), "vegetation_clearance_m": rng.uniform(0.4, 6.5)},
    }[asset_class]

    return {
        "asset_id": asset_id,
        "asset_class": asset_class,
        "age_years": age_years,
        "substation": f"SUB-{rng.randint(1, 99):02d}",
        "voltage_kv": rng.choice([11, 22, 33, 66, 132, 230, 345]),
        "telemetry": base,
        "last_sample_utc": (datetime.utcnow() - timedelta(minutes=rng.randint(0, 14))).isoformat() + "Z",
        "sensor_health": "ok" if rng.random() > 0.06 else "intermittent",
    }


class AssetSensorAggregatorAgent(BasicAgent):
    def __init__(self):
        self.name = "AssetSensorAggregatorAgent"
        self.metadata = {
            "name": self.name,
            "description": (
                "Aggregates and normalizes IoT/SCADA telemetry across grid assets "
                "(transformers, switchgear, cables, overhead lines). Returns a "
                "time-aligned health snapshot per asset."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "asset_ids": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Optional list of asset IDs to aggregate. If omitted, returns a synthetic fleet sample.",
                    },
                    "asset_class": {
                        "type": "string",
                        "enum": ASSET_CLASSES,
                        "description": "Filter to a single asset class.",
                    },
                    "substation": {
                        "type": "string",
                        "description": "Filter to a single substation (e.g. SUB-44).",
                    },
                    "sample_size": {
                        "type": "integer",
                        "description": "When asset_ids is omitted, number of synthetic assets to return.",
                    },
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def _run(self, **kwargs):
        asset_ids = kwargs.get("asset_ids") or []
        asset_class = kwargs.get("asset_class")
        substation = kwargs.get("substation")
        sample_size = int(kwargs.get("sample_size") or 25)

        if not asset_ids:
            asset_ids = [f"AST-{i:05d}" for i in range(1, sample_size + 1)]

        snapshots = [_synth_asset(aid, asset_class) for aid in asset_ids]
        if substation:
            snapshots = [s for s in snapshots if s["substation"] == substation]

        return _ok(self.name, f"Aggregated telemetry for {len(snapshots)} asset(s).", {
            "as_of_utc": datetime.utcnow().isoformat() + "Z",
            "sources": ["Azure IoT Hub", "SCADA Historian", "Asset Management System"],
            "asset_count": len(snapshots),
            "snapshots": snapshots,
        })

    def perform(self, **kwargs):
        return json.dumps(self._run(**kwargs))


# ═════════════════════════════════════════════════════════════════════════════
# 2. Asset Health Scorer
#    Anomaly score, health score, condition band, Remaining Useful Life (RUL).
#    Heuristics are domain-shaped — not real ML, but realistic-shaped.
# ═════════════════════════════════════════════════════════════════════════════

def _norm(x, lo, hi):
    if hi <= lo:
        return 0.0
    return max(0.0, min(1.0, (x - lo) / (hi - lo)))


def _score_snapshot(snap):
    klass = snap.get("asset_class")
    t = snap.get("telemetry") or {}
    age = snap.get("age_years", 10)
    age_factor = _norm(age, 0, 50)  # older = worse

    if klass == "transformer":
        stress = max(
            _norm(t.get("temp_c", 60), 50, 110),
            _norm(t.get("load_pct", 50), 60, 130),
            _norm(t.get("oil_dga_ppm", 100), 50, 1000),
            _norm(t.get("partial_discharge_pc", 50), 100, 1500),
        )
    elif klass == "switchgear":
        stress = max(
            _norm(t.get("temp_c", 30), 30, 80),
            _norm(t.get("load_pct", 50), 60, 110),
            _norm(t.get("operations_count", 500), 1000, 5000),
            _norm(t.get("sf6_ppm", 1), 1, 10),
        )
    elif klass == "underground_cable":
        stress = max(
            _norm(t.get("temp_c", 30), 30, 70),
            _norm(t.get("load_pct", 50), 60, 120),
            _norm(t.get("moisture_index", 0.2), 0.2, 1.0),
            _norm(t.get("partial_discharge_pc", 50), 80, 1200),
        )
    else:  # overhead_line
        stress = max(
            _norm(t.get("temp_c", 25), 20, 60),
            _norm(t.get("load_pct", 50), 50, 100),
            _norm(t.get("sag_cm", 60), 80, 250),
            1.0 - _norm(t.get("vegetation_clearance_m", 3.0), 0.5, 5.0),
        )

    anomaly = round(min(1.0, 0.65 * stress + 0.35 * age_factor), 3)
    health = int(round(100 * (1 - anomaly)))

    # Plausible RUL curve: a healthy asset gets years; a stressed one collapses fast.
    rul_days = max(7, int(round(3650 * math.exp(-2.6 * anomaly))))

    if anomaly < 0.30:
        band = "Healthy"
    elif anomaly < 0.55:
        band = "Watch"
    elif anomaly < 0.78:
        band = "Degraded"
    else:
        band = "Critical"

    return {
        "asset_id": snap.get("asset_id"),
        "asset_class": klass,
        "substation": snap.get("substation"),
        "age_years": snap.get("age_years"),
        "anomaly_score": anomaly,
        "health_score": health,
        "rul_days": rul_days,
        "condition_band": band,
        "key_drivers": _drivers(klass, t),
    }


def _drivers(klass, t):
    drivers = []
    if klass == "transformer":
        if t.get("oil_dga_ppm", 0) > 400:
            drivers.append("Elevated DGA")
        if t.get("temp_c", 0) > 85:
            drivers.append("High oil temp")
        if t.get("load_pct", 0) > 95:
            drivers.append("Sustained overload")
        if t.get("partial_discharge_pc", 0) > 600:
            drivers.append("Partial discharge activity")
    elif klass == "switchgear":
        if t.get("sf6_ppm", 0) > 4:
            drivers.append("SF6 leak signal")
        if t.get("operations_count", 0) > 2500:
            drivers.append("High operations count")
        if t.get("temp_c", 0) > 55:
            drivers.append("Hotspot trend")
    elif klass == "underground_cable":
        if t.get("moisture_index", 0) > 0.5:
            drivers.append("Moisture ingress")
        if t.get("partial_discharge_pc", 0) > 500:
            drivers.append("Insulation degradation")
        if t.get("load_pct", 0) > 90:
            drivers.append("Thermal cycling")
    else:
        if t.get("sag_cm", 0) > 180:
            drivers.append("Excessive sag")
        if t.get("vegetation_clearance_m", 5) < 1.5:
            drivers.append("Vegetation encroachment")
        if t.get("temp_c", 0) > 50:
            drivers.append("Conductor heating")
    return drivers or ["Normal operating envelope"]


class AssetHealthScorerAgent(BasicAgent):
    def __init__(self):
        self.name = "AssetHealthScorerAgent"
        self.metadata = {
            "name": self.name,
            "description": (
                "Computes anomaly score, health score, condition band and "
                "Remaining Useful Life (RUL) for each asset from normalized "
                "telemetry snapshots."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "snapshots": {
                        "type": "array",
                        "description": "Array of asset snapshots from AssetSensorAggregatorAgent.",
                    },
                },
                "required": ["snapshots"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def _run(self, **kwargs):
        snapshots = kwargs.get("snapshots")
        if not snapshots or not isinstance(snapshots, list):
            return {
                "status": "needs_input",
                "agent": self.name,
                "message": "Provide `snapshots` (list) from AssetSensorAggregatorAgent. No data will be fabricated.",
            }
        scored = [_score_snapshot(s) for s in snapshots]
        band_counts = {b: 0 for b in ("Healthy", "Watch", "Degraded", "Critical")}
        for s in scored:
            band_counts[s["condition_band"]] += 1
        return _ok(self.name, f"Scored {len(scored)} asset(s).", {
            "as_of_utc": datetime.utcnow().isoformat() + "Z",
            "model": "rule-based-v1 (heuristic, domain-shaped)",
            "summary": band_counts,
            "scored": scored,
        })

    def perform(self, **kwargs):
        return json.dumps(self._run(**kwargs))


# ═════════════════════════════════════════════════════════════════════════════
# 3. Failure Probability Ranker
#    Failure probability across 30/90/180-day horizons, ranked. Deterministic
#    for a given input snapshot. p(180) >= p(90) >= p(30) always.
# ═════════════════════════════════════════════════════════════════════════════

def _prob(anomaly, horizon_days):
    # Exponential survival model. Hazard rate grows quadratically with anomaly,
    # so a healthy asset stays low even on a 180-day horizon, while a critical
    # one spikes fast — and p(180) >= p(90) >= p(30) always.
    hazard_per_day = 0.0008 + (max(0.0, min(1.0, anomaly)) ** 2) * 0.015
    p = 1.0 - math.exp(-hazard_per_day * horizon_days)
    return round(p, 4)


class FailureProbabilityRankerAgent(BasicAgent):
    def __init__(self):
        self.name = "FailureProbabilityRankerAgent"
        self.metadata = {
            "name": self.name,
            "description": (
                "Ranks assets by failure probability across 30 / 90 / 180-day "
                "horizons using the anomaly scores produced by AssetHealthScorerAgent."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "scored": {
                        "type": "array",
                        "description": "Array of scored assets from AssetHealthScorerAgent.data.scored.",
                    },
                    "horizon_days": {
                        "type": "integer",
                        "enum": [30, 90, 180],
                        "description": "Horizon to sort by. Defaults to 90.",
                    },
                    "top_n": {
                        "type": "integer",
                        "description": "Return only the top N highest-risk assets. Defaults to 25.",
                    },
                    "min_probability": {
                        "type": "number",
                        "description": "Filter to assets at or above this probability for the chosen horizon (0.0-1.0).",
                    },
                },
                "required": ["scored"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def _run(self, **kwargs):
        scored = kwargs.get("scored")
        if not scored or not isinstance(scored, list):
            return {
                "status": "needs_input",
                "agent": self.name,
                "message": "Provide `scored` (list) from AssetHealthScorerAgent. No data will be fabricated.",
            }
        horizon = int(kwargs.get("horizon_days") or 90)
        if horizon not in (30, 90, 180):
            horizon = 90
        top_n = int(kwargs.get("top_n") or 25)
        min_prob = float(kwargs.get("min_probability") or 0.0)

        ranked = []
        for s in scored:
            anomaly = float(s.get("anomaly_score", 0.0))
            ranked.append({
                "asset_id": s.get("asset_id"),
                "asset_class": s.get("asset_class"),
                "substation": s.get("substation"),
                "age_years": s.get("age_years"),
                "anomaly_score": anomaly,
                "health_score": s.get("health_score"),
                "rul_days": s.get("rul_days"),
                "condition_band": s.get("condition_band"),
                "p_fail_30d": _prob(anomaly, 30),
                "p_fail_90d": _prob(anomaly, 90),
                "p_fail_180d": _prob(anomaly, 180),
                "key_drivers": s.get("key_drivers", []),
            })

        ranked.sort(key=lambda r: r[f"p_fail_{horizon}d"], reverse=True)
        if min_prob > 0:
            ranked = [r for r in ranked if r[f"p_fail_{horizon}d"] >= min_prob]
        ranked = ranked[:top_n]

        return _ok(self.name, f"Ranked {len(ranked)} asset(s) by {horizon}-day failure probability.", {
            "as_of_utc": datetime.utcnow().isoformat() + "Z",
            "horizon_days": horizon,
            "top_n": top_n,
            "min_probability": min_prob,
            "ranked": ranked,
        })

    def perform(self, **kwargs):
        return json.dumps(self._run(**kwargs))


# ═════════════════════════════════════════════════════════════════════════════
# 4. Maintenance Work Order
#    Generates Field Service work order drafts (pending_review) for assets that
#    cross a configured probability threshold. Shaped for D365 Field Service.
# ═════════════════════════════════════════════════════════════════════════════

CLASS_TASKS = {
    "transformer": [
        ("Oil DGA Sample + Analyze", "specialist_oil_sampling_crew", 4, "P2"),
        ("Bushing IR + Capacitance Test", "transformer_test_crew", 3, "P2"),
        ("Cooler Bank Inspection", "substation_crew", 2, "P3"),
    ],
    "switchgear": [
        ("SF6 Leak Investigation", "switchgear_specialist", 3, "P1"),
        ("Contact Resistance Test", "substation_crew", 3, "P2"),
        ("Thermography Scan", "thermography_team", 1, "P3"),
    ],
    "underground_cable": [
        ("Partial Discharge Field Survey", "cable_pd_crew", 5, "P2"),
        ("Joint Inspection (selective)", "cable_splice_crew", 4, "P2"),
        ("Sheath Bonding Verification", "cable_test_crew", 3, "P3"),
    ],
    "overhead_line": [
        ("Aerial Patrol + LiDAR Resag Check", "aerial_patrol_team", 4, "P2"),
        ("Vegetation Management Dispatch", "vegetation_crew", 6, "P2"),
        ("Conductor Hotspot Inspection", "line_crew", 3, "P3"),
    ],
}


def _wo_id(asset_id, horizon):
    h = hashlib.sha256(f"{asset_id}|{horizon}|wo".encode()).hexdigest()
    return "WO-" + h[:10].upper()


def _due_by(priority):
    days = {"P1": 3, "P2": 14, "P3": 30}.get(priority, 21)
    return (datetime.utcnow() + timedelta(days=days)).date().isoformat()


class MaintenanceWorkOrderAgent(BasicAgent):
    def __init__(self):
        self.name = "MaintenanceWorkOrderAgent"
        self.metadata = {
            "name": self.name,
            "description": (
                "Generates Field Service work order drafts for assets crossing a "
                "configured failure-probability threshold. Outputs are pending_review "
                "and shaped for D365 Field Service / ServiceNow-style ingestion."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "ranked": {
                        "type": "array",
                        "description": "Ranked asset rows from FailureProbabilityRankerAgent.data.ranked.",
                    },
                    "horizon_days": {
                        "type": "integer",
                        "enum": [30, 90, 180],
                        "description": "Horizon to evaluate against. Defaults to 90.",
                    },
                    "threshold": {
                        "type": "number",
                        "description": "Minimum failure probability for the chosen horizon (0.0-1.0). Defaults to 0.30.",
                    },
                    "max_orders": {
                        "type": "integer",
                        "description": "Cap on number of WOs generated. Defaults to 50.",
                    },
                },
                "required": ["ranked"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def _run(self, **kwargs):
        ranked = kwargs.get("ranked")
        if not ranked or not isinstance(ranked, list):
            return {
                "status": "needs_input",
                "agent": self.name,
                "message": "Provide `ranked` (list) from FailureProbabilityRankerAgent. No data will be fabricated.",
            }
        horizon = int(kwargs.get("horizon_days") or 90)
        if horizon not in (30, 90, 180):
            horizon = 90
        threshold = float(kwargs.get("threshold") or 0.30)
        max_orders = int(kwargs.get("max_orders") or 50)

        prob_key = f"p_fail_{horizon}d"
        eligible = [r for r in ranked if float(r.get(prob_key, 0)) >= threshold]
        eligible.sort(key=lambda r: r[prob_key], reverse=True)
        eligible = eligible[:max_orders]

        orders = []
        for r in eligible:
            klass = r.get("asset_class") or "transformer"
            tasks = CLASS_TASKS.get(klass, CLASS_TASKS["transformer"])
            priority = "P1" if r[prob_key] >= 0.75 else "P2" if r[prob_key] >= 0.50 else "P3"
            task_name, crew, est_hours, _ = tasks[0]
            orders.append({
                "work_order_id": _wo_id(r["asset_id"], horizon),
                "status": "pending_review",
                "asset_id": r["asset_id"],
                "asset_class": klass,
                "substation": r.get("substation"),
                "priority": priority,
                "horizon_days": horizon,
                "failure_probability": r[prob_key],
                "condition_band": r.get("condition_band"),
                "task": task_name,
                "assigned_crew_type": crew,
                "estimated_hours": est_hours,
                "due_by": _due_by(priority),
                "rationale": "; ".join(r.get("key_drivers", []) or ["Threshold exceeded"]),
                "target_system": "D365 Field Service",
            })

        return _ok(self.name, f"Drafted {len(orders)} work order(s) above {threshold:.0%} on {horizon}-day horizon.", {
            "as_of_utc": datetime.utcnow().isoformat() + "Z",
            "threshold": threshold,
            "horizon_days": horizon,
            "orders": orders,
        })

    def perform(self, **kwargs):
        return json.dumps(self._run(**kwargs))


# ═════════════════════════════════════════════════════════════════════════════
# 5. Parts Planner
#    Consolidates parts/materials demand from pending work orders, flags
#    long-lead items, emits SAP MM / D365 Supply Chain procurement triggers.
# ═════════════════════════════════════════════════════════════════════════════

# task -> list of (material, qty_per_wo, lead_time_days, unit_cost_usd)
TASK_BOM = {
    "Oil DGA Sample + Analyze": [
        ("Oil sample kit", 1, 7, 85),
        ("DGA lab analysis", 1, 5, 220),
    ],
    "Bushing IR + Capacitance Test": [
        ("Replacement HV bushing (preorder)", 1, 90, 18500),
        ("Insulation oil top-up (drum)", 1, 14, 920),
    ],
    "Cooler Bank Inspection": [
        ("Cooler fan assembly", 1, 21, 1450),
        ("Radiator gasket set", 2, 14, 180),
    ],
    "SF6 Leak Investigation": [
        ("SF6 leak detector cartridge", 1, 7, 320),
        ("SF6 gas cylinder (50kg)", 1, 28, 4800),
    ],
    "Contact Resistance Test": [
        ("Micro-ohmmeter consumables", 1, 7, 95),
    ],
    "Thermography Scan": [
        ("IR camera battery pack", 1, 7, 280),
    ],
    "Partial Discharge Field Survey": [
        ("PD coupler kit", 1, 14, 1750),
    ],
    "Joint Inspection (selective)": [
        ("Cable joint kit (selective)", 1, 60, 4200),
        ("Heat-shrink sleeve set", 2, 14, 110),
    ],
    "Sheath Bonding Verification": [
        ("Sheath voltage limiter", 1, 21, 540),
    ],
    "Aerial Patrol + LiDAR Resag Check": [
        ("Drone battery (LiPo)", 2, 7, 240),
    ],
    "Vegetation Management Dispatch": [
        ("Chipper fuel + PPE pack", 1, 3, 320),
    ],
    "Conductor Hotspot Inspection": [
        ("Compression sleeve repair set", 2, 21, 410),
    ],
}

LONG_LEAD_DAYS = 30


class PartsPlannerAgent(BasicAgent):
    def __init__(self):
        self.name = "PartsPlannerAgent"
        self.metadata = {
            "name": self.name,
            "description": (
                "Aggregates parts / materials demand from pending work orders, "
                "flags long-lead items, and emits procurement triggers shaped "
                "for SAP MM / D365 Supply Chain ingestion."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "orders": {
                        "type": "array",
                        "description": "Work orders from MaintenanceWorkOrderAgent.data.orders.",
                    },
                    "long_lead_threshold_days": {
                        "type": "integer",
                        "description": "Flag any item with lead time >= this many days. Defaults to 30.",
                    },
                },
                "required": ["orders"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def _run(self, **kwargs):
        orders = kwargs.get("orders")
        if not orders or not isinstance(orders, list):
            return {
                "status": "needs_input",
                "agent": self.name,
                "message": "Provide `orders` (list) from MaintenanceWorkOrderAgent. No data will be fabricated.",
            }
        long_lead = int(kwargs.get("long_lead_threshold_days") or LONG_LEAD_DAYS)

        demand = {}
        per_order_lines = []
        for o in orders:
            task = o.get("task")
            qty_mult = 1
            bom = TASK_BOM.get(task, [])
            for material, qty, lead, cost in bom:
                entry = demand.setdefault(material, {
                    "material": material,
                    "total_qty": 0,
                    "lead_time_days": lead,
                    "unit_cost_usd": cost,
                    "linked_work_orders": [],
                    "long_lead": lead >= long_lead,
                })
                entry["total_qty"] += qty * qty_mult
                entry["linked_work_orders"].append(o.get("work_order_id"))
                per_order_lines.append({
                    "work_order_id": o.get("work_order_id"),
                    "asset_id": o.get("asset_id"),
                    "material": material,
                    "qty": qty * qty_mult,
                    "lead_time_days": lead,
                    "unit_cost_usd": cost,
                    "extended_cost_usd": qty * qty_mult * cost,
                })

        consolidated = []
        triggers = []
        for entry in demand.values():
            entry["extended_cost_usd"] = entry["total_qty"] * entry["unit_cost_usd"]
            consolidated.append(entry)
            if entry["long_lead"]:
                triggers.append({
                    "procurement_trigger_id": f"PR-{abs(hash(entry['material'])) % 10_000_000:07d}",
                    "material": entry["material"],
                    "qty": entry["total_qty"],
                    "lead_time_days": entry["lead_time_days"],
                    "needed_by": (datetime.utcnow() + timedelta(days=entry["lead_time_days"])).date().isoformat(),
                    "target_system": "SAP MM / D365 Supply Chain",
                    "linked_work_orders": entry["linked_work_orders"],
                })

        total_cost = round(sum(e["extended_cost_usd"] for e in consolidated), 2)

        return _ok(self.name, f"Planned parts for {len(orders)} WO(s). {len(triggers)} long-lead trigger(s) emitted.", {
            "as_of_utc": datetime.utcnow().isoformat() + "Z",
            "long_lead_threshold_days": long_lead,
            "total_estimated_cost_usd": total_cost,
            "consolidated_demand": consolidated,
            "procurement_triggers": triggers,
            "per_order_lines": per_order_lines,
        })

    def perform(self, **kwargs):
        return json.dumps(self._run(**kwargs))


# ═════════════════════════════════════════════════════════════════════════════
# 6. Field Execution Capture
#    Captures and structures field-execution outcomes from a Power Apps mobile
#    form. Produces the closeout JSON that updates the WO and feeds write-back.
# ═════════════════════════════════════════════════════════════════════════════

VALID_COMPLETION = {"completed", "partial", "deferred", "escalated"}
VALID_QUALITY = {"pass", "pass_with_observations", "fail"}


class FieldExecutionCaptureAgent(BasicAgent):
    def __init__(self):
        self.name = "FieldExecutionCaptureAgent"
        self.metadata = {
            "name": self.name,
            "description": (
                "Captures and structures field-execution outcomes from the "
                "Power Apps mobile form. Produces the closeout JSON that "
                "updates the WO and feeds the asset register."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "work_order_id": {"type": "string", "description": "WO identifier from MaintenanceWorkOrderAgent."},
                    "asset_id": {"type": "string", "description": "Asset under maintenance."},
                    "crew_id": {"type": "string", "description": "Crew identifier."},
                    "started_utc": {"type": "string", "description": "ISO timestamp."},
                    "completed_utc": {"type": "string", "description": "ISO timestamp."},
                    "completion_status": {
                        "type": "string",
                        "enum": sorted(VALID_COMPLETION),
                        "description": "Disposition.",
                    },
                    "actual_hours": {"type": "number", "description": "Hours on tools."},
                    "findings": {"type": "array", "items": {"type": "string"}, "description": "Free-text findings."},
                    "photos_count": {"type": "integer", "description": "Photos captured."},
                    "quality_check": {"type": "string", "enum": sorted(VALID_QUALITY)},
                    "parts_consumed": {
                        "type": "array",
                        "description": "List of {material, qty} consumed in the field.",
                    },
                    "next_action": {"type": "string", "description": "Recommended next action."},
                },
                "required": ["work_order_id", "asset_id", "completion_status"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def _run(self, **kwargs):
        wo = kwargs.get("work_order_id")
        asset = kwargs.get("asset_id")
        completion = kwargs.get("completion_status")

        missing = [k for k, v in {
            "work_order_id": wo,
            "asset_id": asset,
            "completion_status": completion,
        }.items() if not v]
        if missing:
            return {
                "status": "needs_input",
                "agent": self.name,
                "message": f"Missing required field(s): {', '.join(missing)}.",
            }
        if completion not in VALID_COMPLETION:
            return {
                "status": "error",
                "agent": self.name,
                "message": f"completion_status must be one of {sorted(VALID_COMPLETION)}.",
            }

        quality = kwargs.get("quality_check")
        if quality and quality not in VALID_QUALITY:
            return {
                "status": "error",
                "agent": self.name,
                "message": f"quality_check must be one of {sorted(VALID_QUALITY)}.",
            }

        capture = {
            "capture_id": f"FC-{abs(hash(wo)) % 10_000_000:07d}",
            "work_order_id": wo,
            "asset_id": asset,
            "crew_id": kwargs.get("crew_id"),
            "started_utc": kwargs.get("started_utc"),
            "completed_utc": kwargs.get("completed_utc") or datetime.utcnow().isoformat() + "Z",
            "completion_status": completion,
            "actual_hours": kwargs.get("actual_hours"),
            "findings": kwargs.get("findings") or [],
            "photos_count": int(kwargs.get("photos_count") or 0),
            "quality_check": quality or "pass",
            "parts_consumed": kwargs.get("parts_consumed") or [],
            "next_action": kwargs.get("next_action"),
            "source_system": "Power Apps Mobile",
            "ready_for_writeback": completion in {"completed", "partial"},
        }

        return _ok(self.name, f"Captured execution for {wo}.", capture)

    def perform(self, **kwargs):
        return json.dumps(self._run(**kwargs))


# ═════════════════════════════════════════════════════════════════════════════
# 7. Asset Register Write-back
#    Stages updates to the Asset Management System and ERP fixed-asset register
#    based on completed maintenance work and the post-work condition band.
# ═════════════════════════════════════════════════════════════════════════════

class AssetRegisterWritebackAgent(BasicAgent):
    def __init__(self):
        self.name = "AssetRegisterWritebackAgent"
        self.metadata = {
            "name": self.name,
            "description": (
                "Stages updates to the Asset Management System and ERP fixed-asset "
                "register based on completed maintenance work and the post-work "
                "condition band."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "capture": {
                        "type": "object",
                        "description": "Capture envelope from FieldExecutionCaptureAgent.data.",
                    },
                    "new_condition_band": {
                        "type": "string",
                        "enum": ["Healthy", "Watch", "Degraded", "Critical"],
                        "description": "Operator's post-work condition assessment.",
                    },
                    "useful_life_delta_years": {
                        "type": "number",
                        "description": "Adjustment to useful life in years (positive = extended).",
                    },
                    "book_value_adjustment_usd": {
                        "type": "number",
                        "description": "Optional adjustment to book value in USD.",
                    },
                },
                "required": ["capture"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def _run(self, **kwargs):
        capture = kwargs.get("capture")
        if not capture or not isinstance(capture, dict):
            return {
                "status": "needs_input",
                "agent": self.name,
                "message": "Provide `capture` (dict) from FieldExecutionCaptureAgent. No data will be fabricated.",
            }
        if not capture.get("ready_for_writeback", False):
            return {
                "status": "blocked",
                "agent": self.name,
                "message": "Capture is not ready for writeback (completion_status not completed/partial).",
                "data": {"capture_id": capture.get("capture_id")},
            }

        asset_id = capture.get("asset_id")
        wo = capture.get("work_order_id")
        new_band = kwargs.get("new_condition_band") or "Watch"
        life_delta = float(kwargs.get("useful_life_delta_years") or 0.0)
        book_adj = float(kwargs.get("book_value_adjustment_usd") or 0.0)

        ams_envelope = {
            "target_system": "Asset Management System (AMS)",
            "asset_id": asset_id,
            "patch": {
                "condition_band": new_band,
                "last_maintenance_date_utc": capture.get("completed_utc") or datetime.utcnow().isoformat() + "Z",
                "last_work_order_id": wo,
                "useful_life_delta_years": life_delta,
                "field_findings": capture.get("findings") or [],
                "quality_check": capture.get("quality_check"),
            },
        }

        erp_envelope = {
            "target_system": "ERP Fixed-Asset Register",
            "asset_id": asset_id,
            "patch": {
                "last_maintenance_journal_ref": wo,
                "last_maintenance_date_utc": capture.get("completed_utc") or datetime.utcnow().isoformat() + "Z",
                "book_value_adjustment_usd": book_adj,
                "useful_life_delta_years": life_delta,
                "requires_finance_review": abs(book_adj) > 0 or abs(life_delta) >= 1,
            },
        }

        return _ok(self.name, f"Staged write-back for asset {asset_id}.", {
            "as_of_utc": datetime.utcnow().isoformat() + "Z",
            "asset_id": asset_id,
            "envelopes": [ams_envelope, erp_envelope],
            "dispatch_state": "ready_for_integration_runtime",
        })

    def perform(self, **kwargs):
        return json.dumps(self._run(**kwargs))


# ═════════════════════════════════════════════════════════════════════════════
# 8. Lifecycle Capex Planner
#    Multi-year capital replacement pipeline: candidates, fiscal year placement,
#    indicative cost, avoided-failure value, benefit/cost ratio.
# ═════════════════════════════════════════════════════════════════════════════

# Indicative replacement cost (USD) and avoided-failure value per asset class
CLASS_ECONOMICS = {
    "transformer": {"replace_cost_usd": 950_000, "avoided_failure_usd": 4_800_000},
    "switchgear": {"replace_cost_usd": 320_000, "avoided_failure_usd": 1_500_000},
    "underground_cable": {"replace_cost_usd": 1_100_000, "avoided_failure_usd": 3_200_000},
    "overhead_line": {"replace_cost_usd": 480_000, "avoided_failure_usd": 1_800_000},
}


def _fiscal_year_offset(p180, age_years):
    """Return number of years out before the asset is slated for replacement."""
    if p180 >= 0.65 or age_years >= 40:
        return 0
    if p180 >= 0.45 or age_years >= 32:
        return 1
    if p180 >= 0.30 or age_years >= 25:
        return 2
    return 3


class LifecycleCapexPlannerAgent(BasicAgent):
    def __init__(self):
        self.name = "LifecycleCapexPlannerAgent"
        self.metadata = {
            "name": self.name,
            "description": (
                "Produces a multi-year capital replacement pipeline from the "
                "scored / ranked fleet: candidates, fiscal year placement, "
                "indicative cost, and avoided-failure value."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "ranked": {
                        "type": "array",
                        "description": "Ranked rows from FailureProbabilityRankerAgent.data.ranked (must include 180-day prob).",
                    },
                    "current_fiscal_year": {
                        "type": "integer",
                        "description": "Current FY (e.g. 2026). Defaults to current calendar year.",
                    },
                    "horizon_years": {
                        "type": "integer",
                        "description": "How many FYs forward to plan. Defaults to 4.",
                    },
                },
                "required": ["ranked"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def _run(self, **kwargs):
        ranked = kwargs.get("ranked")
        if not ranked or not isinstance(ranked, list):
            return {
                "status": "needs_input",
                "agent": self.name,
                "message": "Provide `ranked` (list) from FailureProbabilityRankerAgent. No data will be fabricated.",
            }
        cfy = int(kwargs.get("current_fiscal_year") or datetime.utcnow().year)
        horizon = int(kwargs.get("horizon_years") or 4)

        pipeline = []
        for r in ranked:
            klass = r.get("asset_class") or "transformer"
            economics = CLASS_ECONOMICS.get(klass, CLASS_ECONOMICS["transformer"])
            age_years = int(r.get("age_years", 0))  # tolerated if absent
            p180 = float(r.get("p_fail_180d", 0.0))
            fy_offset = _fiscal_year_offset(p180, age_years)
            if fy_offset >= horizon:
                continue  # outside the planning window
            pipeline.append({
                "asset_id": r["asset_id"],
                "asset_class": klass,
                "substation": r.get("substation"),
                "anomaly_score": r.get("anomaly_score"),
                "p_fail_180d": p180,
                "condition_band": r.get("condition_band"),
                "planned_fiscal_year": cfy + fy_offset,
                "indicative_replace_cost_usd": economics["replace_cost_usd"],
                "avoided_failure_value_usd": economics["avoided_failure_usd"],
                "benefit_cost_ratio": round(
                    economics["avoided_failure_usd"] * p180 / max(1, economics["replace_cost_usd"]), 2
                ),
                "justification_drivers": r.get("key_drivers", []),
            })

        pipeline.sort(key=lambda x: (x["planned_fiscal_year"], -x["benefit_cost_ratio"]))

        by_fy = {}
        for row in pipeline:
            fy = row["planned_fiscal_year"]
            agg = by_fy.setdefault(fy, {
                "fiscal_year": fy,
                "candidates": 0,
                "total_replace_cost_usd": 0,
                "total_avoided_failure_value_usd": 0,
                "by_class": {},
            })
            agg["candidates"] += 1
            agg["total_replace_cost_usd"] += row["indicative_replace_cost_usd"]
            agg["total_avoided_failure_value_usd"] += row["avoided_failure_value_usd"]
            agg["by_class"][row["asset_class"]] = agg["by_class"].get(row["asset_class"], 0) + 1
        by_fy_sorted = [by_fy[k] for k in sorted(by_fy.keys())]

        return _ok(self.name, f"Planned {len(pipeline)} candidate(s) across {len(by_fy_sorted)} fiscal year(s).", {
            "as_of_utc": datetime.utcnow().isoformat() + "Z",
            "current_fiscal_year": cfy,
            "horizon_years": horizon,
            "annual_summary": by_fy_sorted,
            "pipeline": pipeline,
        })

    def perform(self, **kwargs):
        return json.dumps(self._run(**kwargs))


# ═════════════════════════════════════════════════════════════════════════════
# *. Orchestrator — Predictive Asset Maintenance Intelligence
#    The "Primary processing engine": runs aggregate -> score -> rank, then fans
#    out to work-order/parts drafting and the capex pipeline in a single call.
# ═════════════════════════════════════════════════════════════════════════════

class PredictiveAssetMaintenanceIntelligenceAgent(BasicAgent):
    def __init__(self):
        self.name = "PredictiveAssetMaintenanceIntelligenceAgent"
        self.metadata = {
            "name": self.name,
            "description": (
                "End-to-end predictive asset maintenance pipeline for grid "
                "infrastructure. Aggregates telemetry, scores asset health, ranks "
                "failure probability across 30/90/180-day horizons, drafts Field "
                "Service work orders + parts procurement for at-risk assets, and "
                "produces a multi-year capex replacement pipeline — all in one call. "
                "Use this when the user wants the whole predictive maintenance run; "
                "use the individual agents for a single step."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "asset_ids": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Specific asset IDs to run. If omitted, a synthetic fleet sample is used.",
                    },
                    "asset_class": {
                        "type": "string",
                        "enum": ASSET_CLASSES,
                        "description": "Restrict the run to a single asset class.",
                    },
                    "substation": {
                        "type": "string",
                        "description": "Restrict the run to a single substation (e.g. SUB-44).",
                    },
                    "sample_size": {
                        "type": "integer",
                        "description": "Fleet sample size when asset_ids is omitted. Defaults to 25.",
                    },
                    "horizon_days": {
                        "type": "integer",
                        "enum": [30, 90, 180],
                        "description": "Ranking + work-order horizon. Defaults to 90.",
                    },
                    "top_n": {
                        "type": "integer",
                        "description": "How many ranked assets to carry forward. Defaults to 25.",
                    },
                    "work_order_threshold": {
                        "type": "number",
                        "description": "Failure-probability threshold for drafting work orders (0.0-1.0). Defaults to 0.30.",
                    },
                    "current_fiscal_year": {
                        "type": "integer",
                        "description": "Current FY for the capex pipeline. Defaults to current year.",
                    },
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def _run(self, **kwargs):
        horizon = int(kwargs.get("horizon_days") or 90)
        if horizon not in (30, 90, 180):
            horizon = 90
        top_n = int(kwargs.get("top_n") or 25)
        threshold = float(kwargs.get("work_order_threshold") or 0.30)

        # 1 — aggregate telemetry
        agg = AssetSensorAggregatorAgent()._run(
            asset_ids=kwargs.get("asset_ids"),
            asset_class=kwargs.get("asset_class"),
            substation=kwargs.get("substation"),
            sample_size=kwargs.get("sample_size"),
        )
        snapshots = agg.get("data", {}).get("snapshots", [])
        if not snapshots:
            return {
                "status": "needs_input",
                "agent": self.name,
                "message": "No assets matched the requested filters; nothing to analyze.",
                "data": {"aggregation": agg},
            }

        # 2 — score health
        scored_res = AssetHealthScorerAgent()._run(snapshots=snapshots)
        scored = scored_res.get("data", {}).get("scored", [])

        # 3 — rank failure probability
        ranked_res = FailureProbabilityRankerAgent()._run(scored=scored, horizon_days=horizon, top_n=top_n)
        ranked = ranked_res.get("data", {}).get("ranked", [])

        # 4 — draft work orders for at-risk assets
        wo_res = MaintenanceWorkOrderAgent()._run(ranked=ranked, horizon_days=horizon, threshold=threshold)
        orders = wo_res.get("data", {}).get("orders", [])

        # 5 — plan parts for those work orders
        parts_res = PartsPlannerAgent()._run(orders=orders)

        # 8 — capex replacement pipeline off the same ranked fleet
        capex_res = LifecycleCapexPlannerAgent()._run(
            ranked=ranked, current_fiscal_year=kwargs.get("current_fiscal_year")
        )

        band_summary = scored_res.get("data", {}).get("summary", {})
        return _ok(
            self.name,
            (
                f"Ran predictive maintenance over {len(snapshots)} asset(s): "
                f"{band_summary.get('Critical', 0)} critical, "
                f"{band_summary.get('Degraded', 0)} degraded; "
                f"{len(orders)} work order(s) drafted; "
                f"{len(capex_res.get('data', {}).get('pipeline', []))} capex candidate(s)."
            ),
            {
                "as_of_utc": datetime.utcnow().isoformat() + "Z",
                "horizon_days": horizon,
                "work_order_threshold": threshold,
                "fleet_summary": band_summary,
                "ranked": ranked,
                "work_orders": orders,
                "parts_plan": parts_res.get("data", {}),
                "capex_pipeline": capex_res.get("data", {}),
                "stage_status": {
                    "aggregate": agg.get("status"),
                    "score": scored_res.get("status"),
                    "rank": ranked_res.get("status"),
                    "work_orders": wo_res.get("status"),
                    "parts": parts_res.get("status"),
                    "capex": capex_res.get("status"),
                },
            },
        )

    def perform(self, **kwargs):
        return json.dumps(self._run(**kwargs))


# ── Self-test / demo ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    out = PredictiveAssetMaintenanceIntelligenceAgent().perform(sample_size=12, horizon_days=90)
    print(out[:4000])
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
