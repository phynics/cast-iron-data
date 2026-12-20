+++
id = "ref/oath/charity"
kind = "class_option"
title = "Oath of Charity"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "charity", path = "json/class_ability_oaths.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "62"

[fields]
kind = "class_option"
group = "paladin-oath"
features = [
  { anchor = "charitable-hands", level = 2 },
  { anchor = "charitable-mercy", level = 5 },
]
trades = [
  { replaces = "Lay on hands", feature = "lay-on-hands", by = ["charitable-hands"] },
  { replaces = "Divine bond", feature = "divine-bond", by = ["charitable-mercy"] },
]
+++

Charity is more than just giving money to a temple or a cause—it is about the necessity of sacrifice
to help others. Those who take this oath dedicate their lives to protecting those who can't protect
themselves and giving to those who are in need. They are generous to a fault, the most steadfast of
friends, and give without anyone needing to ask. Paladins who take the oath of charity often turn
over a fifth or more of their acquired wealth gained through adventuring to their temples or
community.

**Deities:** Erastil, Iomedae, Sarenrae, Torag.

## Charitable Hands (Su) {#charitable-hands}

At 2nd level, a paladin with this oath heals 50% less when she uses lay on hands on herself, but 50%
more than the normal amount when she uses it to heal others. Using lay on hands to harm undead deals
the normal amount of damage. This ability otherwise works like and replaces lay on hands.

## Charitable Mercy (Su) {#charitable-mercy}

At 5th level, a paladin with this oath is more flexible with her mercies than other paladins. At the
start of each day, a paladin with this oath can select her mercies anew from the list of available
mercies. This ability replaces divine bond.

**Code of Conduct:** Always offer help to good creatures who need it. Always offer help to the poor
and destitute. (In settlements, this help is often handled by donating to charitable religious
organizations, rather than the paladin being required to dole out coppers to every beggar in the
street.)

**Oath Spells:** 1st—_[magic stone](ref/spell/magic-stone)_;
2nd—_[make whole](ref/spell/make-whole)_; 3rd—_[magic vestment](ref/spell/magic-vestment)_;
4th—_[imbue with spell ability](ref/spell/imbue-with-spell-ability)_.
