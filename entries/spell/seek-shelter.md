+++
id = "ref/spell/seek-shelter"
kind = "spell"
title = "Seek Shelter"
aon = "SpellDisplay.aspx?ItemName=Seek%20Shelter"
source_ids = ["inner-sea-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "seek_shelter", path = "json/spells15.json" },
]
[[sources]]
publication = "inner-sea-intrigue"
page = "62"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["fear", "mind-affecting"]
levels = [
  { class = "Arcanist", level = 5 },
  { class = "Bard", level = 4 },
  { class = "Cleric", level = 5 },
  { class = "Inquisitor", level = 4 },
  { class = "Mesmerist", level = 4 },
  { class = "Oracle", level = 5 },
  { class = "Psychic", level = 5 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 5 },
  { class = "Summoner", level = 4 },
  { class = "Unchained Summoner", level = 4 },
  { class = "Warpriest", level = 5 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "all non-hostile creatures with 4 or fewer HD in a 30-ft.-radius spread" },
]
duration = "1 hour/level (D)"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes"
summary = { text = "Non-hostile creatures of up to 4 HD hurry to safety. You may name the place to go.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 4: Bard, Inquisitor, Mesmerist, Skald, Summoner, Unchained Summoner\
5: Arcanist, Cleric, Oracle, Psychic, Sorcerer, Warpriest, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 hour/level (D)
Saving throw: Will negates (harmless)
Spell resistance: yes
Targets: all non-hostile creatures with 4 or fewer HD in a 30-ft.-radius spread
Subschool: compulsion
Descriptors: fear, mind-affecting
:::

You send an empathic urge to seek safety both as fast as possible and in an orderly fashion, and to
remain in such secure locations for the duration of the spell. Targets with 5 or more Hit Dice are
unaffected. When you cast the spell, you can designate a fortified location - either general (such
as "indoors") or specific (such as "the local garrison") - for the targets to attempt to reach. If
you do not specify a location for the targets to retreat to, they attempt to find safety to the best
of their ability. Affected creatures defend themselves normally but attack only if provoked.
