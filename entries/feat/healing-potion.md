+++
id = "ref/feat/healing-potion"
kind = "feat"
title = "Healing Potion"
aon = "FeatDisplay.aspx?ItemName=Healing%20Potion"
source_ids = ["potions-and-poisons"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "healing_potion", path = "json/feat08.json" },
]
[[sources]]
publication = "potions-and-poisons"
page = "16"

[fields]
kind = "feat"
prerequisites = "Brew Potion, ability to cast cure serious wounds."
prerequisite_feats = ["ref/feat/brew-potion"]
benefit = "When you brew a potion, you can add the effects of one of the following spells to the potion's effects: cure light wounds, cure moderate wounds, or *cure serious wounds.* When imbibed, the potion has the effect of both the chosen *cure* spell and the spell used to brew the potion. When brewing the potion, you must expend both spells as though you were creating two separate potions. Due to the intricacies of making such a carefully blended potion, you must use particularly fine and rare ingredients, meaning you must pay twice the cost of creating each potion separately. The combined spell levels of the *cure* spell and the other spell used in the potion must be level 3 or less (for example, you could combine *cure light wounds* with a 2nd-level spell to create a healing potion, or *cure moderate wounds* with a 1st-level spell, or *cure serious wounds* with a 0-level spell)."
+++

You can infuse a healing spell into a potion that produces a different effect.\
**Prerequisites:** [Brew Potion](ref/feat/brew-potion), ability to cast
[cure serious wounds](ref/spell/cure-serious-wounds).\
**Benefit:** When you brew a potion, you can add the effects of one of the following spells to the
potion's effects: [cure light wounds](ref/spell/cure-light-wounds),
[cure moderate wounds](ref/spell/cure-moderate-wounds), or
_[cure serious wounds](ref/spell/cure-serious-wounds)._ When imbibed, the potion has the effect of
both the chosen _cure_ spell and the spell used to brew the potion. When brewing the potion, you
must expend both spells as though you were creating two separate potions. Due to the intricacies of
making such a carefully blended potion, you must use particularly fine and rare ingredients, meaning
you must pay twice the cost of creating each potion separately. The combined spell levels of the
_cure_ spell and the other spell used in the potion must be level 3 or less (for example, you could
combine _[cure light wounds](ref/spell/cure-light-wounds)_ with a 2nd-level spell to create a
healing potion, or _[cure moderate wounds](ref/spell/cure-moderate-wounds)_ with a 1st-level spell,
or _[cure serious wounds](ref/spell/cure-serious-wounds)_ with a 0-level spell).

### Versatile Brewing

The above feat allows potion brewers to concoct unusual variations in their potions, altering the
potions' effects in strange and useful ways. This feat functions similarly to metamagic feats,
though it affects the creation of potions instead of the normal casting of spells. Level limits for
potions apply to their level after the application of any relevant metamagic feats (if the feat
affects the component spell's level).

Other versatile brewing feats: [Delayed Potion](ref/feat/delayed-potion),
[Lengthy Potion](ref/feat/lengthy-potion), [Vaporous Potion](ref/feat/vaporous-potion).
