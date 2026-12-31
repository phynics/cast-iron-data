+++
id = "ref/spell/ancestral-gift"
kind = "spell"
title = "Ancestral Gift"
aon = "SpellDisplay.aspx?ItemName=Ancestral%20Gift"
source_ids = ["dwarves-of-golarion"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ancestral_gift", path = "json/spells.json" },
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
  { class = "Bard", level = 4 },
  { class = "Cleric", level = 4 },
  { class = "Oracle", level = 4 },
  { class = "Skald", level = 4 },
  { class = "Warpriest", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, F/DF (stone or metal image of your ancestor)"
range = "personal"
effects = [
  { label = "Effect", value = "magical weapon" },
]
duration = "10 minutes/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Conjure a +1 weapon with one +1 special ability. It vanishes if it leaves your grasp.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 4: Bard, Cleric, Oracle, Skald, Warpriest
Casting time: 1 standard action
Components: V, S, F/DF (stone or metal image of your ancestor)
Range: personal
Duration: 10 minutes/level
Saving throw: none
Spell resistance: no
Effect: magical weapon
Subschool: summoning
:::

A ghostly manifestation of one of your ancestors appears before you bearing a weapon of your choice
in its hands. The weapon may be any simple, martial, or dwarven weapon. It has a +1 enhancement
bonus and one weapon special ability (your choice) from the Pathfinder RPG Core Rulebook with a
price equivalent to a +1 bonus (if the weapon is a double weapon, the ability and the enhancement
bonus only apply to one end, or the weapon can have a +1 enhancement bonus on both ends but no other
magical abilities).

You may use the weapon as if you were proficient in it. The weapon may not be wielded by anyone
else, and if removed from your grasp, it vanishes and the spell ends immediately.

If you conjure a weapon with the flaming, frost, shock, or thundering property, this spell has the
fire, cold, electricity, or sonic descriptor (respectively).

Normally, only dwarves may learn or prepare this spell, though spellcasters of other races with
strong ties to their ancestors, or special individuals who greatly honor dwarven ancestors, may
sometimes be granted the ability to call upon these magics.
