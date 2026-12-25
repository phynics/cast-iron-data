+++
id = "ref/spell/invert-giant"
kind = "rule"
title = "Invert Giant"
source_ids = ["pathfinder-136-temple-of-the-peacock-spirit"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "invert_giant", path = "json/occult_rituals.json" },
]
[[sources]]
publication = "pathfinder-136-temple-of-the-peacock-spirit"
page = "77"

[fields]
kind = "list_row"
list = "ritual"
summary = { text = "Transform a helpless giant into an inverted giant. Also deals 1d6 damage per level.", written = true }
+++

**School** transmutation; **Level** 5\
**Casting Time** 50 minutes\
**Components** V, S, SC (up to the Intelligence modifier of the primary caster)\
**Skill Checks** Heal DC 29, 2 successes; Knowledge (arcana) DC 29, 3 successes\
**Range** close (25 ft. + 5 ft./character level of the primary caster)\
**Target** one helpless, living giant\
**Duration** instantaneous; see text\
**Saving Throw** Fortitude negates; **SR** no\
**Backlash** The primary caster takes 1d4 points of Constitution damage and becomes fatigued.\
**Failure** All casters gain 1 permanent negative level, are exhausted, and cannot recover from this
exhaustion until the negative level is removed. Additionally, the target is no longer helpless,
automatically breaking free from whatever physical or magical constraints bind it, if any.

### Effect

As the primary caster traces warped runes in the air, this ritual twists and reshapes the target
giant with arcane energies and etches runes into the giant's flesh. This agonizing process deals the
giant 1d6 points of damage per character level of the primary caster. Upon completion of the ritual,
the giant must succeed at Fortitude save or be transformed into an
[inverted giant](ref/monster/inverted-giant). If the giant succeeds at the save, it takes a
cumulative -2 penalty on its Fortitude saves against this ritual for the next week.
