+++
id = "ref/spell/ghost-brand"
kind = "spell"
title = "Ghost Brand"
aon = "SpellDisplay.aspx?ItemName=Ghost%20Brand"
source_ids = ["ultimate-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "ghost_brand", path = "json/spells13.json" },
]
[[sources]]
publication = "ultimate-intrigue"
page = "215"

[fields]
kind = "spell"
school = "transmutation"
descriptors = ["shadow"]
levels = [
  { class = "Bard", level = 4 },
  { class = "Occultist", level = 3 },
  { class = "Skald", level = 4 },
  { class = "Spiritualist", level = 4 },
  { class = "Witch", level = 4 },
]
casting_time = "1 standard action"
components = "V, S, M (a branding iron and a strip of white silk worth 10 gp)"
range = "touch"
effects = [
  { label = "Target", value = "one willing creature and one object touched" },
]
duration = "1 day/level (D)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Allow an item to transform into a brand and back.", publication = "ultimate-intrigue", page = "193" }
+++

::: statblock
title = "Spell statistics"
School: transmutation
Level: 3: Occultist\
4: Bard, Skald, Spiritualist, Witch
Casting time: 1 standard action
Components: V, S, M (a branding iron and a strip of white silk worth 10 gp)
Range: touch
Duration: 1 day/level (D)
Saving throw: none
Spell resistance: no
Target: one willing creature and one object touched
Descriptors: shadow
:::

Sources differ on the casting time: the book prints 10 minutes, the Archives of Nethys 1 standard
action.

You alter the fundamental substance of a single object up to 2 cubic feet per level in size and at
least one size category smaller than the target creature, causing it to become shadowy and
intangible, as though made out of quasi-real shadowstuff. You link the intangible item to the
target's flesh by making a brand shaped like the item on the target's skin. The intangible item
merges with the target's flesh and is contained within the target's body, moving with the target
wherever it goes. The creature can retrieve the item or reabsorb it as a full-round action, and can
do so as many times as it wants. When worn or wielded by the target, the item regains its solidity
and functions normally, though the target can't drop or remove the item (other than by using the
full-round action), nor can it be disarmed or stolen. If the item is destroyed, the spell ends. If
the ghost brand spell is dispelled while the object is inside the target's body, the object bursts
out of the target's flesh, dealing 3d6 points of piercing and slashing damage to the target that
bypasses DR, as well as 1d6 points of bleed damage.
