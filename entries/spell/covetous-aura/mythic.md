+++
id = "ref/spell/covetous-aura/mythic"
kind = "rule"
title = "Covetous Aura, Mythic"
source_ids = ["mythic-origins"]
relations = [
  { kind = "addon", target = "ref/spell/covetous-aura", label = "mythic" },
]
[[sources]]
publication = "mythic-origins"
page = "12"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Copies two spells up to 5th level, then ends. Lasts 1 minute per level.", written = true }
+++

The duration of the covetous aura increases to 1 minute per level or until discharged. You may gain
the benefits of spells of 5th level or lower cast within the aura's area of effect. You can gain the
effects of two separate spells, after which the mythic covetous aura ends.

_Augmented (6th):_ If you expend two uses of mythic power, the duration increases to 10 minutes per
level or until discharged. You may gain the benefits of spells of 7th level or lower cast within the
aura's area of effect. When you gain the benefit of a spell, the original spell is immediately
targeted with a [greater dispel magic](ref/spell/dispel-magic-greater) spell at your caster level.
If the dispel check succeeds, the spell ends for any of the original recipients in the area of your
covetous aura.
