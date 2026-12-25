+++
id = "ref/spell/shadow-weapon"
kind = "spell"
title = "Shadow Weapon"
aon = "SpellDisplay.aspx?ItemName=Shadow%20Weapon"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shadow_weapon", path = "json/spells15.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "237"

[fields]
kind = "spell"
school = "illusion"
subschools = ["shadow"]
descriptors = ["shadow"]
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bloodrager", level = 1 },
  { class = "Occultist", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Red Mantis Assassin", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Witch", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S"
range = "0 ft."
effects = [
  { label = "Effect", value = "one shadow weapon" },
]
duration = "1 minute/level"
saving_throw = "Will disbelief (if interacted with)"
spell_resistance = "yes"
summary = { text = "Create a quasi-real masterwork weapon.", publication = "ultimate-magic", page = "201" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 1: Arcanist, Bloodrager, Occultist, Psychic, Red Mantis Assassin, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: 0 ft.
Duration: 1 minute/level
Saving throw: Will disbelief (if interacted with)
Spell resistance: yes
Effect: one shadow weapon
Subschool: shadow
Descriptors: shadow
:::

Drawing upon the Plane of Shadow, you shape a quasi-real masterwork melee weapon of a type you are
proficient with. You may use this weapon to make attacks as if it were a real weapon, dealing normal
damage for a weapon of its type. The first time you hit a creature with the weapon, it may make a
Will save to disbelieve; failure means the weapon deals damage normally, success means it only takes
1 point of damage from the weapon's attacks. The weapon only deals 1 point of damage to objects.

If an attacked creature has [spell resistance](ref/rule/spell-resistance), you make a caster level
check (1d20 + caster level) against that spell resistance the first time the shadow weapon strikes
it. If the weapon is successfully resisted, the spell is dispelled. If not, the target may save to
disbelieve as normal.

At 5th level, the weapon gains a +1 enhancement bonus. At 10th-level, you may increase the
enhancement bonus to +2 or add the frost or keen weapon property. The frost and keen properties have
no effect if the target makes its disbelief save.

The spell ends if the weapon leaves your possession.
