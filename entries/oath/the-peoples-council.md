+++
id = "ref/oath/the-peoples-council"
kind = "class_option"
title = "Oath of the People's Council"
source_ids = ["divine-anthology"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "the_peoples_council", path = "json/class_ability_oaths.json" },
]
[[sources]]
publication = "divine-anthology"
page = "20"

[fields]
kind = "class_option"
group = "paladin-oath"
features = [
  { anchor = "stirring-monologue", level = 1 },
  { anchor = "aura-of-truth", level = 11 },
  { anchor = "champion-of-andoran", level = 20 },
]
trades = [
  { replaces = "Smite evil", feature = "smite-evil", by = ["stirring-monologue"] },
  { replaces = "Aura of justice", feature = "aura-of-justice", by = ["aura-of-truth"] },
  { alters = "Holy champion", feature = "holy-champion", by = ["champion-of-andoran"] },
]
+++

The [Eagle Knights](ref/rule/aff-vangard) and the people of Andoran hold their elected officials to
extremely high standards of conduct. Paladins swearing the oath of the People's Council serve the
common good by finding and thwarting those who abuse their authority. Many seek specifically to
emulate Talmandor, the agathion patron of Andoran.

**Deities:** [Abadar](ref/faith/abadar), [Erastil](ref/faith/erastil), [Iomedae](ref/faith/iomedae),
[Ragathiel](ref/faith/ragathiel), [Shelyn](ref/faith/shelyn), [Vildeis](ref/faith/vildeis).

**Skills:** The oathbound paladin's class skills include [Linguistics](ref/skill/linguistics),
[Perception](ref/skill/perception), and [Perform](ref/skill/perform-any), but not
[Handle Animal](ref/skill/handle-animal), [Ride](ref/skill/ride), or
[Spellcraft](ref/skill/spellcraft).

## Stirring Monologue (Su) {#stirring-monologue}

At 1st level, the paladin can deliver a stirring monologue on the ideals of justice and fairness,
motivating allies and persuading others. This functions as bardic performance as per a bard of her
paladin level using Perform (oratory). All the effects are language-dependent even if they would not
normally be. The paladin gains the following performances at the indicated levels:
[inspire courage](ref/performance/inspire-courage) (1st), [fascinate](ref/performance/fascinate)
(4th), [inspire competence](ref/performance/inspire-competence) (5th),
[suggestion](ref/performance/suggestion) (7th), [dirge of doom](ref/performance/dirge-of-doom)
(10th), [inspire greatness](ref/performance/inspire-greatness) (13th),
[frightening tune](ref/performance/frightening-tune) (16th), and
[mass suggestion](ref/performance/mass-suggestion) (19th).

This ability replaces smite evil.

## Aura of Truth (Su) {#aura-of-truth}

At 11th level, the paladin automatically succeeds at saving throws to disbelieve illusions of the
phantasm subschool and automatically gains a saving throw to disbelieve figment illusions when she
observes them. Allies within 30 feet gain a +4 bonus on saving throws to disbelieve illusions of the
phantasm subschool.

This ability replaces aura of justice.

## Champion of Andoran (Su) {#champion-of-andoran}

At 20th level, an oathbound paladin becomes a champion of the people of Andoran. Her DR increases to
10/evil. Whenever she uses her stirring monologue, up to four creatures (including the paladin
herself) affected by the monologue gain SR 30 against spells with the evil descriptor or
[spell-like abilities](ref/umr/spell-like-abilities) cast by evil outsiders or undead. Weapons
wielded by those affected by her stirring monologue are treated as good, silver, and cold iron for
the purpose of overcoming [damage reduction](ref/rule/damage-reduction). In addition, whenever the
oathbound paladin channels positive energy or uses lay on hands to heal a creature, she heals it the
maximum possible amount.

This ability alters holy champion.

**Code of Conduct:** Know the laws of Andoran and do not exempt authorities from the application of
the law.

**Oath Spells:** 1st—_comprehend languages_; 2nd—_locate object_; 3rd—_tongues_; 4th—_true seeing_.
