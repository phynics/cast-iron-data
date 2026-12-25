+++
id = "ref/spell/restoration-lesser"
kind = "spell"
title = "Lesser Restoration"
aon = "SpellDisplay.aspx?ItemName=restoration%2C%20lesser"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "restoration_lesser", path = "json/spells8.json" },
]
[[sources]]
publication = "core-rulebook"
page = "334"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["healing"]
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Cleric", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Inquisitor", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Oracle", level = 2 },
  { class = "Paladin", level = 1 },
  { class = "Shaman", level = 2 },
  { class = "Spiritualist", level = 2 },
  { class = "Warpriest", level = 2 },
]
casting_time = "3 rounds"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "instantaneous"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Dispels magical ability penalty or repairs 1d4 ability damage.", publication = "core-rulebook", page = "227" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 1: Paladin\
2: Alchemist, Cleric, Druid, Hunter, Inquisitor, Investigator, Mesmerist, Oracle, Shaman, Spiritualist, Warpriest
Casting time: 3 rounds
Components: V, S
Range: touch
Target: creature touched
Duration: instantaneous
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Subschool: healing
:::

### Lesser Restoration

Lesser restoration dispels any magical effects reducing one of the subject's ability scores or cures
1d4 points of temporary ability damage to one of the subject's ability scores. It also eliminates
any fatigue suffered by the character, and improves an exhausted condition to fatigued. It does not
restore permanent ability drain.
