# Source review for the Golden Release

29 December 2026 · [Cast Iron #1345](https://github.com/phynics/cast-iron/issues/1345)
Baseline [data v1.2.0](https://github.com/phynics/cast-iron-data/tree/8e81ad1b860189d9b4df38daa0831ef7370b4811)
and [app v1.8.0](https://github.com/phynics/cast-iron/tree/e2cac7c5377b39985900c685cf9bd46649226f01).
Counts below describe that baseline before these corrections. Keep the ticket open for the
remaining wording checks and review of the actual packages.

## Hodgepodge from the Grand Lodge!

[Paizo published both prestige archetypes in the article](https://paizo.com/blog/hodgepodge-from-the-grand-lodge)
by Luis Loza on 20 May 2019. Only two entries cite this publication. Both already use
`legal#community-use` alone. The earlier decision retained an Open Game License basis
for other entries. The baseline contains no such entries.

Compare the two bodies under `entries/pclass/` to the article's Prestige Archetypes section.
Strip internal link destinations, keep their visible labels and compare lowercase words in
order, ignoring punctuation. The unmatched paragraph in each case is a class and progression
summary present in [Pathfinder Data 1e](https://github.com/jasontankapps/pathfinder-data-1-e/blob/08ea71f24375908d0190c822fd1fd080797667a9/json/prestige_classes.json)
but absent from the article. Remove these two summaries. Keep the typed class relationships.

| Entry | Dataset line | Matching words before | Matching words after |
|---|---:|---:|---:|
| Deadeye Devotee (Arcane Archer) | 233 | 310 of 332 | 310 of 310 |
| Thought Thief (Arcane Trickster) | 333 | 293 of 315 | 293 of 293 |

Apply the project's [blog decision](https://github.com/phynics/cast-iron/issues/36#issuecomment-6974127110)
to the remaining article text. Record Community Use alone for the publication and remove
the associated pending Section 15 title together. Retain the author credit, publication ID,
share slot 439 and both permanent entry IDs. The post supplies no Section 15 text to add.
Review the [policy](https://paizo.com/licenses/communityuse), required notices, contact
information and free access for each distribution. This comparison establishes origin only.

## Editorial notes

The [original inventory](https://github.com/phynics/cast-iron/blob/v1.8.0/docs/research/editorial-footnotes.tsv)
describes an older corpus. Match by entry ID, anchor and normalized text hash using the
[original parser](https://github.com/phynics/cast-iron/blob/v1.8.0/scripts/editorial-footnotes-nested.py).
For the [scan outside footnotes](https://github.com/phynics/cast-iron/blob/v1.8.0/docs/research/editorial-notes-outside-footnotes.tsv)
use entry ID and text hash. A moved line or changed key alone cannot prove a removal.
These scans do not detect every possible unmarked insertion.

- 693 footnote blocks in 515 entries. 667 match the old inventory, including 181 bonus
  feat legends. None match the old removal list. The 26 other blocks are 16 spell markers,
  four Combat Styles prerequisites and six faith conditions. Retain the markers and sourced
  conditions. The corresponding data commits are `1d0463e66`, `4c01da654`, `664799cec`
  and `0f251d9cf`.
- 27 matches outside footnotes in 26 entries. 26 are previously identified book prose.
  Storykin also appears in *Plane-Hopper's Handbook*, p. 31. Retain all 27.
- [Data #123](https://github.com/phynics/cast-iron-data/pull/123) removed 60 footnotes
  and 15 paragraphs after restorations. The Tavern Toolbox plug and compiled Age lists
  are gone. Age retains the aging legends. [Data #644](https://github.com/phynics/cast-iron-data/pull/644)
  removed the extra Maniac Hand statistics and their editorial assumptions.
- Four Animated Object references left unverified in [data #113](https://github.com/phynics/cast-iron-data/pull/113)
  have print support in *The Twice-Damned Prince*, pp. 68–69, and *Haunting of Harrowstone*,
  pp. 80–81. Keep the structured citations and historical exclusion record.

### Five pointers corrected here

| Entry and footnote | Evidence | Disposition |
|---|---|---|
| Making Basic Treasure Interesting, b | *GameMastery Guide*, p. 110 names the dictionary. [The dataset](https://github.com/jasontankapps/pathfinder-data-1-e/blob/08ea71f24375908d0190c822fd1fd080797667a9/json/rules_gm03.json#L815) adds a Wikipedia pointer. | Keep the book title in the paragraph. Replace the pointer with the printed source citation at the existing anchor. |
| Bone, Jade, Stone and Wood Idol, s | *What Lies in Dust*, pp. 82–85 describes Share Abilities. [The dataset](https://github.com/jasontankapps/pathfinder-data-1-e/blob/08ea71f24375908d0190c822fd1fd080797667a9/json/monsters14.json#L920) adds navigation instructions. | Retain the ability name, footnote anchors and marked spells. Remove the navigation prose. |

### Twelve paraphrases to resolve before selecting an edition

The old inventory marked these rows for retention without a text match in the reference
sites. The actions below concern the words still present. Preserve the mechanics and
anchors when replacing text. Record any omissions in the ledger.

| Entry and footnote | Source | Next action |
|---|---|---|
| Improved Familiars, c | *Bestiary 5*, p. 57 | Verify eligibility separately from the construction recipe. Omit the crafting requirement unless independently supported. |
| Improved Familiars, t | *Core Rulebook*, p. 127 | Check the five template substitutions individually and credit their sources. Omit any unsupported substitutions. |
| Improved Familiars, e | Creature entries for sootwing bat, isitoq, seru, shadow drake, pooka, nehushtan and familiar automaton | Verify each alignment restriction before replacing the blanket assertion. |
| Improved Familiars, n | *Bestiary 4*, p. 220 and *Plane-Hopper's Handbook*, p. 16 | Separate the nosoi qualifications for Improved Familiar and Personal Chronicler. |
| Gozreh, w | *Inner Sea Gods*, p. 75 | Restate the water transmission condition and retain its targets. |
| Iapholi, m | *Pathfinder* 144, p. 75 | Retain the magical beast restriction in a short label. |
| Urgathoa, n | *Inner Sea Gods*, p. 163 | Retain the necromancer restriction in a short label. |
| Ydersius, s | *Pathfinder* 42, p. 71 | Retain the snake or serpent restriction in a short label. |
| Miscellaneous Actions, 2 | *Core Rulebook*, p. 203 | Distinguish readying from performing the readied action. |
| Overland Movement, 1 | *Core Rulebook*, p. 174 | Restore the carrying capacity reference and check the plural. |
| The Cosmic Caravan, c | *Occult Mysteries*, p. 37 | Verify the reroll and all three sign choices against print. |
| Detect Evil, e | *Core Rulebook*, p. 266 | Check both exclusions against their rows in the table. |

### Package review still required

Check the short Acolyte of Apocrypha condition against *Divine Anthology*, pp. 22–27,
and the 17 spellbook legends against *Ultimate Magic*, p. 121. Use a trait reference
and a short school label where the wording is editorial.

Verify the actual website and Prepared packages after the next corpus pin. The source
bundle needs a separate review. The append-only ledger retains 228 historical #109
rows marked `Text:`, plus other import excerpts. Some app research files also preserve
old wording. The compiler replaces ledger descriptions with public labels in the reader.
That filtering does not extend to the source trees. Keep the rebuild kit private until
its contents and any proposed host have been reviewed.
