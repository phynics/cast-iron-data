+++
id = "ref/spell/summon-ancestral-guardian"
kind = "spell"
title = "Summon Ancestral Guardian"
aon = "SpellDisplay.aspx?ItemName=Summon%20Ancestral%20Guardian"
source_ids = ["dwarves-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "summon_ancestral_guardian", path = "json/spells16.json" },
]
access = [
  { who = "ref/race/dwarf", strength = "typical" },
]
[[sources]]
publication = "dwarves-of-golarion"
page = "24"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["summoning"]
levels = [
  { class = "Bard", level = 3 },
  { class = "Cleric", level = 3 },
  { class = "Oracle", level = 3 },
  { class = "Skald", level = 3 },
  { class = "Warpriest", level = 3 },
]
casting_time = "1 standard action"
components = "V, S, F/DF (stone or metal image of your ancestor)"
range = "medium (100 ft. + 10 ft./level)"
effects = [
  { label = "Effect", value = "two summoned ancestor spirits" },
]
duration = "1 round/level (D)"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Summon two dwarf ancestor spirits to fight for you. They deal weapon damage, not force.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 3: Bard, Cleric, Oracle, Skald, Warpriest
Casting time: 1 standard action
Components: V, S, F/DF (stone or metal image of your ancestor)
Range: medium (100 ft. + 10 ft./level)
Duration: 1 round/level (D)
Saving throw: none
Spell resistance: yes
Effect: two summoned ancestor spirits
Subschool: summoning
:::

You call the spirits of two ancestors to manifest in the mortal world and attack your enemies. Each
appears as a transparent image of a powerful, wise dwarf armed with a traditional dwarven weapon of
your choice. These spirits move and attack at your direction, each having the abilities of a
spiritual weapon, except they can attack different targets and deal physical damage (bludgeoning,
piercing, or slashing, according to the weapon the spirit wields) instead of force damage. Like
creatures conjured with a summon monster spell, your ancestors are not harmed if these
manifestations are destroyed.

Normally, only dwarves may learn or prepare this spell, though spellcasters of other races with
strong ties to their ancestors, or special individuals who greatly honor dwarven ancestors, may
sometimes be granted the ability to call upon these magics.
