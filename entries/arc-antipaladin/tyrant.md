+++
id = "ref/arc-antipaladin/tyrant"
kind = "archetype"
title = "Tyrant"
aon = "ArchetypeDisplay.aspx?FixedName=Antipaladin%20Tyrant"
source_ids = ["ultimate-intrigue"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "tyrant", path = "json/archetypes_antipaladin.json" },
]
relations = [
  { kind = "archetype", target = "ref/class/antipaladin" },
]
[[sources]]
publication = "ultimate-intrigue"
page = "64"

[fields]
kind = "archetype"
features = [
  { anchor = "tyrant-s-code" },
  { anchor = "diabolic-boon", level = 5 },
]
trades = [
  { alters = "Code of conduct and associated abilities", feature = "code-of-conduct", by = ["tyrant-s-code"] },
  { alters = "Section on ex-antipaladins", feature = "sec-ex-antipaladins", by = ["tyrant-s-code"] },
  { alters = "Fiendish boon", feature = "fiendish-boon", by = ["diabolic-boon"] },
  { alters = "Class skills", feature = "class-skills" },
  { alters = "Alignment", feature = "alignment", by = ["tyrant-s-code"] },
]
+++

Evil arises in every form imaginable, not just in hearts full of destruction and chaos. Tyrants are
manipulative and lawful antipaladins, chess masters who arrange things behind the scenes to ensure
that whatever happens, evil always wins, and the tyrant along with it. Unlike other antipaladins,
tyrants are all too happy to associate with good creatures, the better to manipulate them into
performing evil acts.

## Tyrant's Code {#tyrant-s-code}

A tyrant must be of lawful evil alignment and loses all class features except proficiencies if he
willingly and altruistically commits good acts. This does not mean the tyrant can't take actions
someone else might qualify as good, only that such actions must always be in service of his own dark
ambitions. A tyrant's code requires that he place his own sinister goals above all else, respect
rightful authority even as he twists its loopholes to his own ends, impose tyranny, and punish all
those who dare dissent. A tyrant can accept underlings of any alignment; he cares not who serves
him, only that they are truly loyal to him. He can even work alongside good-aligned individuals, as
long as he is secretly manipulating them.

This alters the antipaladin's code of conduct and associated abilities, as well as the section on
ex-antipaladins.

## Class Skills {#class-skills}

A tyrant adds Diplomacy to his list of class skills, instead of Ride.

This alters the antipaladin's class skills.

## Diabolic Boon (Sp) {#diabolic-boon}

At 5th level, if a tyrant chooses to gain the services of a [fiendish](ref/template/fiendish)
servant with his fiendish boon ability, he must choose a fiendish animal or a creature with the
lawful and evil subtypes.

A tyrant's fiendish boon can make his weapon axiomatic rather than anarchic. His _dispel law_,
_protection from law_, _communal protection from law_, and _magic circle against law_ spells are all
against chaos rather than law.

This ability alters fiendish boon.
