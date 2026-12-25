+++
id = "ref/spell/tar-ball"
kind = "spell"
title = "Tar Ball"
aon = "SpellDisplay.aspx?ItemName=Tar%20Ball"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "tar_ball", path = "json/spells10.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "243"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
]
casting_time = "1 standard action"
components = "V, S, M (a tiny ball of bitumen)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "ranged attack" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Burning tar harms target and penalizes its Dex.", publication = "ultimate-magic", page = "199" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Druid, Hunter
Casting time: 1 standard action
Components: V, S, M (a tiny ball of bitumen)
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous
Saving throw: none
Spell resistance: no
Effect: ranged attack
:::

You create a sticky ball of burning tar that you can hurl at your enemies as a ranged attack. If the
tar ball strikes, it deals 1d4 points of fire damage + your Strength modifier, and splashes the
target with hot, sticky tar. The tar deals 1d4 points of fire damage each round on the creature's
turn for the next 1d4 rounds and gives the target a -2 penalty to Dexterity for that duration. If
desired, the target can use a full-round action to attempt to extinguish or cool the tar before
taking this additional damage. Extinguishing or cooling the tar requires a DC 15 Reflex save or at
least 1 gallon of non-flammable liquid. Rolling on the ground provides the target a +2 bonus on the
save. Leaping into a lake or magically cooling the target automatically ends the effect.
