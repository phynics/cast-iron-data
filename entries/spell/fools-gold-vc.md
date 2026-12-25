+++
id = "ref/spell/fools-gold-vc"
kind = "spell"
title = "Fool's Gold (VC)"
aon = "SpellDisplay.aspx?ItemName=Fool%27s%20Gold%20%28VC%29"
source_ids = ["villain-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "fools_gold_vc", path = "json/spells13.json" },
]
[[sources]]
publication = "villain-codex"
page = "117"

[fields]
kind = "spell"
school = "illusion"
levels = [
  { class = "Arcanist", level = 1 },
  { class = "Bard", level = 1 },
  { class = "Medium", level = 1 },
  { class = "Mesmerist", level = 1 },
  { class = "Psychic", level = 1 },
  { class = "Skald", level = 1 },
  { class = "Sorcerer", level = 1 },
  { class = "Wizard", level = 1 },
]
casting_time = "1 standard action"
components = "V, S, M (a copper piece or silver piece)"
range = "touch"
effects = [
  { label = "Target", value = "objects touched" },
]
duration = "1 hour/level"
saving_throw = "none or Will disbelief (see text)"
spell_resistance = "no"
summary = { text = "Copper or silver seems to be gold, 1 gp/level. DC 25 Appraise reveals the trick.", written = true }
+++

::: statblock
title = "Spell statistics"
School: illusion
Level: 1: Arcanist, Bard, Medium, Mesmerist, Psychic, Skald, Sorcerer, Wizard
Casting time: 1 standard action
Components: V, S, M (a copper piece or silver piece)
Range: touch
Duration: 1 hour/level
Saving throw: none or Will disbelief (see text)
Spell resistance: no
Target: objects touched
:::

You can temporarily make copper or silver seem to be an equivalent amount of gold. The spell affects
1 gp/level worth of material (thus, at 3rd level, the spell affects up to 300 copper pieces, 30
silver pieces, or a copper or silver item worth no more than 3 gp). Coins increase in value as
normal for the new type of coinage. For items other than coins, some of the value of the item comes
from its craftsmanship, regardless of the metal used, so the value of the item seems to be 5 times
(for silver items) or 50 times (for copper items) its true value. Thus, a copper candlestick
originally worth 5 cp transformed by this spell appears to be worth 250 cp, or 2 gp and 5 sp. A
successful DC 25 Appraise check automatically detects the true nature of the coins or items.
Creatures inspecting or interacting with the coins or items can attempt a saving throw to disbelieve
the illusion.
