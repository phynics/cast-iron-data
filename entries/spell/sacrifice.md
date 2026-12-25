+++
id = "ref/spell/sacrifice"
kind = "spell"
title = "Sacrifice"
aon = "SpellDisplay.aspx?ItemName=Sacrifice"
source_ids = ["book-of-the-damned", "book-of-the-damned-volume-1-princes-of-darkness"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sacrifice", path = "json/spells8.json" },
]
access = [
  { name = "Diabolists", strength = "common" },
]
[[sources]]
publication = "book-of-the-damned"
page = "185"
[[sources]]
publication = "book-of-the-damned-volume-1-princes-of-darkness"
page = "47"

[fields]
kind = "spell"
school = "enchantment"
subschools = ["charm"]
descriptors = ["mind-affecting"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Cleric", level = 4 },
  { class = "Oracle", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Warpriest", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 minute"
components = "V, S, M (see text)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Target", value = "one summoned elemental or outsider (see text)" },
]
duration = "instantaneous, 1 hour, or 1 day (see text)"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Offerings help conjure or command a called being. Costlier ones give bigger bonuses.", written = true }
+++

::: statblock
title = "Spell statistics"
School: enchantment
Level: 4: Arcanist, Cleric, Oracle, Sorcerer, Warpriest, Wizard
Casting time: 1 minute
Components: V, S, M (see text)
Range: close (25 ft. + 5 ft./2 levels)
Duration: instantaneous, 1 hour, or 1 day (see text)
Saving throw: none
Spell resistance: no
Target: one summoned elemental or outsider (see text)
Subschool: charm
Descriptors: mind-affecting
:::

You make a sacrifice to aid in conjuring and commanding a creature called with
[planar ally](ref/spell/planar-ally), [planar binding](ref/spell/planar-binding), or a similar
spell. A sacrifice can be used in a variety of ways.

_Bargain:_ Making a sacrifice directly to the conjured being grants you a bonus on opposed Charisma
checks made to compel the creature into service for the next hour.

_Enticement:_ Making a sacrifice the round before conjuring increases the DC of the Will save an
outsider must attempt to resist being conjured.

_Payment:_ Making a sacrifice directly to the conjured being allows you to pay for one service from
the creature in commodities other than gold.

_Reinforcement:_ Making a sacrifice the round before creating a magic circle and preparing a
summoning diagram amplifies the power of its warding magic, increasing the DC of Charisma checks the
creature might attempt to escape. This lasts 1 day.

Multiple sacrifices can be made to affect a single conjuring, but the bonuses provided by this spell
do not stack. Therefore, while you can make sacrifices to aid in conjuring and bargaining with a
creature, you cannot make multiple sacrifices (even of varying types) to enhance the same effect for
a particular conjuration. A sacrifice can consist of any kind of commodity the target creature
favors, including living creatures, treasures, or more ephemeral offerings. While this spell is not
fundamentally evil, good-aligned creatures are more selective in what offerings they accept,
typically scoffing at blood sacrifices. Many sacrifices are fundamentally evil acts, such as
murdering a pious innocent to conjure a fiend. Any creature might reject certain types of
sacrifices, thus denying you the benefits of this spell, as the offering must appeal to the
target-few outsiders would care for 2,000 gp worth of parchment, while 2,000 gp of diamonds would be
widely coveted. The GM determines what sacrifices creatures find appealing.

The table below lists a number of likely offerings, along with the bonus such gifts provide and the
offering's equivalent value in gold pieces for the purposes of planar ally. Several of these
sacrifices involve the loss of ability scores, levels, or lives, and some can cause changes in
alignment. Any change wrought by such sacrifices (loss of ability score or level, or change in
alignment) cannot be recovered, cured, or undone by any spell or effect short of miracle or wish.
The same is true of creatures killed as a sacrifice; such creatures cannot be resurrected by any
magic less powerful than these spells. Any object sacrificed with this spell is effectively
destroyed or removed to an extraplanar holding of the conjured creature's choice. The bonuses and
values noted on the sacrifice effects table are guidelines for offerings; certain types of treasures
or lives might prove especially valuable to specific creatures, with extraordinary sacrifices (such
as a potent artifact or the life of a high-level paladin) garnering increased bonuses.

You cannot make greater sacrifices than those noted on the table to gain increased bonuses or gold
values. For example, you could not gain 2 permanent negative levels to gain a +16 bonus, nor gain
increased benefit from slaying 20 Hit Dice worth of creatures to pay for a 10-HD creature's service.

|Type|Sacrifice|Granted Bonus|GP Value|
| --- | --- | --- | --- |
|Treasures|100 gp/HD of target|+1|Equal|
|Lives^[1](ref/spell/sacrifice#footnote-1)^|One living creature with HD equal to target|+2|200 gp/HD|
|Body/Mind^[1](ref/spell/sacrifice#footnote-1)^|Reduction of ability score by 1 reduced|+4|500 gp/point|
|Morals^[2](ref/spell/sacrifice#footnote-2)^|Alignment shifts one step toward target's|+6|1,000 gp/step|
|Soul^[1](ref/spell/sacrifice#footnote-1)^|One permanent negative level|+8|2,500 gp|

###### ^1^ {#footnote-1}

When used to sacrifice a life, body, mind, or soul other than the caster's own, this is an evil act.

###### ^2^ {#footnote-2}

A character can sacrifice only her own morals, and can do so only once per lifetime.
