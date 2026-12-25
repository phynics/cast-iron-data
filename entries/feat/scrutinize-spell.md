+++
id = "ref/feat/scrutinize-spell"
kind = "feat"
title = "Scrutinize Spell"
aon = "FeatDisplay.aspx?ItemName=Scrutinize%20Spell"
source_ids = ["path-of-the-hellknight"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "scrutinize_spell", path = "json/feat13.json" },
]
access = [
  { name = "Order of the Pyre", strength = "common" },
]
[[sources]]
publication = "path-of-the-hellknight"
page = "39"

[fields]
kind = "feat"
prerequisites = "Spellcraft 1 rank."
benefit = "When you witness a creature casting a spell, you can attempt a Spellcraft check to determine what sort of spellcaster the target is - specifically, what the target's class is. The DC of this skill check is equal to 10 + the spellcaster's Hit Dice. If the target has levels in multiple spellcasting classes, succeeding at this check reveals what class spell list the spell came from. If the result of the check is high enough that it would identify the spell being cast (DC = 15 + the spell's level), you also identify the spell."
+++

You can quickly size up spellcasters to gain an advantage when counterspelling their spells.\
**Prerequisites:** Spellcraft 1 rank.\
**Benefit:** When you witness a creature casting a spell, you can attempt a
[Spellcraft](ref/skill/spellcraft) check to determine what sort of spellcaster the target is -
specifically, what the target's class is. The DC of this skill check is equal to 10 + the
spellcaster's Hit Dice. If the target has levels in multiple spellcasting classes, succeeding at
this check reveals what class spell list the spell came from. If the result of the check is high
enough that it would identify the spell being cast (DC = 15 + the spell's level), you also identify
the spell.

Once you have identified the target's class, you can add your Wisdom or Charisma modifier (whichever
is higher) to Spellcraft checks to identify all spells the target casts from that class's spell
list. Additionally, after you have determined the target's spellcasting class, you can attempt an
[Intimidate](ref/skill/intimidate) check as a free action to demoralize the target, gaining a bonus
equal to your Wisdom or Charisma modifier (whichever is highest).
