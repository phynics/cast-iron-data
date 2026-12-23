+++
id = "ref/arc-witch/vellemancer"
kind = "archetype"
title = "Vellemancer"
source_ids = ["blood-of-the-coven"]
relations = [
  { kind = "archetype", target = "ref/class/witch" },
]
[[sources]]
publication = "blood-of-the-coven"
page = "17"

[fields]
kind = "archetype"
features = [
  { anchor = "keen-counselor" },
  { anchor = "invested-hex", level = 2 },
  { anchor = "wishgranter", level = 6 },
  { anchor = "expanded-wishgranter", level = 8 },
]
trades = [
  { alters = "Class skills", feature = "class-skills", by = ["keen-counselor"] },
  { replaces = "Hex normally gained at 2nd level", feature = "hex", levels = [2], by = ["invested-hex"] },
  { replaces = "Hex gained at 6th level", feature = "hex", levels = [6], by = ["wishgranter"] },
  { replaces = "Hex normally gained at 8th level", feature = "hex", levels = [8], by = ["expanded-wishgranter"] },
]
+++

While the popular stereotype envisions witches as wicked spellcasters sowing misery, many people
turn to the arcane to heal others and better the world. The vellemancer is a guide, using her
witchcraft to empower and teach others. She rarely dispenses every gift a needy soul asks, but she
instead offers the advice, opportunities, and tools people require to achieve their own dreams.

## Keen Counselor {#keen-counselor}

The vellemancer is a guide and counselor. She adds Diplomacy and Sense Motive to her list of class
skills. If her alignment becomes evil, she loses access to all the unique abilities provided by this
archetype.

This alters the witch's class skills.

## Invested Hex (Su) {#invested-hex}

At 2nd level, a vellemancer learns to invest magical aid into a willing creature. Each day, she can
implant a number of hexes equal to half her witch level (minimum 1) plus her Intelligence bonus, if
any. A creature can have only one hex implanted at a time; implanting a new hex ends the previous
one, but the witch still loses the use of the ability she spent on the previous hex. Only beneficial
hexes that can affect another creature can be implanted, and this counts against the uses per day of
hexes with limited uses per day or per creature.

To implant a hex, the vellemancer takes a standard action and touches a willing creature. She can
activate the hex as a free action, or it can activate automatically when a single predetermined
condition (chosen when the hex is implanted) is met. The subject must be within medium range (100
feet + 10 feet per level) for the witch to trigger the hex, but a predetermined condition can
activate the hex regardless of range. An implanted hex lasts until the next time the witch regains
her spells. Once triggered, it is no longer implanted and cannot be triggered again.

This replaces the hex normally gained at 2nd level.

## Wishgranter (Su) {#wishgranter}

Beginning at 6th level, a vellemancer can borrow mental strength from others’ hopes and dreams to
empower her spellcasting. A creature can make a wish as a free action at any time, even during the
vellemancer’s turn. The vellemancer must be able to hear and understand a wish to use it as a spell
component. A spell that doesn’t normally have a verbal component gains one when cast using this
ability. A wish need not mention a specific spell, but it must describe an outcome that can be
accomplished by casting a spell the vellemancer knows. For example, a wish to be more likable could
provide the verbal component for _alter self_, _eagle’s splendor_, or _baleful polymorph_, depending
on the result.

When using a creature’s wish as a verbal component in this way, the vellemancer gains a +1 bonus to
her caster level, but she cannot include herself as a target of such a spell. She can be affected by
such a spell if it affects an area rather than one or more targets. The vellemancer is not compelled
to grant a creature’s wish. Once she grants a creature’s wish using this ability, she cannot use
this ability to grant that creature any further wishes for 24 hours.

This replaces the hex gained at 6th level.

## Expanded Wishgranter (Su) {#expanded-wishgranter}

At 8th level, the vellemancer adds the following spells to her familiar for free: _bear’s
endurance_, _bull’s strength_, _cat’s grace_, _eagle’s splendor_, _fox’s cunning_, and _owl’s
wisdom_. She can cast these spells only as part of her wishgranter ability, but she can sacrifice
any prepared spell of 2nd level or lower to spontaneously cast one of them.

This replaces the hex normally gained at 8th level.
