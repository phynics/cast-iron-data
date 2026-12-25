+++
id = "ref/feat/aquatic-advantage"
kind = "feat"
title = "Aquatic Advantage"
aon = "FeatDisplay.aspx?ItemName=Aquatic%20Advantage"
source_ids = ["monster-codex"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "aquatic_advantage", path = "json/feat01.json" },
]
access = [
  { who = "ref/race/sahuagin", strength = "common" },
]
[[sources]]
publication = "monster-codex"
page = "188"

[fields]
kind = "feat"
prerequisites = "Combat Reflexes, must have a natural swim speed."
prerequisite_feats = ["ref/feat/combat-reflexes"]
benefit = "A creature that lacks a swim speed provokes an attack of opportunity from you when it attacks you underwater. You don't get an attack of opportunity if the attacker is under the effects of freedom of movement."
+++

Foes without a swim speed provoke attacks of opportunity from you underwater.\
**Prerequisites:** [Combat Reflexes](ref/feat/combat-reflexes), must have a natural swim speed.\
**Benefit:** A creature that lacks a swim speed provokes an attack of opportunity from you when it
attacks you underwater. You don't get an attack of opportunity if the attacker is under the effects
of [freedom of movement](ref/spell/freedom-of-movement).
