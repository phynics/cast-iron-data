+++
id = "ref/spell/contagion"
kind = "spell"
title = "Contagion"
aon = "SpellDisplay.aspx?ItemName=Contagion"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "contagion", path = "json/spells12.json" },
]
[[sources]]
publication = "core-rulebook"
page = "259"

[fields]
kind = "spell"
school = "necromancy"
descriptors = ["disease", "evil"]
levels = [
  { class = "Adept", level = 3 },
  { class = "Antipaladin", level = 3 },
  { class = "Arcanist", level = 4 },
  { class = "Bloodrager", level = 4 },
  { class = "Cleric", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Sorcerer", level = 4 },
  { class = "Warpriest", level = 3 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "living creature touched" },
]
duration = "instantaneous"
saving_throw = "Fortitude negates"
spell_resistance = "yes"
summary = { text = "Infects subject with chosen disease.", publication = "advanced-players-guide", page = "191" }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 3: Adept, Antipaladin, Cleric, Druid, Hunter, Oracle, Warpriest\
4: Arcanist, Bloodrager, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: instantaneous
Saving throw: Fortitude negates
Spell resistance: yes
Target: living creature touched
Descriptors: disease, evil
:::

The subject contracts one of the following diseases: blinding sickness, bubonic plague, cackle
fever, filth fever, leprosy, mindfire, red ache, shakes, or slimy doom. The disease is contracted
immediately (the onset period does not apply). Use the disease's listed frequency and save DC to
determine further effects. For more information on these diseases, see
[Diseases](ref/rule/diseases).
