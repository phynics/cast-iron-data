+++
id = "ref/spell/prismatic-spray/mythic"
kind = "rule"
title = "Prismatic Spray, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/prismatic-spray", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "104"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Blinds creatures of 12 HD or less; bull rushes all. Augmented, it becomes a line.", written = true }
+++

The spell automatically blinds creatures with up to 12 Hit Dice instead of 8 Hit Dice. Attempt one
[bull rush](ref/rule/bull-rush) combat maneuver and apply its results to each creature in the area.
Your CMB for this bull rush is equal to your caster level plus your Intelligence, Wisdom, or
Charisma modifier, whichever is highest. This bull rush doesn't provoke an attack of opportunity.

_Augmented (6th):_ If you expend two uses of mythic power, the area changes from a cone into a line.
Creatures in the line are struck by two beams (or three, if the creature rolls an 8 on the table).
The spell bypasses energy resistance and immunity.
