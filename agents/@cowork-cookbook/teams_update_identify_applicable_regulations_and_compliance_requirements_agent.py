# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cowork-cookbook/teams_update_identify_applicable_regulations_and_compliance_requirements_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/teams_update_identify_applicable_regulations_and_compliance_requirements_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cowork-cookbook/teams_update_identify_applicable_regulations_and_compliance_requirements/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Identify applicable regulations and compliance requirements Teams Channel Update — deprecated upstream pointer.

The upstream catalog no longer lists this entry. RAR preserves the published
path under Constitution Article XXIII, marks it deprecated, and refuses to
pretend the former upstream behavior is still available.
"""

__manifest__ = {'author': 'Sean Galliher and Cowork Cookbook contributors', 'category': 'integrations', 'dependencies': ['@rapp/basic_agent'], 'deprecated': True, 'description': 'Summarizes the current state of applicable regulations and compliance requirements from Dynamics 365 F&SCM for a legal entity, returning a markdown Teams channel post plus an Adaptive Card JSON file saved for review, not', 'display_name': 'Identify applicable regulations and compliance requirements Teams Channel Update', 'industry_context': {'deprecated': False, 'difficulty': 'intermediate', 'last_verified_on': None, 'mutates_data': False, 'plugin': 'dynamics-365-erp', 'process_roots': ['administer-to-operate'], 'process_tags': ['administer-to-operate/manage-system-compliance/identify-applicable-regulations-and-compliance-requirements'], 'recipe_category': 'teams-update', 'recipe_type': 'prompt', 'upstream_path': 'administer-to-operate/teams-update-identify-applicable-regulations-and-compliance-requirements', 'uses_skills': {'custom': [], 'ootb': ['Communications', 'Adaptive Cards'], 'plugin': [{'action': 'data_find_entity_type', 'plugin': 'dynamics-365-erp'}, {'action': 'data_find_entities_sql', 'plugin': 'dynamics-365-erp'}]}, 'verification_status': 'draft'}, 'name': '@cowork-cookbook/teams_update_identify_applicable_regulations_and_compliance_requirements', 'platforms': ['Microsoft 365 Copilot Cowork'], 'quality_tier': 'community', 'requires_env': [], 'schema': 'rapp-agent/1.0', 'source': {'aggregated': True, 'content_digest': 'f3d0d2080a635f9d', 'details': {'license_note': "Recipe content is CC BY 4.0 (share and adapt with attribution) and code is MIT. RAR carries each recipe's prompt, prerequisites, steps and expected output verbatim with attribution, so the toasted agent runs the real recipe; bundles and screenshots stay upstream.", 'license_url': 'https://github.com/seangalliher/Coworkcookbook/blob/main/LICENSE', 'repository_url': 'https://github.com/seangalliher/Coworkcookbook', 'taxonomy_url': 'https://coworkcookbook.com/data/taxonomy.json'}, 'license': 'CC-BY-4.0', 'license_verified': True, 'source_id': 'cowork-cookbook', 'source_name': 'Cowork Cookbook', 'source_url': 'https://coworkcookbook.com/', 'upstream_removed': True, 'upstream_slug': 'teams-update-identify-applicable-regulations-and-compliance-requirements', 'upstream_url': 'https://coworkcookbook.com/recipes/teams-update-identify-applicable-regulations-and-compliance-requirements', 'upstream_version': '1.0.0'}, 'tags': ['industry_solution', 'business_process', 'prompt', 'teams_update', 'administer_to_operate', 'intermediate', 'integration', 'dynamics_365_erp', 'deprecated', 'upstream_removed'], 'version': '3.0.4'}


try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


class TeamsUpdateIdentifyApplicableRegulationsAndComplianceRequirements(BasicAgent):
    """Deprecated pointer retained to preserve the permanent public URL."""

    def __init__(self):
        self.name = 'TeamsUpdateIdentifyApplicableRegulationsAndComplianceRequirements'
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
            + 'https://coworkcookbook.com/recipes/teams-update-identify-applicable-regulations-and-compliance-requirements'
        )


if __name__ == "__main__":
    print(TeamsUpdateIdentifyApplicableRegulationsAndComplianceRequirements().perform())
