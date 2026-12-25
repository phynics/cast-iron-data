+++
id = "ref/racial-trait/dhampir/alternate-racial-traits/nosferatu-born-ancient-born"
kind = "racial_trait"
title = "Nosferatu-Born (Ancient-Born)"
source_ids = ["blood-of-the-night", "inner-sea-races"]
section = ["Races", "Dhampirs", "Alternate Heritages"]
tags = ["alternate", "dhampir"]
relations = [
  { kind = "part", target = "ref/race/dhampir", label = "alternate" },
]
[[sources]]
publication = "blood-of-the-night"
page = "21"
[[sources]]
publication = "inner-sea-races"
page = "241"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dhampir", replaces = ["light-sensitivity"], changes = ["ability-scores", "manipulative", "spell-like-ability"], gives = { ability_modifiers = { strength = 2, constitution = -2, wisdom = 2 } } },
]
+++

Cursed from birth with a remnant of their forebears' wasting illness, the ancient-born instinctively
know both hate and fear in ample quantities.

**Ancestry:** Nosferatu

**Ability Modifiers:** +2 Str, +2 Wis, -2 Con

**Alternate Skill Modifiers:** Climb, Survival

**Alternate Spell-Like Ability:** Ancient-born gain _[doom](ref/spell/doom)_ as a spell-like
ability.

**Alternate Weakness:** Ancient-born take a -1 penalty on saving throws against effects that damage,
drain, or reduce physical ability scores. This alternate weakness replaces the dhampir's light
sensitivity racial trait.

The union that results in an ancient-born is too horrific for most to imagine. Even in relative
youth a nosferatu is so terrible to behold that any such coupling must be the result of arcane
manipulation or insanity.

Ancient-born's hatred for humanity is reflected in their appearance; from birth they are misshapen,
sallow, and painfully thin. Abuse from their disgusted peers wears deep on ancient-born's skin
thanks to their physical weakness. Lacking the gift of immortality to offset the wasting effect of
the curse they are born with, their chalky complexion scars easily and bruises like an overripe
peach.

Ancient-born's unsettling appearance makes their participation in society challenging. If they are
not chased from their homes by the time they hit puberty, nosferatu-born usually leave of their own
volition as soon as possible. Some seek isolation, some revenge, and some even their own
glorification—or destruction—as adventurers.

Ancient-born are more common in Ustalav than in other parts of the world. Some say they gravitate to
the wickedness of that place, but others suggest that they are all related to a single nosferatu
whose search to rid itself of its curse has included a number of "experiments" on mortal women.
