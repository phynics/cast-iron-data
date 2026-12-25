+++
id = "ref/spell/bleed"
kind = "spell"
title = "Bleed"
aon = "SpellDisplay.aspx?ItemName=Bleed"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "bleed", path = "json/spells12.json" },
]
[[sources]]
publication = "core-rulebook"
page = "249"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Arcanist", level = 0 },
  { class = "Cleric", level = 0 },
  { class = "Inquisitor", level = 0 },
  { class = "Medium", level = 0 },
  { class = "Mesmerist", level = 0 },
  { class = "Occultist", level = 0 },
  { class = "Oracle", level = 0 },
  { class = "Psychic", level = 0 },
  { class = "Shaman", level = 0 },
  { class = "Sorcerer", level = 0 },
  { class = "Spiritualist", level = 0 },
  { class = "Warpriest", level = 0 },
  { class = "Witch", level = 0 },
  { class = "Wizard", level = 0 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one living creature" },
]
duration = "instantaneous"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Cause a stabilized creature to resume dying.", publication = "core-rulebook", page = "226" }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 0: Arcanist, Cleric, Inquisitor, Medium, Mesmerist, Occultist, Oracle, Psychic, Shaman, Sorcerer, Spiritualist, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: Will negates
Spell resistance: yes
Target: one living creature
:::

You cause a living creature that is below 0 hit points but stabilized to resume dying. Upon casting
this spell, you target a living creature that has -1 or fewer hit points. That creature begins
dying, taking 1 point of damage per round. The creature can be stabilized later normally. This spell
causes a creature that is dying to take 1 point of damage.
