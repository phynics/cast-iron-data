+++
id = "ref/rule/pricing-a-new-construct"
kind = "rule"
title = "Pricing a New Construct"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "pricing_a_new_construct", path = "json/rules_adv_magic01.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "112"

[fields]
kind = "none"
+++

This section provides guidelines for those seeking to calculate the costs of crafting their own
constructs. As a rough guideline, a construct's price is equal to its challenge rating squared, then
multiplied by 500 gp. Constructs with a fractional CR rating base their price on that fraction of
500 gp. For example, a CR 1/2 construct has a price of 250 gp. The cost of magical supplies for the
[Craft Construct](ref/feat/craft-construct) feat is half this price, with the construct taking 1 day
to create per 1,000 gp of the construct's base price. Some constructs, particularly golems, have
additional raw material costs that must be paid in full, regardless of whether the creator possesses
the Craft Construct feat. Raw materials typically cost somewhere between 5% and 10% of the
construct's base price.

Constructs with multiple special abilities cost more to create. The first special ability is
included in the construct's base cost. The next two special abilities increase the calculated price
by +1/2 CR per ability. Thereafter, any additional special abilities add +1 CR per ability. Examples
of special abilities include having a higher DR value than a typical construct of its CR (above DR 5
for CRs 1-8, above DR 10 for CR 9+), monster statistics that exceed those recommended for the
[construct's CR](ref/rule/step-2-target-statistics), the standard golem immunity to magic, DR or
[hardness](ref/umr/hardness) that can't be overcome by all adamantine weapons, ability to be fully
healed by a single spell, and most special attacks and special qualities.

Particularly powerful special abilities, such as an [iron golem's](ref/monster/golem-iron-golem)
exceptionally high attack bonus, count as two lesser abilities. Animated objects are a special
case - their base price is not increased by any abilities paid for with Construction Points (see the
[Animated Object monster entry](ref/monster/animated-object)), since these abilities are already
factored into an animated object's CR. In addition, golems and homunculi created with extra Hit
Dice, the [advanced](ref/template/advanced) template, or
[shield guardian](ref/family/shield-guardian) abilities should all be priced as described in the
Bestiary, rather than by adjusting pricing for their new CR.

Abilities that weaken or potentially place a construct at a disadvantage rarely reduce the
construct's price. An exception is the **berserk** ability. Constructs that have a chance of going
berserk receive -1 CR adjustment to their calculated price if control can be reestablished (like a
[flesh golem](ref/monster/golem-flesh-golem)) or -2 CR adjustment for permanent loss of control
(like a [clay golem](ref/monster/golem-clay-golem)).

The following is an example of the calculated costs for creating a stone golem (CR 11). A stone
golem's special abilities are golem immunity to magic, full healing from
[transmute mud to rock](ref/spell/transmute-mud-to-rock), a high to-hit bonus (+22 vs. the +19
typical for CR 11), and the ability to slow its foes. Further, since its spell vulnerabilities are
not tied to common spells or effects, its immunity to magic cost is doubled, giving the stone golem
a total of 5 special abilities. The first special ability doesn't affect the cost, the next two
increase the cost by +1/2 CR each, and the final two each increase the cost by +1 CR individually,
making its effective CR for pricing equal to 14. This produces a calculated price of 98,000 gp,
rounded up to an even 100,000 gp.

When designing a new construct, keep in mind that the above pricing formula only serves as a
guideline. As with magic items, construct pricing remains more art than science, and like magic
items, compare new constructs to existing ones for guidance. If you're not sure, err on the side of
a higher price.

### Table 2-4: Bestiary and Bestiary 2 Constructs

|Name|CR|Materials|Price|Cost|Special Abilities|
| --- | --- | --- | --- | --- | --- |
|Tiny animated object|1/2|-|250 gp|125 gp|Variable|
|[Homunculus](ref/monster/homunculus)|1|50 gp|2,050 gp|1,050 gp|Poison, telepathic link|
|Small animated object|2|-|2,000 gp|1,000 gp|Variable|
|[Iron cobra](ref/monster/iron-cobra)|2|-|4,000 gp|2,000 gp|Find target, poison|
|Darkwood cobra|2|-|5,000 gp|2,500 gp|Find target, poison|
|[Soulbound doll](ref/monster/soulbound-doll)|2|300 gp|4,300 gp|2,300 gp|DR, variable, susceptible to mind-affecting effects|
|Medium animated object|3|-|4,500 gp|2,250 gp|Variable|
|Mithral cobra|3|-|10,000 gp|5,000 gp|Find target, poison|
|Adamantine cobra|3|-|20,000 gp|10,000 gp|High DR, find target, poison|
|[Necrophidius](ref/monster/necrophidius)|3|1,000 gp|7,500 gp|4,425 gp|DR, dance of death, paralysis|
|[Carrion golem](ref/monster/golem-carrion-golem)|4|500 gp|10,500 gp|5,500 gp|DR/bludgeoning or slashing, stench|
|[Scarecrow](ref/monster/scarecrow)|4|500 gp|15,500 gp|8,000 gp|Immune to cold, fascinating gaze, fear, vulnerable to fire|
|Large animated object|5|-|12,500 gp|6,250 gp|Variable|
|[Ice golem](ref/monster/golem-ice-golem)|5|500 gp|18,500 gp|9,500 gp|Cold, golem, icy destruction|
|[Wood golem](ref/monster/golem-wood-golem)|6|300 gp|19,300 gp|9,800 gp|Golem, splintering|
|Huge animated object|7|-|25,000 gp|12,500 gp|Variable|
|[Flesh golem](ref/monster/golem-flesh-golem)|7|500 gp|20,500 gp|10,500 gp|Berserk, golem|
|[Glass golem](ref/monster/golem-glass-golem)|8|1,000 gp|33,000 gp|17,000 gp|DR, golem, deflect spells, dazzling brightness|
|Stained glass golem|8|1,000 gp|39,400 gp|20,200 gp|DR, golem, deflect spells, dazzling brightness|
|[Alchemical golem](ref/monster/golem-alchemical-golem)|9|3,000 gp|33,000 gp|18,000 gp|High DR, golem, alchemy, bombs, splash|
|Gargantuan animated object|9|-|40,000 gp|20,000 gp|Variable|
|[Clay golem](ref/monster/golem-clay-golem)|10|1,500 gp|41,500 gp|21,500 gp|Special DR, golem, berserk, cursed wounds|
|Colossal animated object|11|-|60,000 gp|30,000 gp|Variable|
|[Stone golem](ref/monster/golem-stone-golem)|11|5,000 gp|105,000 gp|55,000 gp|Golem, full healing, minor spell vulnerabilities, slow|
|[Clockwork golem](ref/monster/golem-clockwork-golem)|12|10,000 gp|120,000 gp|65,000 gp|High DR, golem, death burst, grind, wall of gears|
|[Iron golem](ref/monster/golem-iron-golem)|13|10,000 gp|150,000 gp|80,000 gp|High DR, golem, breath weapon|
|[Mithral golem](ref/monster/golem-mithral-golem)|16|50,000 gp|250,000 gp|150,000 gp|High DR, golem, fluid form|
|[Adamantine golem](ref/monster/golem-adamantine-golem)|19|100,000 gp|600,000 gp|350,000 gp|Epic DR, golem, indestructible, destructive strike|
