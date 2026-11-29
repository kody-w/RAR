# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cowork-cookbook/scheduled_brief_record_fixed_asset_acquisitions_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/scheduled_brief_record_fixed_asset_acquisitions_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cowork-cookbook/scheduled_brief_record_fixed_asset_acquisitions/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Record fixed asset acquisitions Scheduled Email Brief — deprecated upstream pointer.

The upstream catalog no longer lists this entry. RAR preserves the published
path under Constitution Article XXIII, marks it deprecated, and refuses to
pretend the former upstream behavior is still available.
"""

__manifest__ = {'author': 'Sean Galliher and Cowork Cookbook contributors', 'category': 'integrations', 'dependencies': ['@rapp/basic_agent'], 'deprecated': True, 'description': 'Builds a morning brief on record fixed asset acquisitions from Dynamics 365 ERP for a legal entity, with top 5 items by impact, anomalies vs the 7-day rolling average, and next actions; drafts an email to the owner (unse', 'display_name': 'Record fixed asset acquisitions Scheduled Email Brief', 'industry_context': {'deprecated': False, 'difficulty': 'intermediate', 'last_verified_on': '2026-06-01', 'mutates_data': False, 'plugin': 'dynamics-365-erp', 'process_roots': ['acquire-to-dispose'], 'process_tags': ['acquire-to-dispose/acquire-assets/record-fixed-asset-acquisitions'], 'recipe_category': 'scheduled-brief', 'recipe_type': 'prompt', 'upstream_path': 'acquire-to-dispose/scheduled-brief-record-fixed-asset-acquisitions', 'uses_skills': {'custom': [], 'ootb': ['Email', 'Communications'], 'plugin': [{'action': 'data_find_entity_type', 'plugin': 'dynamics-365-erp'}, {'action': 'data_find_entities_sql', 'plugin': 'dynamics-365-erp'}]}, 'verification_status': 'verified'}, 'name': '@cowork-cookbook/scheduled_brief_record_fixed_asset_acquisitions', 'platforms': ['Microsoft 365 Copilot Cowork'], 'quality_tier': 'community', 'requires_env': [], 'schema': 'rapp-agent/1.0', 'source': {'aggregated': True, 'content_digest': '29d0f58c81470dcb', 'details': {'license_note': "Recipe content is CC BY 4.0 (share and adapt with attribution) and code is MIT. RAR carries each recipe's prompt, prerequisites, steps and expected output verbatim with attribution, so the toasted agent runs the real recipe; bundles and screenshots stay upstream.", 'license_url': 'https://github.com/seangalliher/Coworkcookbook/blob/main/LICENSE', 'repository_url': 'https://github.com/seangalliher/Coworkcookbook', 'taxonomy_url': 'https://coworkcookbook.com/data/taxonomy.json'}, 'license': 'CC-BY-4.0', 'license_verified': True, 'source_id': 'cowork-cookbook', 'source_name': 'Cowork Cookbook', 'source_url': 'https://coworkcookbook.com/', 'upstream_removed': True, 'upstream_slug': 'scheduled-brief-record-fixed-asset-acquisitions', 'upstream_url': 'https://coworkcookbook.com/recipes/scheduled-brief-record-fixed-asset-acquisitions', 'upstream_version': '1.0.0'}, 'tags': ['industry_solution', 'business_process', 'prompt', 'scheduled_brief', 'acquire_to_dispose', 'intermediate', 'integration', 'dynamics_365_erp', 'deprecated', 'upstream_removed'], 'version': '3.0.4'}


try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


class ScheduledBriefRecordFixedAssetAcquisitions(BasicAgent):
    """Deprecated pointer retained to preserve the permanent public URL."""

    def __init__(self):
        self.name = 'ScheduledBriefRecordFixedAssetAcquisitions'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": ["status", "describe"],
                    },
                },
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs):
        operation = str(kwargs.get("operation") or "status").strip().lower()
        if operation not in {"status", "describe"}:
            return "Error: this deprecated entry supports status or describe only."
        return (
            f"{__manifest__['display_name']} is deprecated because its "
            "upstream catalog entry is no longer present. RAR preserved this "
            "path instead of deleting it. Last upstream URL: "
            + 'https://coworkcookbook.com/recipes/scheduled-brief-record-fixed-asset-acquisitions'
        )


if __name__ == "__main__":
    print(ScheduledBriefRecordFixedAssetAcquisitions().perform())
