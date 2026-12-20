+++
id = "ref/oath/corruption"
kind = "class_option"
title = "Oath against Corruption"
source_ids = ["ultimate-magic"]
provenance = [
  { dataset = "pathfinder-data-1-e", record = "corruption", path = "json/class_ability_oaths.json" },
]
[[sources]]
publication = "ultimate-magic"
page = "60-61"

[fields]
kind = "class_option"
group = "paladin-oath"
features = [
  { anchor = "aura-of-purity", level = 3 },
  { anchor = "cleansing-flame", level = 11 },
  { anchor = "cast-into-the-void", level = 20 },
]
trades = [
  { replaces = "Aura of courage", feature = "aura-of-courage", by = ["aura-of-purity"] },
  { replaces = "Aura of justice", feature = "aura-of-justice", by = ["cleansing-flame"] },
  { replaces = "Holy champion", feature = "holy-champion", by = ["cast-into-the-void"] },
]
+++

More insidious than meddling devils and more destructive than rampaging hordes are the strange alien
entities that bubble up from the deep earth and the strange places beyond the sky. When a paladin
takes this oath, she becomes a hunter of aberrations, protecting the common people from these
bizarre threats. Often the paladin works in secret, not wanting to spread panic about her mission.
Within cities they sometimes have underground bases that give access through the sewers and passages
to strange vaults where the aberrant creatures live.

**Deities:** Abadar, Sarenrae, Shelyn, Torag.

## Aura of Purity (Su) {#aura-of-purity}

At 3rd level, you gain a +4 sacred bonus on saves against spells and effects from creatures of the
aberration type. Allies within 10 feet gain a +1 sacred bonus on these saves. This ability functions
only while the paladin is conscious, not if she is unconscious or dead. This ability replaces aura
of courage.

## Cleansing Flame (Sp) {#cleansing-flame}

At 11th level, you may expend two uses of your smite evil ability to ignite your weapon with a
cleansing blue flame for 1 minute. This flame sheds light as a [torch](ref/eq-misc/torch).
Aberrations within 20 feet of the flame take a -4 penalty on attack rolls against you and your
allies, and your allies within 20 feet of the flame gain a +2 sacred bonus on saving throws against
spells and effects from aberrations. This ability replaces aura of justice.

## Cast into the Void (Su) {#cast-into-the-void}

At 20th level, a paladin becomes a conduit for the power of her god. Her DR increases to 10/evil.
Whenever she uses smite evil and successfully strikes an aberration, the creature must make a Will
save (DC 10 + 1/2 the paladin's level + the paladin's Charisma modifier) or be banished to oblivion.
This ability does not kill the creature, but it is sent to a remote place, such as deep underground
or far into space (if it is a creature native to space), and cannot return under its own power for
at least 100 years.

Whenever the paladin [channels positive energy](ref/ability/channel-energy) or uses lay on hands to
heal a creature, she heals the maximum possible amount. This ability replaces holy champion.

**Code of Conduct:** Hunt aberrations and do not allow them to roam freely or harm others. Destroy
them if you can, or banish them if you cannot.

**Oath Spells:** 1st—_[true strike](ref/spell/true-strike)_;
2nd—_[acute senses](ref/spell/acute-senses)_\*; 3rd—_[touch of idiocy](ref/spell/touch-of-idiocy)_;
4th—_[spell immunity](ref/spell/spell-immunity)_.
