+++
id = "ref/spell/hydraulic-torrent"
kind = "spell"
title = "Hydraulic Torrent"
aon = "SpellDisplay.aspx?ItemName=Hydraulic%20Torrent"
source_ids = ["advanced-players-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "hydraulic_torrent", path = "json/spells5.json" },
]
[[sources]]
publication = "advanced-players-guide"
page = "229"

[fields]
kind = "spell"
school = "evocation"
descriptors = ["water"]
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Bloodrager", level = 3 },
  { class = "Druid", level = 3 },
  { class = "Hunter", level = 3 },
  { class = "Magus", level = 3 },
  { class = "Sorcerer", level = 3 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 standard action"
components = "V, S"
range = "60 ft."
effects = [
  { label = "Area", value = "60-ft. line" },
]
duration = "instantaneous"
saving_throw = "none"
spell_resistance = "yes"
summary = { text = "Creates torrent of water that bull rushes any creature in its path.", publication = "advanced-players-guide", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: evocation
Level: 3: Arcanist, Bloodrager, Druid, Hunter, Magus, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: 60 ft.
Duration: instantaneous
Saving throw: none
Spell resistance: yes
Area: 60-ft. line
Descriptors: water
:::

You call forth a powerful stream of water that batters all creatures and obstacles in its path until
it strikes something it cannot push past. Against creatures and moveable objects this stream acts as
a bull rush. You can bull rush creatures of any size, not just those one size larger than your own.
Make a combat maneuver check and apply its results to each creature within the area. Your CMB for
this bull rush is equal to your caster level plus your Intelligence, Wisdom, or Charisma modifier,
whichever is highest. This bull rush does not provoke an attack of opportunity.

Against immovable objects this stream instead allows you to make a Strength check to destroy the
target. When attempting to break an object, the stream has an effective Strength equal to your
caster level plus the ability score modifier as above. The Break DC depends on the object you're
trying to break-see [Breaking Items](ref/rule/breaking-things).

Hydraulic torrent extinguishes any normal fires it encounters along its path. Magical fires are
unaffected.
