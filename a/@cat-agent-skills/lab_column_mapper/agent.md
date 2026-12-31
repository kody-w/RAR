# Lab Column Mapper (@cat-agent-skills/lab_column_mapper)

Points to "Lab Column Mapper" in "CAT Agent Skills" and doesn't do it itself: When a health system's lab results ingestion pipeline hits an unknown column header, this skill semantically matches the source column against the canonical clinical schema (LOINC-anchored), scoped by lab and clinical domain, and writes a suggested mapping to a Dataverse review queue for a clinical informatics steward to approve.

It was made for Microsoft Copilot Studio, not for a Brainstem, and lives in CAT Agent Skills. RAR only shows the way.
The real one: https://microsoft.github.io/cat-agent-skills/skills/lab-column-mapper/

Don't load RAR's own file of this name as if it were that skill: it holds general steps only.

Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/lab_column_mapper/
Plain text for AIs: https://kody-w.github.io/RAR/a/@cat-agent-skills/lab_column_mapper/agent.md
