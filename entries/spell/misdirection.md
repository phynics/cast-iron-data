+++
id = "ref/spell/misdirection"
kind = "spell"
title = "Misdirection"
aon = "SpellDisplay.aspx?ItemName=Misdirection"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "misdirection", path = "json/spells14.json" },
]
[[sources]]
publication = "core-rulebook"
page = "314"

[fields]
kind = "spell"
school = "illusion"
subschools = ["glamer"]
levels = [
  { class = "Arcanist", level = 2 },
  { class = "Bard", level = 2 },
  { class = "Medium", level = 2 },
  { class = "Mesmerist", level = 2 },
  { class = "Occultist", level = 2 },
  { class = "Psychic", level = 2 },
  { class = "Red Mantis Assassin", level = 2 },
  { class = "Skald", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Spiritualist", level = 2 },
  { class = "Summoner", level = 2 },
  { class = "Unchained Summoner", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one creature or object, up to a 10-ft. cube in size" },
]
duration = "1 hour/level"
saving_throw = "none or Will negates; see text"
spell_resistance = "no"
summary = { text = "Misleads divinations for one creature or object.", publication = "core-rulebook", page = "224" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 2: Arcanist, Bard, Medium, Mesmerist, Occultist, Psychic, Red Mantis Assassin, Skald, Sorcerer, Spiritualist, Summoner, Unchained Summoner, Wizard
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 hour/level
Saving throw: none or Will negates; see text
Spell resistance: no
Target: one creature or object, up to a 10-ft. cube in size
Subschool: glamer
:::

By means of this spell, you misdirect the information from divination spells that reveal auras
([detect evil](ref/spell/detect-evil), [detect magic](ref/spell/detect-magic),
[discern lies](ref/spell/discern-lies), and the like). On casting the spell, you choose another
object within range. For the duration of the spell, the subject of misdirection is detected as if it
were the other object. Neither the subject nor the other object gets a saving throw against this
effect. Detection spells provide information based on the second object rather than on the actual
target of the detection unless the caster of the detection succeeds on a Will save. For instance,
you could make yourself detect as a tree if one were within range at casting: not evil, not lying,
not magical, neutral in alignment, and so forth. This spell does not affect other types of
divination magic ([augury](ref/spell/augury), [detect thoughts](ref/spell/detect-thoughts),
[clairaudience/clairvoyance](ref/spell/clairaudience-clairvoyance), and the like).
