+++
id = "ref/spell/hellmouth-lash"
kind = "spell"
title = "Hellmouth Lash"
aon = "SpellDisplay.aspx?ItemName=Hellmouth%20Lash"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "hellmouth_lash", path = "json/spells5.json" },
]
access = [
  { who = "ref/race/tiefling", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "173"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["acid", "electricity", "fire"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Bloodrager", level = 4 },
  { class = "Red Mantis Assassin", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 round/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Tongue whip: 1d8 energy per 2 levels (max 5d8). You can't speak while it lasts.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation \[acid, electricity, or fire\]
Level: 4: Arcanist, Bloodrager, Red Mantis Assassin, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 round/level (D)
Saving throw: none
Spell resistance: no
Target: you
:::

> _[Tieflings](ref/race/tiefling) have access to the following spell._

Upon casting this spell, your tongue transforms into an energy whip weapon that can deal acid,
electricity, or fire damage. You choose what type of energy damage the spell deals when you cast it.
You attack with your tongue as if it were a whip, except you make touch attacks with it and it can
harm creatures with armor or natural armor bonuses. You are considered proficient with this weapon.
A successful touch attack with the tongue deals 1d8 points of energy damage per two caster levels
(maximum of 5d8 points of damage at 10th level).

While the spell is in effect, you cannot speak, cast spells requiring verbal components, or activate
items requiring command words.

The spell has the acid, electricity, or fire descriptor, depending on what type of energy damage you
chose when you cast it.
