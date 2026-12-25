+++
id = "ref/spell/vile-dog-transformation"
kind = "spell"
title = "Vile Dog Transformation"
aon = "SpellDisplay.aspx?ItemName=Vile%20Dog%20Transformation"
source_ids = ["horror-adventures"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "vile_dog_transformation", path = "json/spells11.json" },
]
[[sources]]
publication = "horror-adventures"
page = "130"

[fields]
kind = "spell"
school = "transmutation"
subschools = ["polymorph"]
descriptors = ["evil"]
levels = [
  { class = "Antipaladin", level = 3 },
  { class = "Arcanist", level = 5 },
  { class = "Cleric", level = 5 },
  { class = "Druid", level = 5 },
  { class = "Hunter", level = 5 },
  { class = "Oracle", level = 5 },
  { class = "Shaman", level = 5 },
  { class = "Sorcerer", level = 5 },
  { class = "Warpriest", level = 5 },
  { class = "Witch", level = 5 },
  { class = "Wizard", level = 5 },
]
casting_time = "10 minutes"
components = "V, S, M (a strip of leather)"
range = "touch"
effects = [
  { label = "Target", value = "one or more dogs touched" },
]
duration = "1 hour/level"
saving_throw = "Will negates (see text)"
spell_resistance = "no"
summary = { text = "Transform ordinary dogs into fiendish minions.", publication = "horror-adventures", page = "99" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Antipaladin\
5: Arcanist, Cleric, Druid, Hunter, Oracle, Shaman, Sorcerer, Warpriest, Witch, Wizard
Casting time: 10 minutes
Components: V, S, M (a strip of leather)
Range: touch
Duration: 1 hour/level
Saving throw: Will negates (see text)
Spell resistance: no
Target: one or more dogs touched
Subschool: polymorph
Descriptors: evil
:::

You transform one or more dogs into evil, monstrous creatures. Each dog can attempt a Will save to
negate the transformation, but if the dog trusts you (it has been trained by you for a purpose, or
has been in your care for at least 30 days and generally treated well), it takes a -4 penalty on
this saving throw. Each transformed dog has the same stats as a hell hound except that it doesn't
have fire immunity and cold vulnerability and instead has acid, cold, and fire resistance 5.
Additionally, each transformed dog deals an extra 1d6 points of acid damage with its bite attack
(instead of fire damage), and its breath weapon is replaced with a vaporous cloud that spreads out
in front of the creature in a 10-foot cone, dealing 2d4 points of acid damage. The creature can't
understand Infernal but understands any languages you know. The dog is normally neutral evil, but is
chaotic evil if you are chaotic or lawful evil if you are lawful.

For every 3 caster levels you have, you can transform one dog (to a maximum of five dogs at 15th
level). At the end of the spell's duration, the dogs immediately dissolve into a stinking pile of
gore and bones.

You can command the creature in the same way you would a creature you summoned via a summon monster
spell. If you buy dogs to use with this spell, they cost 15 gp for a lap dog, 25 gp for a guard dog,
or 150 gp for a riding dog. Any kind of dog can be transformed by this spell and has the same
statistics.
