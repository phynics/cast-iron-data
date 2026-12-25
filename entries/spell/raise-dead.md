+++
id = "ref/spell/raise-dead"
kind = "spell"
title = "Raise Dead"
aon = "SpellDisplay.aspx?ItemName=Raise%20Dead"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "raise_dead", path = "json/spells8.json" },
]
[[sources]]
publication = "core-rulebook"
page = "329"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["healing"]
levels = [
  { class = "Adept", level = 5 },
  { class = "Cleric", level = 5 },
  { class = "Oracle", level = 5 },
  { class = "Shaman", level = 6 },
  { class = "Spiritualist", level = 5 },
  { class = "Warpriest", level = 5 },
  { class = "Witch", level = 6 },
]
casting_time = "1 minute"
components = "V, S, DF, M (diamond worth 5,000 gp)"
range = "touch"
effects = [
  { label = "Target", value = "dead creature touched" },
]
duration = "instantaneous"
saving_throw = "none, see text"
spell_resistance = "yes (harmless)"
summary = { text = "Restores life to subject who died as long as one day/level ago.", publication = "core-rulebook", page = "228" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 5: Adept, Cleric, Oracle, Spiritualist, Warpriest\
6: Shaman, Witch
Casting time: 1 minute
Components: V, S, DF, M (diamond worth 5,000 gp)
Range: touch
Duration: instantaneous
Saving throw: none, see text
Spell resistance: yes (harmless)
Target: dead creature touched
Subschool: healing
:::

You restore life to a deceased creature. You can raise a creature that has been dead for no longer
than 1 day per caster level. In addition, the subject's soul must be free and willing to return. If
the subject's soul is not willing to return, the spell does not work; therefore, a subject that
wants to return receives no saving throw.

Coming back from the dead is an ordeal. The subject of the spell gains two permanent negative levels
when it is raised, just as if it had been hit by an energy-draining creature. Negative levels equal
to or greater than the creature's Hit Dice are instead applied as Constitution drain (if this would
reduce its Con to 0 or less, it can't be raised). A character who died with spells prepared has a
50% chance of losing any given spell upon being raised. A spellcasting creature that doesn't prepare
spells (such as a sorcerer) has a 50% chance of losing any given unused spell slot as if it had been
used to cast a spell.

A raised creature has a number of hit points equal to its current HD. Any ability scores damaged to
0 are raised to 1. Normal poison and normal disease are cured in the process of raising the subject,
but magical diseases and curses are not undone. While the spell closes mortal wounds and repairs
lethal damage of most kinds, the body of the creature to be raised must be whole. Otherwise, missing
parts are still missing when the creature is brought back to life. None of the dead creature's
equipment or possessions are affected in any way by this spell.

A creature who has been turned into an undead creature or killed by a death effect can't be raised
by this spell. Constructs, elementals, outsiders, and undead creatures can't be raised. The spell
cannot bring back a creature that has died of old age.
