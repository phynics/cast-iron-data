+++
id = "ref/spell/gilded-whispers"
kind = "spell"
title = "Gilded Whispers"
aon = "SpellDisplay.aspx?ItemName=Gilded%20Whispers"
source_ids = ["pathfinder-society-field-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "gilded_whispers", path = "json/spells5.json" },
]
access = [
  { who = "ref/rule/aff-scholars", strength = "common" },
]
[[sources]]
publication = "pathfinder-society-field-guide"
page = "57"

[fields]
kind = "spell"
school = "divination"
levels = [
  { class = "Arcanist", level = 3 },
  { class = "Cleric", level = 4 },
  { class = "Oracle", level = 4 },
  { class = "Sorcerer", level = 3 },
  { class = "Warpriest", level = 4 },
  { class = "Wizard", level = 3 },
]
casting_time = "1 round"
components = "V, S, M (100 gp of powdered gemstones)"
range = "touch"
effects = [
  { label = "Target", value = "a gold or platinum coin" },
]
duration = "1 day/level (D)"
saving_throw = "Will negates (object)"
spell_resistance = "yes (object)"
summary = { text = "Use a coin as a target for scrying to eavesdrop. The coin is hard to detect by magic.", written = true }
+++

::: statblock
title = "Spell statistics"
School: divination
Level: 3: Arcanist, Sorcerer, Wizard\
4: Cleric, Oracle, Warpriest
Casting time: 1 round
Components: V, S, M (100 gp of powdered gemstones)
Range: touch
Duration: 1 day/level (D)
Saving throw: Will negates (object)
Spell resistance: yes (object)
Target: a gold or platinum coin
:::

Developed by priests of Abadar to catch thieves and skimmers, gilded whispers later spread to other
faiths and was adapted to the arcane arts through the combined efforts of Aram Zey and Kreighton
Shaine. Pathfinders most commonly use this spell to track bribes and illicit purchases back to their
ultimate source, especially when they suspect the influence of
[Aspis Consortium](ref/rule/aff-profiteers) agents.

Gilded whispers allows you to use a single coin as a conduit for an eavesdropping spell. When you
use a divination (scrying) spell or item, such as clairvoyance/clairaudience, scrying, or a crystal
ball, you can choose to target a coin you have affected with gilded whispers instead of a creature
or location (even if you would not otherwise be able to target an object), though any range limits
on the scrying effect still apply. If the coin is held or carried by a creature, its owner receives
any applicable saving throw against the effect. The caster of gilded whispers treats the coin as a
familiar subject. The residual psychic impressions left upon the coin by other handlers help mask
this dweomer from detection, protecting gilded whispers against location by detect magic, arcane
sight, and similar effects unless the latter spell's caster succeeds on a caster level check (1d20 +
caster level) against a DC of 11 + the caster level of the spellcaster who cast gilded whispers. The
scrying sensor created by using a divination (scrying) spell to observe or listen to the coin's
surroundings can be detected as normal.
