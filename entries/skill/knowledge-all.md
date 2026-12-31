+++
id = "ref/skill/knowledge-all"
kind = "skill"
title = "Knowledge (any)"
source_ids = ["core-rulebook", "spymasters-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "knowledge_all", path = "json/skills.json" },
]
[[sources]]
publication = "core-rulebook"
page = "99"
[[sources]]
publication = "spymasters-handbook"
page = "9"

[fields]
kind = "none"
+++

::: statblock
Key Ability: Intelligence
Trained Only: Yes
Armor Check Penalty: No
Optional Unchained Skill: No
Optional Background Skill: Varies
:::

You are educated in a field of study and can answer both simple and complex questions. Like the
[Craft](ref/skill/craft-any), [Perform](ref/skill/perform-any), and
[Profession](ref/skill/profession-any) skills, Knowledge actually encompasses a number of different
specialties. Below are listed typical fields of study.

- [Arcana:](ref/skill/knowledge-arcana) ancient mysteries, magic traditions, arcane symbols;
  [constructs](ref/type/construct), [dragons](ref/type/dragon),
  [magical beasts](ref/type/magical-beast)
- [Dungeoneering:](ref/skill/knowledge-dungeoneering) caverns, spelunking;
  [aberrations](ref/type/aberration), [oozes](ref/type/ooze)
- [Engineering:](ref/skill/knowledge-engineering) buildings, aqueducts, bridges, fortifications
- [Geography:](ref/skill/knowledge-geography) lands, terrain, climate, people
- [History:](ref/skill/knowledge-history) wars, colonies, migrations, founding of cities
- [Local:](ref/skill/knowledge-local) legends, personalities, inhabitants, laws, customs,
  traditions; [humanoids](ref/type/humanoid)
- [Nature:](ref/skill/knowledge-nature) seasons and cycles, weather; [animals](ref/type/animal),
  [fey](ref/type/fey), [monstrous humanoids](ref/type/monstrous-humanoid), [plants](ref/type/plant),
  [vermin](ref/type/vermin)
- [Nobility:](ref/skill/knowledge-nobility) lineages, heraldry, personalities, royalty
- [Planes:](ref/skill/knowledge-planes) planar magic, the Inner Planes, the Outer Planes, the Astral
  Plane, the Ethereal Plane; [outsiders](ref/type/outsider)
- [Religion:](ref/skill/knowledge-religion) gods and goddesses, mythic history, ecclesiastic
  tradition, holy symbols; [undead](ref/type/undead)

Later books add fields: Arcana covers arcane and psychic spellcasting and metamagic feats, Local covers classes that do not grant spells and feats that are not teamwork or metamagic feats, Nature covers classes with access to the druid or ranger spell list, Nobility covers teamwork feats, and Religion covers classes that grant divine spells (_Spymaster's Handbook_, see below). Robots fall under Engineering (_Technology Guide_).

### Check

Answering a question within your field of study has a DC of 10 (for really easy questions), 15 (for
basic questions), or 20 to 30 (for really tough questions).

You can use this skill to identify monsters and their special powers or vulnerabilities. In general,
the DC of such a check equals 10 + the monster's CR. For common monsters, such as
[goblins](ref/monster/goblin), the DC of this check equals 5 + the monster's CR. For particularly
rare monsters, such as the [tarrasque](ref/monster/herald-tarrasque), the DC of this check equals
15 + the monster's CR, or more. A successful check allows you to remember a bit of useful
information about that monster. For every 5 points by which your check result exceeds the DC, you
recall another piece of useful information. Many of the Knowledge skills have specific uses as noted
on Table 4-6.

### Table 4-6: Knowledge Skill DCs

|Task|Knowledge Skill|DC|
| --- | --- | --- |
|Identify auras while using _[detect magic](ref/spell/detect-magic)_|Arcana|15 + spell level|
|Identify a spell effect that is in place|Arcana|20 + spell level|
|Identify materials manufactured by magic|Arcana|20 + spell level|
|Identify a spell that just targeted you|Arcana|25 + spell level|
|Identify the spells cast using a specific material component|Arcana|20|
|Identify underground hazard|Dungeoneering|15 + hazard's CR|
|Identify mineral, stone, or metal|Dungeoneering|10|
|Determine slope|Dungeoneering|15|
|Determine depth underground|Dungeoneering|20|
|Identify dangerous construction|Engineering|10|
|Determine a structure's style or age|Engineering|15|
|Determine a structure's weakness|Engineering|20|
|Identify a creature's ethnicity or accent|Geography|10|
|Recognize regional terrain features|Geography|15|
|Know location of nearest community or noteworthy site|Geography|20|
|Know recent or historically significant event|History|10|
|Determine approximate date of a specific event|History|15|
|Know obscure or ancient historical event|History|20|
|Know local laws, rulers, and popular locations|Local|10|
|Know a common rumor or local tradition|Local|15|
|Know hidden organizations, rulers, and locations|Local|20|
|Identify natural hazard|Nature|15 + hazard's CR|
|Identify a common plant or animal|Nature|10|
|Identify unnatural weather phenomenon|Nature|15|
|Determine artificial nature of feature|Nature|20|
|Know current rulers and their symbols|Nobility|10|
|Know proper etiquette|Nobility|15|
|Know line of succession|Nobility|20|
|Know the names of the planes|Planes|10|
|Recognize current plane|Planes|15|
|Identify a creature's planar origin|Planes|20|
|Recognize a common deity's symbol or clergy|Religion|10|
|Know common mythology and tenets|Religion|15|
|Recognize an obscure deity's symbol or clergy|Religion|20|
|Identify a monster's abilities and weaknesses|Varies|10 + monster's CR|

### Action

Usually none. In most cases, a Knowledge check doesn't take an action (but see "Untrained," below).

### Try Again

No. The check represents what you know, and thinking about a topic a second time doesn't let you
know something that you never learned in the first place.

### Untrained

You cannot make an untrained Knowledge check with a DC higher than 10. If you have access to an
extensive library that covers a specific skill, this limit is removed. The time to make checks using
a library, however, increases to 1d4 hours. Particularly complete libraries might even grant a bonus
on Knowledge checks in the fields that they cover.

### Identify Class Features

**Sources:** Spymaster's Handbook pg 9\
You can identify feats and the class features of various classes with successful Knowledge checks
when you observe the feats or class features being used.

### Check

You can attempt a skill check to identify a feat or class feature when you observe it in use,
similar to how [Spellcraft](ref/skill/spellcraft) can be used to identify a spell. The feat or class
feature must have some observable effect in order for you to attempt the Knowledge check. For
example, you can't see the internal determination of [Iron Will](ref/feat/iron-will), so this
ability can't identify that feat. In general, if a feat or class feature creates a noticeable effect
(such as the extra attack from using [Cleave](ref/feat/cleave)) or has a variable modifier a
character must choose to use (such as [Arcane Strike](ref/feat/arcane-strike),
[Combat Expertise](ref/feat/combat-expertise), or [Enlarge Spell](ref/feat/enlarge-spell)), it can
be identified. If it creates a static bonus (such as [Dodge](ref/feat/dodge) or
[Lightning Reflexes](ref/feat/lightning-reflexes)), there's no telltale sign to give it away.

The Knowledge skill required to identify a feat or class feature varies depending on the type of
feat or class feature to be identified.
