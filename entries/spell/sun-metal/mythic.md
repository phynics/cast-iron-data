+++
id = "ref/spell/sun-metal/mythic"
kind = "rule"
title = "Sun Metal, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/sun-metal", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "109"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Weapon adds 1d6 fire damage and dazzles on a hit. A critical hit can also blind.", written = true }
+++

The additional damage dealt by the weapon increases to 1d6 points of fire damage. Any creature
struck by the weapon is dazzled for 1 round (no saving throw). On a critical hit, the target is
blinded for 1 round (Fortitude negates, DC equal to the DC of the spell).
