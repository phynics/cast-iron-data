+++
id = "ref/spell/gebs-hammer"
kind = "spell"
title = "Geb's Hammer"
aon = "SpellDisplay.aspx?ItemName=Geb%27s%20Hammer"
source_ids = ["inner-sea-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "gebs_hammer", path = "json/spells13.json" },
]
access = [
  { name = "Geb", strength = "common" },
]
[[sources]]
publication = "inner-sea-magic"
page = "55"

[fields]
kind = "spell"
school = "necromancy"
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (a leather glove coated in dried embalming herbs)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "sphere of undead remains composed of 3 or more destroyed undead" },
]
duration = "1 round/level"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Corpse hammer deals 1d6/3 levels (max 6d6). Needs three destroyed undead.", written = true }
+++

::: statblock
title = "Spell statistics"
School: necromancy
Level: 4: Arcanist, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S, M (a leather glove coated in dried embalming herbs)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 1 round/level
Saving throw: none
Spell resistance: yes
Effect: sphere of undead remains composed of 3 or more destroyed undead
:::

Centuries of war with Nex trained the necromancers of Geb to extract every last resource from the
mindless undead that make up most of Geb's rank-and-file troops.

When you cast this spell, you draw the remains of nearby destroyed undead together and fuse them
into a mass of flesh and bone you can then hurl at any foes within range. Three corpses within range
of the spell are required for the spell to function. Geb's hammer can be directed to attack one foe
within range per round as a move action. It uses your caster level as its base attack bonus,
modified by your Intelligence, Wisdom, or Charisma modifier (whichever one is highest). On a hit,
the corpse hammer deals 1d6 points of damage per three caster levels (to a maximum of 6d6 points of
damage).

Geb's hammer also has secondary effects based on the nature of the three bodies you use to create
it. If the majority used to create Geb's hammer (at least two) were skeletal, the jagged bits of
bone cause the corpse hammer to deal slashing damage and increase Geb's hammer's critical threat
range to 19-20. On the other hand, if the majority were fleshy (at least two), the increased mass
causes Geb's hammer to deal bludgeoning damage and increase its critical hit damage to ×3.

Undead that have been destroyed by positive energy or a similar effect that does not leave a corpse,
like a disintegrate spell, cannot be used to form Geb's hammer.
