+++
id = "ref/umr/psychic-magic"
kind = "rule"
title = "Psychic Magic"
source_ids = ["bestiary-5", "bestiary-6"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "psychic_magic", path = "json/umr.json" },
]
[[sources]]
publication = "bestiary-5"
page = "297"
[[sources]]
publication = "bestiary-6"
page = "296"

[fields]
kind = "list_row"
list = "universal_monster_rule"
summary = { text = "Casts listed psychic spells from a daily PE pool. DC 10 + PE spent + higher Cha or Int mod.", written = true }
+++

## Psychic Magic (Sp)

A creature with this ability can use the power of its mind to cast certain spells. Each spell cast
using psychic magic consumes an amount of psychic energy. The creature has a maximum amount of
psychic energy (PE) per day that refreshes after a night's rest. A creature with this ability can
cast any of the spells listed in this entry as long as it has enough psychic energy remaining to pay
the spell's PE cost. The DC for any of these spells is equal to 10 + the amount of psychic energy
used to cast the spell + the creature's Charisma or Intelligence modifier (whichever is higher). A
creature that gains access to [undercast spells](ref/rule/undercasting-spells) via this ability can
cast an undercast version of the spell by spending 1 PE fewer for each level lower that the spell is
cast. A psychic magic spell with a PE cost of 0 can be cast any number of times, and can be cast
even if the creature has 0 PE remaining. The psychic magic granted by this ability has the same
thought and emotion components as psychic spells. The monster can apply metamagic feats to these
spells by spending an amount of additional PE equal to the level increase of the metamagic feat and
by increasing the casting time as normal for spontaneously casting a metamagic spell. Because this
ability grants psychic spellcasting, it also allows the creature to use
[occult skill unlocks](ref/rule/occult-skill-unlocks).

**Format:** Psychic Magic (Sp) (CL 10th; concentration +14) 12
PE-[charm person](ref/spell/charm-person) (1 PE, DC 14), [disguise self](ref/spell/disguise-self) (2
PE), [mind thrust III](ref/spell/mind-thrust-3) (3 PE, DC 16),
[tower of iron will I](ref/spell/tower-of-iron-will-1) (5 PE)

**Location:** before [Spell-Like Abilities](ref/umr/spell-like-abilities)
