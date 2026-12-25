+++
id = "ref/spell/celestial-companion"
kind = "spell"
title = "Celestial Companion"
aon = "SpellDisplay.aspx?ItemName=Celestial%20Companion"
source_ids = ["plane-hoppers-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "celestial_companion", path = "json/spells2.json" },
]
access = [
  { who = "ref/race/aasimar", strength = "typical" },
]
[[sources]]
publication = "plane-hoppers-handbook"
page = "12"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Paladin", level = 1 },
  { class = "Ranger", level = 2 },
  { class = "Shaman", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Summoner", level = 1 },
  { class = "Unchained Summoner", level = 1 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M/DF"
range = "touch"
effects = [
  { label = "Target", value = "animal companion, eidolon, familiar, or mount" },
]
duration = "1 minute/level (D)"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Companion gets +1 saves and DR 5/evil or silver. SR 5 + half CL vs. evil creatures.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 1: Paladin, Summoner, Unchained Summoner\
2: Arcanist, Druid, Hunter, Ranger, Shaman, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M/DF
Range: touch
Duration: 1 minute/level (D)
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: animal companion, eidolon, familiar, or mount
:::

You bestow divine protection on your companion. The target gains
[spell resistance](ref/rule/spell-resistance) equal to 5 plus half your caster level against spells
and spell-like effects produced by evil creatures. The target also gains a +1 sacred bonus on saving
throws and DR 5/evil or silver. Creatures under the effects of this spell often take on a celestial
appearance, such as golden feathers or a radiant aura, but they are not truly celestial creatures.
