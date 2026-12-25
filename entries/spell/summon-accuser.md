+++
id = "ref/spell/summon-accuser"
kind = "spell"
title = "Summon Accuser"
aon = "SpellDisplay.aspx?ItemName=Summon%20Accuser"
source_ids = ["rival-guide"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "summon_accuser", path = "json/spells16.json" },
]
access = [
  { name = "Cheliax", strength = "common" },
  { name = "Queen's Hands", strength = "common" },
]
[[sources]]
publication = "rival-guide"
page = "59"

[fields]
kind = "spell"
school = "conjuration"
subschools = ["summoning"]
descriptors = ["evil", "lawful"]
levels = [
  { class = "Arcanist", level = 4 },
  { class = "Bard", level = 4 },
  { class = "Cleric", level = 4 },
  { class = "Oracle", level = 4 },
  { class = "Skald", level = 4 },
  { class = "Sorcerer", level = 4 },
  { class = "Summoner", level = 4 },
  { class = "Unchained Summoner", level = 4 },
  { class = "Warpriest", level = 4 },
  { class = "Witch", level = 4 },
  { class = "Wizard", level = 4 },
]
casting_time = "1 round"
components = "V, S, F/DF (chunk of rotten meat)"
range = "close (25 ft. + 5 ft./2 levels)"
effects = [
  { label = "Effect", value = "1 accuser devil" },
]
duration = "10 minutes/level"
saving_throw = "none"
spell_resistance = "no"
summary = { text = "Summon one accuser devil to serve and spy. It can share visions it has seen.", written = true }
+++

::: statblock
title = "Spell statistics"
School: conjuration
Level: 4: Arcanist, Bard, Cleric, Oracle, Skald, Sorcerer, Summoner, Unchained Summoner, Warpriest, Witch, Wizard
Casting time: 1 round
Components: V, S, F/DF (chunk of rotten meat)
Range: close (25 ft. + 5 ft./2 levels)
Duration: 10 minutes/level
Saving throw: none
Spell resistance: no
Effect: 1 accuser devil
Subschool: summoning
Descriptors: evil, lawful
:::

This spell summons a single [accuser devil](ref/monster/devil-accuser-devil-zebub) from Hell to do
the spellcaster's bidding, similar to how summon monster spells function. Accuser devils, known to
diabolists as zebubs, are hideous flying creatures with the torso of a plump human infant and the
body and wings of an enormous fly. They make excellent spies, for they have the ability to grant
visions of what they have witnessed to others - the Queen's Hands sometimes use summoned zebubs to
observe suspects from afar.
