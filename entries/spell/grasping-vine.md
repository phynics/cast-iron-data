+++
id = "ref/spell/grasping-vine"
kind = "spell"
title = "Grasping Vine"
aon = "SpellDisplay.aspx?ItemName=Grasping%20Vine"
source_ids = ["ultimate-wilderness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "grasping_vine", path = "json/spells5.json" },
]
access = [
  { who = "ref/race/vine-leshy", strength = "typical" },
]
[[sources]]
publication = "ultimate-wilderness"
page = "25"

[fields]
kind = "spell"
school = "transmutation"
levels = [
  { class = "Alchemist", level = 2 },
  { class = "Arcanist", level = 2 },
  { class = "Druid", level = 2 },
  { class = "Hunter", level = 2 },
  { class = "Investigator", level = 2 },
  { class = "Occultist", level = 2 },
  { class = "Ranger", level = 2 },
  { class = "Shaman", level = 2 },
  { class = "Sorcerer", level = 2 },
  { class = "Witch", level = 2 },
  { class = "Wizard", level = 2 },
]
casting_time = "1 standard action"
components = "V, S"
range = "personal"
effects = [
  { label = "Target", value = "you" },
]
duration = "1 minute/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "A 20-ft. vine delivers touch spells or does tasks. It can't wield weapons or threaten.", written = true }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 2: Alchemist, Arcanist, Druid, Hunter, Investigator, Occultist, Ranger, Shaman, Sorcerer, Witch, Wizard
Casting time: 1 standard action
Components: V, S
Range: personal
Duration: 1 minute/level (D)
Saving throw: none
Spell resistance: no
Target: you
:::

> _[Vine leshys](ref/race/vine-leshy) have access to the following spell._

You cause a long, thin vine to sprout from your body - typically from the center of your chest or
from the palm of an outstretched hand. As a standard action, you can direct the end of the vine to
move to any square within 20 feet of you and perform one of the following tasks: deliver a touch
spell that you cast after the vine has grown, pick up an unattended object weighing 20 pounds or
less, give a held object to another creature, attempt to disable a trap or lock using your Disable
Device modifier with a -2 penalty, or perform any other task that the GM deems reasonable. The vine
does not threaten squares and cannot make attacks of opportunity, nor can it wield weapons.
