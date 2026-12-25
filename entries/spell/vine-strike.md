+++
id = "ref/spell/vine-strike"
kind = "spell"
title = "Vine Strike"
aon = "SpellDisplay.aspx?ItemName=Vine%20Strike"
source_ids = ["ultimate-wilderness", "melee-tactics-toolbox"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "vine_strike", path = "json/spells11.json" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "237"
[[sources]]
publication = "melee-tactics-toolbox"
page = "31"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Antipaladin", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Bloodrager", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Shaman", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (D)"
saving_throw = "Reflex negates (see text)"
spell_resistance = "yes"
summary = { text = "Enhance one of your natural or unarmed attacks with thorny vine growth.", publication = "ultimate-wilderness", page = "222" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 2: Alchemist, Antipaladin, Arcanist, Bloodrager, Druid, Hunter, Investigator, Ranger, Shaman, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 minute/level (D)
Saving throw: Reflex negates (see text)
Spell resistance: yes
Target: you
Subschool: creation
:::

Bristles burst from your body, lodging in your opponent and blossoming into entangling vines as you
pummel your target. While this spell is in effect, one of your natural attacks or unarmed strikes
deals an additional 1d6 points of damage, and each creature hit with that natural weapon or unarmed
strike must succeed at a Reflex save or be entangled for the duration of the spell; on a successful
Reflex save, the creature is immune to the entangled effect for 1 round. A creature entangled by
this spell can spend a standard action to remove the vines, but can be entangled again by further
unarmed strikes.
