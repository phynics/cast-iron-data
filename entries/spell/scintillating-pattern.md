+++
id = "ref/spell/scintillating-pattern"
kind = "spell"
title = "Scintillating Pattern"
aon = "SpellDisplay.aspx?ItemName=Scintillating%20Pattern"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "scintillating_pattern", path = "json/spells8.json" },
]
[[sources]]
publication = "core-rulebook"
page = "336"

[fields]
kind = "spell"
school = "illusion"
subschools = ["pattern"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 8 },
  { class = "Psychic", level = 8 },
  { class = "Sorcerer", level = 8 },
  { class = "Wizard", level = 8 },
]
casting_time = "1 standard action"
components = "V, S, M (a crystal prism)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "colorful lights in a 20-ft.-radius spread" },
]
duration = "concentration + 2 rounds"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Twisting colors confuse, stun, or render unconscious.", publication = "core-rulebook", page = "238" }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 8: Arcanist, Psychic, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (a crystal prism)
Range: close (25 ft. + 5 ft./2 levels)
Duration: concentration + 2 rounds
Saving throw: none
Spell resistance: yes
Effect: colorful lights in a 20-ft.-radius spread
Subschool: pattern
Descriptors: mind-affecting
:::

A twisting pattern of coruscating colors weaves through the air, affecting creatures within. The
spell affects a total number of HD of creatures equal to your caster level (maximum 20). Creatures
with the fewest HD are affected first, and among creatures with equal HD, those who are closest to
the spell's point of origin are affected first. HD that are not sufficient to affect a creature are
wasted. The spell affects each subject according to its HD.

_6 or less:_ Unconscious for 1d4 rounds, then stunned for 1d4 rounds, and then confused for 1d4
rounds. (Treat an unconscious result as stunned for nonliving creatures.)

_7 to 12:_ Stunned for 1d4 rounds, then confused for an additional 1d4 rounds.

_13 or more:_ Confused for 1d4 rounds.

Sightless creatures are not affected by scintillating pattern.
