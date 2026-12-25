+++
id = "ref/racial-trait/dhampir/alternate-racial-traits/moroi-born-svetocher"
kind = "racial_trait"
title = "Moroi-Born (Svetocher)"
source_ids = ["blood-of-the-night", "inner-sea-races"]
section = ["Races", "Dhampirs", "Alternate Heritages"]
tags = ["alternate", "dhampir"]
relations = [
  { kind = "part", target = "ref/race/dhampir", label = "alternate" },
]
[[sources]]
publication = "blood-of-the-night"
page = "20"
[[sources]]
publication = "inner-sea-races"
page = "241"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/dhampir", replaces = ["light-sensitivity"], changes = ["ability-scores", "manipulative", "spell-like-ability"], gives = { ability_modifiers = { strength = 2, constitution = -2, charisma = 2 } } },
]
+++

Brought forth by the haughty and brutal moroi, svetochers are renowned and feared for their silver
tongues and deadly strength.

**Ancestry:** Moroi

**Ability Modifiers:** +2 Str, +2 Cha, -2 Con

**Alternate Skill Modifiers:** Diplomacy, Knowledge (nobility)

**Alternate Spell-Like Ability:** Svetochers gain _[obscuring mist](ref/spell/obscuring-mist)_ as a
spell-like ability.

**Alternate Weakness:** Svetochers take a -1 penalty on saves against effects that deal positive
energy damage. This alternate weakness replaces the dhampir's light sensitivity racial trait.

Dhampirs who can trace their heritage to moroi are known as svetochers, and they inherit much of the
unnatural charm and beauty exhibited by their vampiric forebears. Svetochers tend to have an easier
time than other dhampirs when associating with mortals, though they must be careful that their
relatively wanton social interactions do not breed jealousy, resentment, or disdain. They are more
often hunted out of covetousness or spite than outright prejudice, so they typically develop social
skills that allow them to soothe wounds caused by accidental slights or careless acts.

Since their undead progenitors often deal with royalty, svetochers have a fair chance of being born
into nobility. Though some aristocrats are content to raise their moroi-born children in the shadowy
corners of high society, less scrupulous nobles have few qualms about leaving their disgraceful
offspring on the doorsteps of unfortunate commoners. Moroi rarely care for their half-breed progeny
any more than the nobles forced to bear them, but those who do feel a sense of possession over
misbegotten children might seek them out in the village they were abandoned in.
