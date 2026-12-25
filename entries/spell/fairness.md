+++
id = "ref/spell/fairness"
kind = "spell"
title = "Fairness"
aon = "SpellDisplay.aspx?ItemName=Fairness"
source_ids = ["inner-sea-gods", "faiths-of-balance"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "fairness", path = "json/spells4.json" },
]
access = [
  { who = "ref/faith/abadar", strength = "common" },
]
[[sources]]
publication = "inner-sea-gods"
page = "233"
[[sources]]
publication = "faiths-of-balance"
page = "28"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["compulsion"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Cleric", level = 1 },
  { class = "Inquisitor", level = 2 },
  { class = "Oracle", level = 1 },
  { class = "Paladin", level = 2 },
  { class = "Warpriest", level = 1 },
]
casting_time = "1 round"
components = "V, S, DF"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one humanoid creature per level" },
]
duration = "1 minute/level"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Humanoids must trade fairly and stop unfair deals. Abadar's symbol marks those affected.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 1: Cleric, Oracle, Warpriest\
2: Inquisitor, Paladin
Casting time: 1 round
Components: V, S, DF
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 minute/level
Saving throw: Will negates
Spell resistance: yes
Target: one humanoid creature per level
Subschool: compulsion
Descriptors: mind-affecting
:::

Humanoid creatures affected by this spell must trade fairly with others to the best of their
knowledge. If they know the fair value (or even an estimated fair value) of a good or service, they
cannot participate in a trade if it would benefit one side unfairly, and must attempt to stop such
trades from occurring, preventing them from cheating another while under the influence of this
spell. The symbol of Abadar appears above the heads of those affected by this spell, making those
affected and unaffected by the spell immediately apparent.

> _This spell is associated with [Abadar](ref/faith/abadar)._

Some spells are more common among the worshipers of a god. Worshipers of a spell's associated deity
always treat the spell as common, and need not research it in order to prepare or learn it. This
spell is available to members of other faiths, though some temples or religious organizations may
proscribe the use of specific spells.
