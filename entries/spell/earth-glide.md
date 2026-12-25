+++
id = "ref/spell/earth-glide"
kind = "spell"
title = "Earth Glide"
aon = "SpellDisplay.aspx?ItemName=Earth%20Glide"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "earth_glide", path = "json/spells13.json" },
]
access = [
  { who = "ref/race/svirfneblin", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "205"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["earth"]
levels = [
  { class = "Alchemist", level = 4 },
  { class = "Arcanist", level = 4 },
  { class = "Bloodrager", level = 4 },
  { class = "Druid", level = 4 },
  { class = "Hunter", level = 4 },
  { class = "Investigator", level = 4 },
  { class = "Red Mantis Assassin", level = 4 },
  { class = "Shaman", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 standard action"
components = "V, S"
range = "touch"
effects = [
  { label = "Target", value = "creature touched" },
]
duration = "1 round/level"
saving_throw = "Will negates (harmless)"
spell_resistance = "yes (harmless)"
summary = { text = "Target swims through earth and stone at 5 ft. It cannot pass through metal.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 4: Alchemist, Arcanist, Bloodrager, Druid, Hunter, Investigator, Red Mantis Assassin, Shaman, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S
Range: touch
Duration: 1 round/level
Saving throw: Will negates (harmless)
Spell resistance: yes (harmless)
Target: creature touched
Descriptors: earth
:::

> _[Svirfneblin](ref/race/svirfneblin) have access to the following spell._

The target can pass through stone, dirt, or almost any other sort of earth except metal as easily as
a fish swims through water, traveling at a speed of 5 feet. If protected against fire damage, it can
move through lava. This movement leaves behind no tunnel or hole, nor does it create any ripple or
other sign of its presence. It requires as much concentration as walking, so the subject can attack
or cast spells normally, but cannot charge or run. Casting move earth on an area containing the
target flings the target back 30 feet, stunning it for 1 round (DC 15 Fortitude negates). This spell
does not give the target the ability to breathe underground, so when passing through solid material,
the creature must hold its breath.
