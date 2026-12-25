+++
id = "ref/spell/companion-life-link"
kind = "spell"
title = "Companion Life Link"
aon = "SpellDisplay.aspx?ItemName=Companion%20Life%20Link"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "companion_life_link", path = "json/spells12.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "177"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M/DF (a drop of eidolon ichor)"
range = "touch"
effects = [
  { label = "Target", value = "one of your animal companions or your familiar" },
]
duration = "1 minute/level (see below)"
saving_throw = "Fortitude negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Sense whenever your companion is wounded and call out to it in a time of need.", publication = "advanced-class-guide", page = "165" }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 2: Arcanist, Druid, Hunter, Ranger, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF (a drop of eidolon ichor)
Range: touch
Duration: 1 minute/level (see below)
Saving throw: Fortitude negates (harmless)
Spell resistance: yes (harmless)
Target: one of your animal companions or your familiar
:::

You create a life link between yourself and the target. You sense whenever the target is wounded and
are made immediately aware if the target is slain. If you are wounded or slain, the target is made
aware. As a free action, you can call out to the target, causing it to return to you (if able and
willing); this ends the spell.
