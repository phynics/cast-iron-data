+++
id = "ref/spell/flash-forward"
kind = "spell"
title = "Flash Forward"
aon = "SpellDisplay.aspx?ItemName=Flash%20Forward"
source_ids = ["magic-tactics-toolbox"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "flash_forward", path = "json/spells4.json" },
]
[[sources]]
publication = "magic-tactics-toolbox"
page = "5"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["teleportation"]
levels = [
  { class = "Alchemist", level = 4 },
  { class = "Antipaladin", level = 4 },
  { class = "Arcanist", level = 5 },
  { class = "Bloodrager", level = 4 },
  { class = "Bard", level = 4 },
  { class = "Inquisitor", level = 4 },
  { class = "Investigator", level = 4 },
  { class = "Magus", level = 4 },
  { class = "Medium", level = 4 },
  { class = "Occultist", level = 4 },
  { class = "Paladin", level = 4 },
  { class = "Psychic", level = 5 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S, F (a single gear or bit of clockwork)"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "instantaneous"
saving_throw = "none (harmless)"
spell_resistance = "no"
summary = { text = "Charge a foe, then teleport back to where you were. Damage and conditions remain.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 4: Alchemist, Antipaladin, Bloodrager, Bard, Inquisitor, Investigator, Magus, Medium, Occultist, Paladin, Skald\
5: Arcanist, Psychic, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, F (a single gear or bit of clockwork)
Range: personal
Duration: instantaneous
Saving throw: none (harmless)
Spell resistance: no
Target: you
Subschool: teleportation
:::

You cheat the laws of time and enter into combat before reverting back to your original position. As
part of the action to cast the spell, you make a charge attack against an enemy. You make this
charge attack normally, accounting for terrain, obstacles, attacks of opportunity, attack rolls, and
damage rolls. At the end of your charge action, you instantly teleport back to your original
location as a free action. Any damage or conditions dealt by you or to you during this action are
real and remain when you return to your original location.
