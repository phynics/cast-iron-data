+++
id = "ref/spell/martial-telekinesis"
kind = "spell"
title = "Martial Telekinesis"
aon = "SpellDisplay.aspx?ItemName=Martial%20Telekinesis"
source_ids = ["inner-sea-races"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "martial_telekinesis", path = "json/spells6.json" },
]
relations = [
  { kind = "variant", target = "ref/spell/telekinesis" },
]
access = [
  { name = "Vudrani", strength = "typical" },
]
[[sources]]
publication = "inner-sea-races"
page = "221"

[fields]
kind = "spell"
school = "evocation"
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Magus", level = 4 },
  { class = "Occultist", level = 4 },
  { class = "Psychic", level = 3 },
  { class = "Sorcerer", level = 4 },
  { class = "Spiritualist", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "long (400 ft. + 40 ft./level)"
effects = [
  { label = "Target or Targets", value = "see text" },
]
duration = "instantaneous"
saving_throw = "Will negates (object) or none, see text"
spell_resistance = "yes (object)"
summary = { text = "Telekinetic combat maneuver or unarmed strike. Strike damage uses casting mod, not Str.", written = true }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Psychic\
4: Arcanist, Magus, Occultist, Sorcerer, Spiritualist, Wizard
Casting time: 1 standard action
Components: V, S
Range: long (400 ft. + 40 ft./level)
Duration: instantaneous
Saving throw: Will negates (object) or none, see text
Spell resistance: yes (object)
Target or Targets: see text
:::

> _The following spell is available to the indicated race or ethnicity: Vudrani_

You mingle the power of your mind and body to exert force beyond your reach. This spell functions as
the combat maneuver version of [telekinesis](ref/spell/telekinesis), except as noted above.
Alternatively, you can inflict a telekinetic unarmed strike with this spell, using your own unarmed
strike damage and applying your primary spellcasting ability score modifier to the damage in place
of your Strength modifier.
