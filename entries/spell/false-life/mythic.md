+++
id = "ref/spell/false-life/mythic"
kind = "rule"
title = "False Life, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/false-life", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "93"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Temporary hp become 2d8 + 2/level (max +20). Dismiss to block Str, Dex, Con damage.", written = true }
+++

The temporary hit points gained increase to 2d8 + 2 per caster level (maximum +20). As an immediate
action, you can dismiss the remaining duration of the spell to prevent 1 point of Strength,
Dexterity, or Constitution damage per 10 temporary hit points remaining from the spell. This takes
effect after the attack hits you and the damage is rolled, but before you take the damage. For
example, if you have 22 temporary hit points from mythic false life and a wyvern stings you for 3
points of Constitution damage, you can dismiss the spell to prevent 2 points of Constitution damage
from that attack.
