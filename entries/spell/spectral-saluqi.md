+++
id = "ref/spell/spectral-saluqi"
kind = "spell"
title = "Spectral Saluqi"
aon = "SpellDisplay.aspx?ItemName=Spectral%20Saluqi"
source_ids = ["occult-mysteries", "osirion-land-of-the-pharaohs"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "spectral_saluqi", path = "json/spells9.json" },
]
access = [
  { name = "Osirion", strength = "common" },
]
[[sources]]
publication = "occult-mysteries"
page = "58"
[[sources]]
publication = "osirion-land-of-the-pharaohs"
page = "27"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Arcanist", level = 6 },
  { class = "Sorcerer", level = 6 },
  { class = "Witch", level = 6 },
  { class = "Wizard", level = 6 },
]
casting_time = "1 round"
components = "V, S, F (a precious metal canine statue worth 100 gp)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "one spectral dog" },
]
duration = "10 minutes/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Call an undead hound that can attack ethereal foes. It talks with you by telepathy.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 6: Arcanist, Sorcerer, Witch, Wizard
Casting time: 1 round
Components: V, S, F (a precious metal canine statue worth 100 gp)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 10 minutes/level (D)
Saving throw: none
Spell resistance: no
Effect: one spectral dog
:::

This spell creates a spectral saluqi, an undead canine resembling an oversized hound with black fur,
a gray ruff and tail, and milky gray eyes. The hound shares your alignment and can converse with you
telepathically. It can see and attack ethereal creatures, and otherwise has the same statistics as a
yeth hound. It usually leaves no tracks because it prefers to fly an inch above the ground. You are
immune to the hound's bay ability. The hound's bite is considered aligned to any single alignment
you possess for the purposes of overcoming [damage reduction](ref/rule/damage-reduction).
