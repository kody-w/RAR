# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cowork-cookbook/d365_recipe_planner_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/d365_recipe_planner_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cowork-cookbook/d365_recipe_planner/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""D365 Recipe Planner — deprecated upstream pointer.

The upstream catalog no longer lists this entry. RAR preserves the published
path under Constitution Article XXIII, marks it deprecated, and refuses to
pretend the former upstream behavior is still available.
"""

__manifest__ = {'author': 'Sean Galliher and Cowork Cookbook contributors', 'category': 'general', 'dependencies': ['@rapp/basic_agent'], 'deprecated': True, 'description': 'Interviews you across seven discovery points and returns a copy-paste-ready Copilot Cowork prompt for a Dynamics 365 automation plus a predicted cost tier with the factors behind it; planning only, it never runs the reci', 'display_name': 'D365 Recipe Planner', 'industry_context': {'deprecated': False, 'difficulty': 'beginner', 'last_verified_on': '2026-07-28', 'mutates_data': False, 'plugin': 'none', 'process_roots': ['administer-to-operate'], 'process_tags': ['administer-to-operate/administer-system-features/configure-and-manage-copilot-capabilities'], 'recipe_category': 'other', 'recipe_type': 'prompt+skill', 'upstream_path': 'administer-to-operate/d365-recipe-planner', 'uses_skills': {'custom': ['d365-recipe-planner'], 'ootb': [], 'plugin': []}, 'verification_status': 'verified'}, 'name': '@cowork-cookbook/d365_recipe_planner', 'platforms': ['Microsoft 365 Copilot Cowork'], 'quality_tier': 'community', 'requires_env': [], 'schema': 'rapp-agent/1.0', 'source': {'aggregated': True, 'content_digest': '32c43131c60f330e', 'details': {'license_note': "Recipe content is CC BY 4.0 (share and adapt with attribution) and code is MIT. RAR carries each recipe's prompt, prerequisites, steps and expected output verbatim with attribution, so the toasted agent runs the real recipe; bundles and screenshots stay upstream.", 'license_url': 'https://github.com/seangalliher/Coworkcookbook/blob/main/LICENSE', 'repository_url': 'https://github.com/seangalliher/Coworkcookbook', 'taxonomy_url': 'https://coworkcookbook.com/data/taxonomy.json'}, 'license': 'CC-BY-4.0', 'license_verified': True, 'source_id': 'cowork-cookbook', 'source_name': 'Cowork Cookbook', 'source_url': 'https://coworkcookbook.com/', 'upstream_removed': True, 'upstream_slug': 'd365-recipe-planner', 'upstream_url': 'https://coworkcookbook.com/recipes/d365-recipe-planner', 'upstream_version': '1.0.0'}, 'tags': ['industry_solution', 'business_process', 'prompt_skill', 'other', 'administer_to_operate', 'beginner', 'read_only', 'deprecated', 'upstream_removed'], 'version': '3.0.4'}


try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


class D365RecipePlanner(BasicAgent):
    """Deprecated pointer retained to preserve the permanent public URL."""

    def __init__(self):
        self.name = 'D365RecipePlanner'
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
            + 'https://coworkcookbook.com/recipes/d365-recipe-planner'
        )


if __name__ == "__main__":
    print(D365RecipePlanner().perform())
