+++
id = "ref/arc-summoner/shadow-caller"
kind = "archetype"
title = "Shadow Caller"
aon = "ArchetypeDisplay.aspx?FixedName=Summoner%20Shadow%20Caller"
source_ids = ["advanced-race-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "shadow_caller", path = "json/archetypes_summoner.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/summoner" },
]
access = [
  { who = "ref/race/fetchling", strength = "typical" },
]
[[sources]]
publication = "advanced-race-guide"
page = "110"

[fields]
kind = "archetype"
features = [
  { anchor = "shadow-summoning" },
  { anchor = "shadow-eidolon", level = 1 },
]
trades = [
  { alters = "Class skills", feature = "class-skills" },
  { replaces = "Magical symbol that identifies the summoner and his eidolon", feature = "eidolon", power = "identifying rune", by = ["shadow-eidolon"] },
  { alters = "Eidolon", feature = "eidolon", by = ["shadow-eidolon"] },
  { replaces = "Summon monster spell-like abilities", feature = "summon-monster-i", by = ["shadow-summoning"] },
]
+++

While most summoners can call any manner of creature from across the planes to serve them in combat,
supplementing the skills of their eidolon with a diverse range of creatures, others eschew this
broad utility and instead concentrate upon calling forth entities from the
[Shadow Plane](ref/rule/shadow-plane). A shadow caller has the following class features.

The following racial archetype is available to [fetchlings](ref/race/fetchling).

## Class Skills {#class-skills}

The shadow caller adds Stealth to his list of class skills and removes Use Magic Device from his
list of class skills.

## Shadow Summoning (Sp) {#shadow-summoning}

When a shadow caller uses his _summon monster_ ability or casts the _summon monster_ spell, he
typically summons creatures from the Shadow Plane or creatures closely associated with shadow. When
a creature on the _summon monster_ spell list indicates that it is summoned with either the
celestial or the fiendish template based on the alignment of the caster, the creature summoned by
the shadow caller has the [shadow creature template](ref/arc-summoner/shadow-caller#shadow-creature)
instead. Furthermore, the _summon monster_ lists are modified in the following ways (these changes
also apply to using a higher-level summon spell to summon multiple creatures from a lower-level
list).

_Summon Monster I_: No changes.

_Summon Monster II_: A shadow caller cannot summon Small elementals or lemures, but instead can
summon zoogs (_Bestiary 3_ 288).

_Summon Monster III_: A shadow caller cannot summon dretches or lantern archons, but can summon
augur kytons (_Bestiary 3_ 171).

_Summon Monster IV_: A shadow caller cannot summon Medium elementals, hell hounds, hound archons, or
mephits, but can summon allips (_Bestiary 3_ 12), gloomwings (_Bestiary 2_ 133), and shadows
(_Bestiary_ 245).

_Summon Monster V_: A shadow caller cannot summon babau, bearded devils, bralani azatas, Large
elementals, salamanders, or xills, but can summon shadow mastiffs (_Bestiary 3_ 241) and shae
(_Bestiary 3_ 242).

_Summon Monster VI_: A shadow caller cannot summon Huge elementals, erinyes, lillend azatas, or
succubi, but can summon cloakers (_Bestiary_ 47).

_Summon Monster VII_: A shadow caller cannot summon bebiliths, bone devils, greater elementals, or
vrocks, but can summon greater shadows (_Bestiary_ 245).

_Summon Monster VIII_: A shadow caller can only summon derghodaemons (_Bestiary 3_ 66) and young
umbral dragons (_Bestiary 2_ 102).

_Summon Monster IX_: A shadow caller can only summon interlocutor kytons (_Bestiary 3_ 174) and
nightwings (_Bestiary 3_ 203).

This ability otherwise functions as and replaces the summoner's normal _summon monster_ spell-like
abilities.

### Shadow Creature (CR +1) {#shadow-creature}

_Shadow Caller sidebar, Advanced Race Guide, p. 110._

Shadow callers can summon these natives of the Shadow Plane. They seldom visit brighter planes on
their own.

Increase the creature's CR by 1. Its spell resistance equals its new CR + 6. It gains
[darkvision](ref/rule/darkvision) out to 60 feet and [low-light vision](ref/rule/low-light-vision).
Use the same adjustments for the quick and rebuild rules.

|Hit Dice|Cold and electricity resistance (each)|Damage reduction|
| --- | --- | --- |
|1–4|5|—|
|5–10|10|5/magic|
|11 or more|15|10/magic|

**Shadow Blend (Su):** Outside bright light, the creature has concealment (20% miss chance). It can
turn this ability off or on as a free action.

## Shadow Eidolon {#shadow-eidolon}

A shadow caller's eidolon is at once a thing of shadow called from the deep of the Shadow Plane and
his own shadow; the two are inseparable. When his eidolon manifests, his shadow lengthens and
finally detaches from him as a creature unto itself. For as long as the shadow caller's eidolon is
manifested, he and the eidolon do not have distinct shadows, regardless of the presence or absence
of light. This lack of a shadow replaces the magical symbol that identifies the summoner and his
eidolon.

This ability alters the summoner's eidolon ability.

## New Evolutions {#new-evolutions}

The following evolutions are available to all summoners.

### 2-Point Evolutions {#2-point-evolutions}

#### Shadow Blend (Su) {#shadow-blend}

In any condition of illumination other than bright light, the eidolon disappears into the shadows,
giving it concealment (20% miss chance). If it has the shadow form evolution, it instead gains total
concealment (50% miss chance). The eidolon can suspend or resume this ability as a free action.

#### Shadow Form (Su) {#shadow-form}

The eidolon's body becomes shadowy and more indistinct. This shadow form grants the eidolon constant
concealment (20% miss chance), and its melee attacks affect incorporeal creatures as if it had the
_ghost touch_ weapon property. The eidolon's melee attacks deal only half damage to corporeal
creatures.
