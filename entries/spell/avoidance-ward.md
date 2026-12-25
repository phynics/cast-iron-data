+++
id = "ref/spell/avoidance-ward"
kind = "rule"
title = "Avoidance Ward"
source_ids = ["occult-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "avoidance_ward", path = "json/occult_rituals.json" },
]
[[sources]]
publication = "occult-adventures"
page = "209"

[fields]
kind = "list_row"
list = "ritual"
summary = { text = "Bar one favored enemy type from a dungeon door. No save or SR for the barred type.", written = true }
+++

**School** enchantment (compulsion); **Level** 4\
**Casting Time** 40 minutes\
**Components** V, M (a piece of rowan wood charcoal), F (a small silver mirror worth 50 gp)\
**Skill Checks** Knowledge (dungeoneering) DC 30, 3 successes; Spellcraft DC 30, 1 success\
**Range** touch\
**Target** one dungeon door\
**Duration** 8 hours\
**Saving Throw** Will negates (harmless, object); **SR** yes (harmless, object)\
**Backlash** The caster takes 4d6 points of damage.\
**Failure** The target door swings open and cannot be closed by the caster by any means short of a
[limited wish](ref/spell/limited-wish) for 24 hours.

### Effect

The caster begins by placing a mirror on one side of the door and writing occult symbols on the
other side of the door that conform to one type or subtype of creature on the ranger's
[favored enemy](ref/ability/favored-enemy) list. Upon completion of the ritual, creatures of the
chosen type or subtype cannot open, touch, or even magically manipulate the door by any means (with
no save or [spell resistance](ref/rule/spell-resistance) applicable). A dungeon door can have only
one avoidance ward at a time.
