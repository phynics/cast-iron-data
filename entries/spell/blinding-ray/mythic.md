+++
id = "ref/spell/blinding-ray/mythic"
kind = "rule"
title = "Blinding Ray, Mythic"
source_ids = ["mythic-adventures"]
relations = [
  { kind = "addon", target = "ref/spell/blinding-ray", label = "mythic" },
]
[[sources]]
publication = "mythic-adventures"
page = "86"

[fields]
kind = "list_row"
list = "mythic_spell"
summary = { text = "Dazzles on a save; blinds 1d4 rounds on a failure. Light-sensitive targets suffer more.", written = true }
+++

On a successful saving throw, the target is dazzled for 1 round. On a failed saving throw, the
target is instead blinded for 1d4 rounds.

A target with light blindness, light sensitivity, or any other vulnerability to light is instead
blinded for 1d4 rounds on a successful saving throw and permanently blinded on a failed saving
throw.
