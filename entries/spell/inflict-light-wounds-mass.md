+++
id = "ref/spell/inflict-light-wounds-mass"
kind = "spell"
title = "Mass Inflict Light Wounds"
aon = "SpellDisplay.aspx?ItemName=Inflict%20Light%20Wounds%2C%20Mass"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "inflict_light_wounds_mass", path = "json/spells14.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/inflict-light-wounds" },
]
[[sources]]
publication = "core-rulebook"
page = "300"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Cleric", level = 5 },
  { class = "Inquisitor", level = 5 },
  { class = "Occultist", level = 5 },
  { class = "Oracle", level = 5 },
  { class = "Shaman", level = 5 },
  { class = "Warpriest", level = 5 },
  { class = "Witch", level = 6 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature/level, no two of which can be more than 30 ft. apart" },
]
duration = "instantaneous"
saving_throw = "Will half"
spell_resistance = "yes"
summary = { text = "Deals 1d8 damage + 1/level, affects 1 subject/level.", publication = "core-rulebook", page = "228" }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 5: Cleric, Inquisitor, Occultist, Oracle, Shaman, Warpriest\
6: Witch
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Target: one creature/level, no two of which can be more than 30 ft. apart
Duration: instantaneous
Saving throw: Will half
Spell resistance: yes
:::

### Mass Inflict Light Wounds

Negative energy spreads out in all directions from the point of origin, dealing 1d8 points of
damage + 1 point per caster level (maximum +25) to nearby living enemies.

Like other inflict spells, mass inflict light wounds cures undead in its area rather than damaging
them. A cleric capable of spontaneously casting inflict spells can also spontaneously cast mass
inflict spells.
