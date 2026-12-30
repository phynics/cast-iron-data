+++
id = "ref/npc/sylvan-protector"
kind = "creature"
title = "Sylvan Protector"
source_ids = ["npc-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "sylvan_protector", path = "json/npcs.json" },
]
[[sources]]
publication = "npc-codex"
page = "63"

[fields]
kind = "creature"
cr = "2"
+++

Gnome [druid](ref/class/druid) 3\
CN Small humanoid (gnome)

::: statblock
Challenge rating: 2
XP: 600
Init: +2
Senses: [low-light vision](ref/rule/low-light-vision); Perception +8
:::

### Defense

::: statblock
AC: 18, touch 13, flat-footed 16 (+3 armor, +2 Dex, +2 shield, +1 size)
hp: 24 (3d8+7)
Fort: +5
Ref: +3
Will: +5; +2 vs. illusions
Defensive Abilities: defensive training (+4 dodge bonus to AC vs. giants)
:::

### Offense

::: statblock
Speed: 20 ft.
Melee: sickle +1 (1d4-2)
Special Attacks: +1 on attack rolls against goblinoid and reptilian humanoids
:::

::: statblock
title = "Spell-Like Abilities"
Caster level: 3rd
Concentration: +5
5/day: [lightning arc](ref/domain/air#lightning-arc)
1/day: [dancing lights](ref/spell/dancing-lights), [ghost sound](ref/spell/ghost-sound), [prestidigitation](ref/spell/prestidigitation), [speak with animals](ref/spell/speak-with-animals)
:::

::: statblock
title = "Druid Spells Prepared"
Caster level: 3rd
Concentration: +5
2nd: [flaming sphere](ref/spell/flaming-sphere) (DC 14), [summon swarm](ref/spell/summon-swarm), [wind wall](ref/spell/wind-wall)^[1](ref/npc/sylvan-protector#footnote-d)^
1st: cure light wounds (2), [obscuring mist](ref/spell/obscuring-mist)^[1](ref/npc/sylvan-protector#footnote-d)^, speak with animals
0 (at will): [flare](ref/spell/flare) (DC 12), [light](ref/spell/light), [stabilize](ref/spell/stabilize), [virtue](ref/spell/virtue)
Domain: Air
:::

### Tactics

**During Combat** The druid casts spider climb and hides, then casts obscuring mist.

### Statistics

::: statblock
Str: 6
Dex: 14
Con: 15
Int: 10
Wis: 15
Cha: 14
Base Atk: +2
CMB: -1
CMD: 11
Feats: [Augment Summoning](ref/feat/augment-summoning), [Spell Focus](ref/feat/spell-focus) (conjuration)
Skills: Handle Animal +7, Heal +6, Knowledge (nature) +6, Perception +8, Spellcraft +6, Stealth +8, Survival +10
Languages: Common, Druidic, Gnome
SQ: nature bond (Air domain), nature sense, [wild empathy](ref/ability/wild-empathy) +5, [woodland stride](ref/ability/woodland-stride), trackless step
Combat Gear: scrolls of [cure light wounds](ref/spell/cure-light-wounds) (3), scroll of [spider climb](ref/spell/spider-climb), [tanglefoot bags](ref/eq-weapon/tanglefoot-bag) (2)
Other Gear: +1 [leather armor](ref/eq-armor/leather), masterwork [heavy wooden shield](ref/eq-armor/heavy-wooden-shield), [sickle](ref/eq-weapon/sickle), [holly and mistletoe](ref/eq-misc/holly-and-mistletoe), [spell component pouch](ref/eq-misc/spell-component-pouch), 95 gp
:::

###### ^1^ {#footnote-d}

Domain spell
