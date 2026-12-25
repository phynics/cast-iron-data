+++
id = "ref/spell/umbral-infusion"
kind = "spell"
title = "Umbral Infusion"
aon = "SpellDisplay.aspx?ItemName=Umbral%20Infusion"
source_ids = ["blood-of-shadows"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "umbral_infusion", path = "json/spells11.json" },
]
[[sources]]
publication = "blood-of-shadows"
page = "31"

[fields]
kind = "spell"
school = "necromancy"
descriptors = ["shadow"]
levels = [
  { class = "Alchemist", level = 4 },
  { class = "Antipaladin", level = 4 },
  { class = "Arcanist", level = 4 },
  { class = "Cleric", level = 4 },
  { class = "Investigator", level = 4 },
  { class = "Occultist", level = 4 },
  { class = "Oracle", level = 4 },
  { class = "Psychic", level = 4 },
  { class = "Shaman", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Warpriest", level = 4 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one mindless undead creature" },
]
duration = "1 minute/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Boosts mindless undead, but it may ignore commands. Uncontrolled, it attacks the living.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 4: Alchemist, Antipaladin, Arcanist, Cleric, Investigator, Occultist, Oracle, Psychic, Shaman, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level
Saving throw: Will negates
Spell resistance: yes
Target: one mindless undead creature
Descriptors: shadow
:::

You infuse the target mindless undead creature with power drawn from the Shadow Plane, immediately
granting it the advanced creature simple template. It gains a +2 bonus on all rolls, including
damage rolls, a +2 bonus to special ability DCs, a +4 bonus to AC and CMD, and 2 additional hit
points per Hit Die. The undead creature's destructive instincts take hold for the duration of this
spell, and any attempts to control or command the undead creature have a 50% chance of failing; if
uncontrolled, the undead creature attacks any living creatures it sees. This spell has no effect on
undead creatures that already have the advanced creature template.
