+++
id = "ref/spell/darkness/mythic"
kind = "rule"
title = "Darkness, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/darkness", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "90"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Darkness hampers darkvision; -2 on fear saves. Non-mythic light cannot brighten it.", written = true }
+++

The illumination level in the area drops to darkness regardless of the existing lighting conditions.
Non-mythic spells and effects can't increase the light level in the area. Creatures with
[darkvision](ref/rule/darkvision) and the power to see in darkness have difficulty seeing through
this darkness, and can see as well as a human can in dim light. Creatures in the area of darkness
take a -2 penalty on saves against fear.
