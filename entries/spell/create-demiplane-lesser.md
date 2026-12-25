+++
id = "ref/spell/create-demiplane-lesser"
kind = "spell"
title = "Lesser Create Demiplane"
aon = "SpellDisplay.aspx?ItemName=Create%20Demiplane%2C%20Lesser"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "create_demiplane_lesser", path = "json/spells12.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "214"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["creation"]
levels = [
  { class = "Arcanist", level = 7 },
  { class = "Cleric", level = 7 },
  { class = "Occultist", level = 5 },
  { class = "Oracle", level = 7 },
  { class = "Psychic", level = 7 },
  { class = "Sorcerer", level = 7 },
  { class = "Summoner", level = 5 },
  { class = "Unchained Summoner", level = 6 },
  { class = "Witch", level = 7 },
  { class = "Wizard", level = 7 },
]
casting_time = "2 hours"
components = "V, S, F (a forked metal rod worth at least 500 gp)"
range = "0 ft."
effects = [
  { label = "Effect", value = "extradimensional demiplane, up to three 10-ft. cubes/level (S)" },
]
duration = "1 day/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Create your own demiplane.", publication = "ultimate-magic", page = "198" }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 5: Occultist, Summoner\
6: Unchained Summoner\
7: Arcanist, Cleric, Oracle, Psychic, Sorcerer, Witch, Wizard
Casting time: 2 hours
Components: V, S, F (a forked metal rod worth at least 500 gp)
Range: 0 ft.
Effect: extradimensional demiplane, up to three 10-ft. cubes/level (S)
Duration: 1 day/level
Saving throw: none
Spell resistance: no
Subschool: creation
:::

You create a small, finite demiplane. You must be on the Astral or Ethereal Plane or on a plane that
has access to one of those planes (such as the Material Plane) to cast this spell.

When you cast the spell, you decide whether the demiplane is within the Astral or the Ethereal
Plane. It is filled with air or water (decided by you). The plane is generally flat and featureless,
such as an earth, stone, water, or wood floor. The "walls" and "ceiling" of the plane may appear
like solid earth, stone, wood, or water, or they may end in mist, a featureless void, or a similar
unreal-looking border. The plane's environmental conditions are those of a temperate spring day on
the Material Plane. You determine the plane's light level (bright, normal, dim, or darkness), which
affects the entire plane.

There are no native creatures or plants on this plane, though you may bring some there (if the
plane's light is bright or normal, it counts as sunlight for growing plants). The environment of the
plane counts as normal terrain for the purpose of effects that target earth, stone, wood, and so on.
For example, you could use move earth to create a hill or wall of stone to create a barricade.

When you finish casting this spell, you may bring yourself and up to seven other creatures to the
plane automatically by joining hands in a circle. The demiplane is another plane of existence, and
therefore is outside the range of any spell or ability that cannot affect or reach other planes.
Creatures can only enter the plane by the use of planar travel magic such as astral projection,
etherealness, or plane shift. You are considered "very familiar" with your entire demiplane.

As a standard action, you may eject a creature from your demiplane. The creature may resist with a
Will saving throw. An ejected creature goes to the closest plane to your demiplane (usually the
Astral Plane or the Ethereal Plane, but if you cast this spell on the Material Plane, the creature
is sent to the Material Plane). When the spell ends, the plane dissolves, and all creatures in the
plane are ejected in this manner with no saving throw. The plane cannot be dispelled, but a creature
on the plane can destroy it by using [limited wish](ref/spell/limited-wish),
[mage's disjunction](ref/spell/mages-disjunction), [miracle](ref/spell/miracle), or
[wish](ref/spell/wish) and making a successful dispel check.

If you are within the demiplane, you can add to its area by casting the spell again. Alternatively,
you may cast this spell again to reset the duration of an existing area to that of your latest
casting. If the duration on one area of the demiplane ends and other parts remain, creatures in the
expiring area are shunted to remaining areas. If a collapsing portion of the demiplane would leave
one section cut off from other sections of the demiplane (for example, if there were three areas
connected in a straight line and the center part expired), the stranded sections count as separate
demiplanes under your control. You may reconnect these stranded sections by casting the spell again
to create a linked area between the two.

You can make this spell permanent with the [permanency](ref/spell/permanency) spell, at a cost of
17,500 gp. If you have cast create lesser demiplane multiple times to enlarge the demiplane, each
casting's area requires its own permanency spell.
