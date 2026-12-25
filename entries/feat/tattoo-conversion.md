+++
id = "ref/feat/tattoo-conversion"
kind = "feat"
title = "Tattoo Conversion"
aon = "FeatDisplay.aspx?ItemName=Tattoo%20Conversion"
source_ids = ["monster-summoners-handbook"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "tattoo_conversion", path = "json/feat16.json" },
]
relations = [
  { kind = "prerequisite", target = "ref/feat/inscribe-magical-tattoo", label = "or" },
  { kind = "prerequisite", target = "ref/feat/varisian-tattoo", label = "or" },
]
access = [
  { name = "Acadamae", strength = "common" },
  { name = "Cheliax", strength = "common" },
  { name = "Nidal", strength = "common" },
]
[[sources]]
publication = "monster-summoners-handbook"
page = "15"

[fields]
kind = "feat"
prerequisites = "Inscribe Magical Tattoo or Varisian Tattoo; Tattoo Attunement; Spellcraft 15 ranks; ability to cast control summoned creature."
prerequisite_feats = ["ref/feat/inscribe-magical-tattoo", "ref/feat/tattoo-attunement", "ref/feat/varisian-tattoo"]
benefit = "Once per day as a standard action that provokes attacks of opportunity, you can make a melee touch attack against a summoned creature to transform it into a magical tattoo on your body as per Tattoo Attunement. When you later transform the creature from tattoo to creature form, you can attempt an opposed Spellcraft check against the creature's original summoner; if that summoner is unconscious or dead, you automatically succeed at the check. If you succeed, the creature must succeed at a Will save (DC = 10 + your caster level) or treat you as the caster of the spell that originally summoned it for the remaining duration of the spell. This is a supernatural ability."
+++

Your have turned your deep knowledge of creating tattoos from summoned creatures into an offensive
weapon.\
**Prerequisites:** [Inscribe Magical Tattoo](ref/feat/inscribe-magical-tattoo) or
[Varisian Tattoo](ref/feat/varisian-tattoo); [Tattoo Attunement](ref/feat/tattoo-attunement);
Spellcraft 15 ranks; ability to cast control summoned creature.\
**Benefit:** Once per day as a standard action that provokes attacks of opportunity, you can make a
melee touch attack against a summoned creature to transform it into a magical tattoo on your body as
per Tattoo Attunement. When you later transform the creature from tattoo to creature form, you can
attempt an opposed Spellcraft check against the creature's original summoner; if that summoner is
unconscious or dead, you automatically succeed at the check. If you succeed, the creature must
succeed at a Will save (DC = 10 + your caster level) or treat you as the caster of the spell that
originally summoned it for the remaining duration of the spell. This is a supernatural ability.
