+++
id = "ref/spell/marks-of-forbiddance"
kind = "spell"
title = "Marks Of Forbiddance"
aon = "SpellDisplay.aspx?ItemName=Marks%20Of%20Forbiddance"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "marks_of_forbiddance", path = "json/spells6.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "232"

[fields]
kind = "spell"
school = "abjuration"
descriptors = ["mind-affecting"]
levels = [
  { class = "Paladin", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Targets", value = "one enemy and one ally" },
]
duration = "1 round/level"
saving_throw = "Will negates, see text"
spell_resistance = "yes"
summary = { text = "Makes 2 creatures pass Will saves in order to attack each other.", publication = "advanced-players-guide", page = "197" }
+++

::: statblock
title = "Spell statistics"
School: abjuration
Level: 3: Paladin
Casting time: 1 standard action
Components: V, S
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: Will negates, see text
Spell resistance: yes
Targets: one enemy and one ally
Descriptors: mind-affecting
:::

Marks of Forbiddance magically brand two creatures, preventing them from committing violence against
one another. When you cast this spell choose one enemy and one ally within range. Both targets
become branded with the sigil of forbiddance. Until the end of the spell's duration, in order for
the two targets to attack one another, even with a targeted spell, each attacker must attempt a Will
save. If the save succeeds, that target can attack the other normally. If the save fails, the target
can't follow through with the attack and the action is lost. This spell does not prevent the targets
from attacking each other with area of effect spells or abilities.
