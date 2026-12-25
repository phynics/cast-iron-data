+++
id = "ref/spell/adhesive-blood"
kind = "spell"
title = "Adhesive Blood"
aon = "SpellDisplay.aspx?ItemName=Adhesive%20Blood"
source_ids = ["advanced-class-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "adhesive_blood", path = "json/spells.json" },
]
[[sources]]
publication = "advanced-class-guide"
page = "172"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Bloodrager", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level"
saving_throw = "Reflex negates (see text)"
spell_resistance = "no"
summary = { text = "Attackers' weapons stick to your blood.", publication = "advanced-class-guide", page = "170" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Arcanist, Bloodrager, Investigator, Psychic, Red Mantis Assassin, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 minute/level
Saving throw: Reflex negates (see text)
Spell resistance: no
Target: you
:::

Your blood thickens to becomes a glue-like substance upon contact with air. A piercing or slashing
weapon that deals hit point damage to you is stuck fast unless the wielder succeeds at a Reflex
save. A creature can pry off a stuck weapon on its turn as a standard action with a successful
Strength check against the spell's DC. Strong alcohol or universal solvent dissolves the adhesive.
The glue breaks down 5 rounds after you die, or when the duration ends. This glue has no effect
while underwater or in environments that lack air.
