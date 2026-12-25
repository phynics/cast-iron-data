+++
id = "ref/racial-trait/tiefling/alternate-racial-traits/kyton-spawn-shackleborn"
kind = "racial_trait"
title = "Kyton-Spawn (Shackleborn)"
source_ids = ["blood-of-fiends", "inner-sea-races"]
section = ["Races", "Tieflings", "Alternate Heritages"]
tags = ["alternate", "tiefling"]
relations = [
  { kind = "part", target = "ref/race/tiefling", label = "alternate" },
]
[[sources]]
publication = "blood-of-fiends"
page = "22"
[[sources]]
publication = "inner-sea-races"
page = "252"

[fields]
kind = "racial_trait"
alternate = true
alternate_for = [
  { race = "ref/race/tiefling", changes = ["ability-scores", "skilled", "spell-like-ability"], gives = { ability_modifiers = { constitution = 2, wisdom = -2, charisma = 2 } } },
]
+++

Shackleborn are fascinated by mutilation and torture. Though they prefer to practice their cruel art
on others, they accept that sometimes the wheel must turn and greet their own moments of anguish and
confinement with an odd serenity.

**Ancestry:** Kyton

**Typical Alignment:** LE

**Ability Modifiers:** +2 Con, +2 Cha, -2 Wis

**Alternate Skill Modifiers:** Escape Artist, Intimidate

**Alternate Spell-Like Ability:** Shackleborn gain _[web](ref/spell/web)_ as a spell-like ability.

Like their kyton ancestors, shackleborn possess a reckless cruelty that makes them truly terrifying
when they get the upper hand in a dispute. They embrace agony as an essential truth, and believe
submitting to pain is the ultimate destiny of all living things. Shackleborn seldom kill an opponent
if given a chance to capture one alive, and they rarely go anywhere without tools to bind and
torture victims.

Shackleborn are often born with their skin already mutilated, a garish embroidery of white and
purple scars covering their flesh from head to toe. Though this certainly makes them stand out,
normally only the most discerning and well-traveled passersby connect these persons with kytons. The
irresistible allure of pain compels shackleborn to add to their collection of scars as they age, and
many graduate to branding, piercing, and tattooing over time.

Cheliax plays host to a respectable number of shackleborn. Nidal boasts a number of kyton-born as
well; the native Kuthites regard the shadowy tieflings as gifts from their dark patron. Rumors,
never confirmed, claim that the priests of Razmir sometimes employ kyton torturers to persuade
doubtful acolytes, and their carnal appetites have supposedly produced a small colony of shackleborn
trained from birth to serve the living god.
