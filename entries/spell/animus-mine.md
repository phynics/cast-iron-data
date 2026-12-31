+++
id = "ref/spell/animus-mine"
kind = "spell"
title = "Animus Mine"
aon = "SpellDisplay.aspx?ItemName=Animus%20Mine"
source_ids = ["heroes-of-the-darklands"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "animus_mine", path = "json/spells.json" },
]
[[sources]]
publication = "heroes-of-the-darklands"
page = "20"

[fields]
kind = "spell"
school = "abjuration"
descriptors = ["mind-affecting"]
levels = [
  { class = "Mesmerist", level = 2 },
  { class = "Psychic", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Effect", value = "see text" },
]
duration = "1 hour/level or until discharged"
saving_throw = "Will negates (harmless)"
spell_resistance = "no"
summary = { text = "Next mind effect on you deals 1d6/level back. Max 10d6; it also staggers.", written = true }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 2: Mesmerist\
3: Psychic
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 hour/level or until discharged
Saving throw: Will negates (harmless)
Spell resistance: no
Effect: see text
Descriptors: mind-affecting
:::

Sources differ on the level: the book prints psychic 3, the Archives of Nethys 2.

You implant a mental mine within your psyche that triggers against anyone attempting to manipulate
your thoughts. Any creature that uses a mind-affecting effect against you triggers the mine, causing
psychic backlash against the offending creature. This backlash deals 1d6 points of damage per caster
level (maximum 10d6) and staggers the target for 1d4 rounds. If the target succeeds at a Will saving
throw, it takes only half damage and negates the staggered effect. The mine does not disrupt the
mind-affecting effect that triggered the spell. You can use a swift action to suppress the trigger
of your mine for 1 round to allow someone to use a mind-affecting effect on you. You can have only
one mental mine active at a time.
