+++
id = "ref/eq-misc/poison-latch-needle"
kind = "item"
title = "Poison latch needle"
source_ids = ["black-markets"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "poison_latch_needle", path = "json/equipment_misc3.json" },
]
[[sources]]
publication = "black-markets"
page = "21"

[fields]
kind = "item"
category = "Miscellaneous Equipment"
price = "200 gp"
weight = "-"
+++

::: statblock
Price: 200 gp
Weight: -
Category: Adventuring Gear
:::

This delicate needle is attached to fine springs and a small reservoir that contracts on itself when
the trap is disturbed or grabbed, turning a minor prick into a painful injection. This trap is
normally hidden under door latches, drawer handles, and other small openings where it can deliver
any injury poison, destroying itself in the process. A roll of natural 1 on the skill check to
install the trap exposes its installer to the poison. A poison latch needle cannot be reused.

This can be crafted with a DC 20 Craft (traps) check.

::: statblock
title = "Poison Latch Needle Trap"
Type: mechanical
Perception: DC 20
Disable Device: DC 20
Effects:
Trigger: touch
Reset: none
Effect: Atk +5 melee (1 damage plus poison)
:::

By doubling the price of a mobile trap, the creator can increase its Perception DC, Disable Device
DC, or attack bonus by 5, or increase its Reflex save DC by 3. Portable traps can be set up in 10
minutes with a successful DC 15 Craft (traps) or DC 17 Disable Device check.
