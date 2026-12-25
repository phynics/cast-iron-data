+++
id = "ref/feat/mask-focus"
kind = "feat"
title = "Mask Focus"
aon = "FeatDisplay.aspx?ItemName=Mask%20Focus"
source_ids = ["adventurers-guide", "arcane-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "mask_focus", path = "json/feat10.json" },
]
access = [
  { who = "ref/rule/aff-i-school", strength = "typical" },
]
[[sources]]
publication = "adventurers-guide"
page = "124"
[[sources]]
publication = "arcane-anthology"
page = "14"

[fields]
kind = "feat"
prerequisites = "Extend Spell, Nameless One, ability to cast 3rd-level arcane spells."
prerequisite_feats = ["ref/feat/extend-spell", "ref/feat/nameless-one"]
benefit = "While you're benefiting from the Nameless One feat, the mask you wear to gain the benefits of that feat satisfies the focus component of any spell you cast that requires a mask (such as mask from divination). In addition, once per day you can apply the Extend Spell metamagic feat to an arcane spell without increasing the spell's level by adding your mask as a focus component. When Extend Spell is applied in this manner, its increase to duration applies only to effects that target you; other creatures use the spell's normal duration. For example, if you use this ability with the haste spell, the spell's effects last twice as long for you, but not for any other creature that you target with the spell."
+++

You can use your mask as an additional focus for your arcane spells, enhancing their power.\
**Prerequisites:** [Extend Spell](ref/feat/extend-spell), [Nameless One](ref/feat/nameless-one),
ability to cast 3rd-level arcane spells.\
**Benefit:** While you're benefiting from the Nameless One feat, the mask you wear to gain the
benefits of that feat satisfies the focus component of any spell you cast that requires a mask (such
as [mask from divination](ref/spell/mask-from-divination)). In addition, once per day you can apply
the Extend Spell metamagic feat to an arcane spell without increasing the spell's level by adding
your mask as a focus component. When Extend Spell is applied in this manner, its increase to
duration applies only to effects that target you; other creatures use the spell's normal duration.
For example, if you use this ability with the [haste](ref/spell/haste) spell, the spell's effects
last twice as long for you, but not for any other creature that you target with the spell.
