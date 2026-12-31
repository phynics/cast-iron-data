+++
id = "ref/spell/awaken"
kind = "spell"
title = "Awaken"
aon = "SpellDisplay.aspx?ItemName=Awaken"
source_ids = ["core-rulebook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "awaken", path = "json/spells.json" },
]
[[sources]]
publication = "core-rulebook"
page = "245"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Druid", level = 5 },
  { class = "Hunter", level = 5 },
  { class = "Shaman", level = 6 },
]
casting_time = "24 hours"
components = "V, S, DF, M (herbs and oils worth 2,000 gp)"
range = "touch"
effects = [
  { label = "Target", value = "animal or tree touched" },
]
duration = "instantaneous"
saving_throw = "Will negates"
spell_resistance = "yes"
summary = { text = "Animal or tree gains human intellect.", publication = "core-rulebook", page = "230" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 5: Druid, Hunter\
6: Shaman
Casting time: 24 hours
Components: V, S, DF, M (herbs and oils worth 2,000 gp)
Range: touch
Duration: instantaneous
Saving throw: Will negates
Spell resistance: yes
Target: animal or tree touched
:::

You awaken a tree or animal to human-like sentience. To succeed, you must make a Will save (DC 10 +
the animal's current HD, or the HD the tree will have once awakened). The awakened animal or tree is
friendly toward you. You have no special empathy or connection with a creature you awaken, although
it serves you in specific tasks or endeavors if you communicate your desires to it. If you cast
awaken again, any previously awakened creatures remain friendly to you, but they no longer undertake
tasks for you unless it is in their best interests.

An awakened tree has characteristics as if it were an
[animated object](ref/monster/animated-object), except that it gains the plant type and its
Intelligence, Wisdom, and Charisma scores are each 3d6. An awakened plant gains the ability to move
its limbs, roots, vines, creepers, and so forth, and it has senses similar to a human's.

An awakened animal gets 3d6 Intelligence, +1d3 Charisma, and +2 HD. Its type becomes magical beast
(augmented animal). An awakened animal can't serve as an animal companion, familiar, or special
mount.

An awakened tree or animal can speak one language that you know, plus one additional language that
you know per point of Intelligence bonus (if any). This spell does not function on an animal or
plant with an Intelligence greater than 2.
