+++
id = "ref/inquisition/restoration"
kind = "class_option"
title = "Restoration"
source_ids = ["magical-marketplace"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "restoration", path = "json/class_ability_inquisitions.json" },
]
[[sources]]
publication = "magical-marketplace"
page = "10"

[fields]
kind = "class_option"
group = "inquisition"
features = [
  { anchor = "mend-the-broken" },
  { anchor = "cleanse-impurity", level = 8 },
]
+++

**Deities:** [Desna](ref/faith/desna), [Irori](ref/faith/irori), [Sarenrae](ref/faith/sarenrae),
[Shelyn](ref/faith/shelyn).

### Granted Powers

You are a healer, not just of people but also of sacred sites tainted by enemies of your faith.

## Mend the Broken (Su) {#mend-the-broken}

You can touch an object or creature as a standard action, healing it of 1d4 points of damage +
[1 for every 2 inquisitor levels](ref/misc/fractions-and-rounding) you possess. You can use this
ability only on a broken object or a creature with fewer than half its maximum hit points. You can
use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Cleanse Impurity (Su) {#cleanse-impurity}

At 8th level, choose an alignment (chaotic, evil, good, or lawful) that is opposite to one axis of
your own. Once chosen, this cannot be changed. Add your Wisdom bonus on caster level checks to
overcome the [spell resistance](ref/rule/spell-resistance) of creatures with the chosen alignment
subtype; dispel effects with the chosen alignment descriptor; and remove curses, diseases, and
poisons. A neutral inquisitor gains only the bonus on caster level checks to remove curses,
diseases, and poisons.
