+++
id = "ref/spell/protection-from-arrows/mythic"
kind = "rule"
title = "Protection from Arrows, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/protection-from-arrows", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "104"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "DR 15/magic; a fully stopped shot flies back. Stops 15 per level (max 150).", written = true }
+++

The [damage reduction](ref/rule/damage-reduction) increases to 15/magic. The maximum damage
prevented by the spell increases to 15 points per caster level (maximum 150 points). If the spell
prevents all damage from a ranged weapon attack, it turns the projectile or weapon back on the
attacker, using the same attack roll result. If the attacker is also protected by mythic protection
from arrows and its spell completely prevents the damage from the rebounded attack, the weapon or
projectile is destroyed.
