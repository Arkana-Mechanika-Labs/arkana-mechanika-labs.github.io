---
title: Enemies (DARKLAND.ENM)
linkTitle: "Enemies"
weight: 2
---

All enemy and creature definitions: stats, equipment, sprite references, palette indices, and individual named enemy instances.

{{< format-meta
  ext="<code>DARKLAND.ENM</code>"
  location="Game root"
  endian="Little-endian (16-bit)"
  size="16,452 B — 71 × 204-byte enemy_type + 82 × 24-byte enemy records"
  compression="None"
  magic="None — first record begins immediately at 0x00"
  status="partial"
  source="Wendigo — darkland.enm.xml; field names and meanings from the restoration's battle code, checked against the original game"
>}}

{{< format-caution >}}
**Nearly complete.** The restoration's battle code reads every field of both record types except a handful of bytes: in each `enemy_type` record +0x13 (copied into the battle's enemy data, use not established), +0x2F, +0xB7–+0xB8 and +0xB9 (copied, use uncertain); in each `enemy` record the last byte, +0x17.
{{< /format-caution >}}

*Canonical source: `darkland.enm.xml` ([Wendigo's Darklands repo](https://github.com/vvendigo/Darklands))*

## File Layout

```
Offset 0x00:    enemy_type[71]  — 71 enemy type definitions (204 bytes each)
Offset 0x3894:  enemy[82]       — 82 individual named enemy instances (24 bytes each)
```

## enemy_type struct (204 bytes)

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| +0x00 | 4 | `enemy_image` | Image group code (e.g. `E00`, `M03`); `E??` = human, `M??` = monster |
| +0x04 | 10 | `type_name` | Internal name (e.g. `Sergeant1`); variants use number suffix |
| +0x0e | 1 | `num_variants` | First instance: variant count. Subsequent variants: `0xff` |
| +0x0f | 1 | `colour_schemes` | Number of colour schemes to choose from |
| +0x10 | 1 | `palettes_per_scheme` | Palettes in each colour scheme |
| +0x11 | 1 | `palette_start` | Starting palette index in `ENEMYPAL.DAT` |
| +0x12 | 1 | `placement_base` | Base index into the battle's placement tables (where the enemy is set on the field); the battle uses 2 for missile users and spell casters |
| +0x13 | 1 | *(unknown)* | Copied into the battle's enemy data; its use is not established |
| +0x14 | 7 | `attrs` | Attributes (`attribute_set`): endurance, strength, agility, perception, intelligence, charisma, divine favor |
| +0x1b | 19 | `skills` | Skills (`skill_set`), in the game's order; non-weapon skills usually = 0x14 |
| +0x2e | 1 | `load` | Base load, before the weight of what the enemy carries is added |
| +0x2f | 1 | *(constant)* | Always `0x00`; not read |
| +0x30 | 2 | `effect_immunity` | Effects the enemy does not feel: one bit per effect type 0–11 (non-zero on gnomes, demons, the dragon, gargoyles, evil alchemists) |
| +0x32 | 66 | `potion_dice[22]` | 22 triplets (dice sides, addition, quality), one per potion: how many of each potion the enemy carries and their quality |
| +0x74 | 30 | `component_dice[10]` | 10 triplets in the same form for alchemical components |
| +0x92 | 2 | `armour_types[2]` | Item type of the two armour pieces (vital, limb) |
| +0x94 | 2 | `armour_items[2]` | Item codes of the two armour pieces (0xff = no armour) |
| +0x96 | 1 | `armor_q` | Armor quality; if no armor: effective armor class |
| +0x97 | 1 | `shield_type` | Item type of shield |
| +0x98 | 1 | `shield_item` | Item code of shield |
| +0x99 | 1 | `shield_q` | Shield quality |
| +0x9a | 3 | `missile` | Missile weapon: item type, item code, quality |
| +0x9d | 3 | `ammunition` | Ammunition: item type, item code, count carried |
| +0xa0 | 6 | `weapon_types[6]` | Item types of up to six hand weapons that might be carried (0xff ends the list) |
| +0xa6 | 6 | `weapon_items[6]` | Item codes of those six hand weapons |
| +0xac | 1 | `weapon_q` | Weapon quality; if no weapon: effective weapon quality |
| +0xad | 4 | `armour_drops[2]` | Per armour piece, the item type and quality the enemy carries as loot (type 0xff = nothing; another negative type or quality = the worn piece's) |
| +0xb1 | 2 | `shield_drop` | Shield left behind: item type, quality |
| +0xb3 | 2 | `weapon_drop` | Hand weapon left behind: item type, quality |
| +0xb5 | 2 | `missile_drop` | Missile weapon left behind: item type, quality |
| +0xb7 | 2 | *(unknown)* | Not read |
| +0xb9 | 1 | *(unknown)* | Copied into the battle's enemy data; use uncertain |
| +0xba | 2 | `strength_bonus_dice` | Dice (sides, addition) for the strength bonus of a group led by this kind |
| +0xbc | 2 | `endurance_bonus_dice` | Dice for the group's endurance bonus |
| +0xbe | 2 | `skill_bonus_dice` | Dice for the group's weapon-skill bonus |
| +0xc0 | 6 | `money_dice_sides[3]` | 16-bit dice sides for the group's money: florins, groschen, pfennigs |
| +0xc6 | 6 | `money_dice_add[3]` | 16-bit additions to those money rolls |

Notes:
- `enemy_image` is a 3-character image group plus null terminator
- melee weapon skills tend to be equal within one enemy definition; non-weapon skills are usually `0x14`
- the first template of a kind and the templates after it (`num_variants` = `0xff`) are the kind's variants; a battle picks the variant by the band's quality
- the potion dice cover the 22 potions in item-code order; each roll (one die of the given sides, plus the addition) gives the number carried, with the triplet's quality
- the `*_drop` fields describe the equipment the enemy carries as loot, which is what it leaves when it falls

## enemy struct (24 bytes)

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| +0x00 | 2 | enemy type | Index into the enemy types array |
| +0x02 | 20 | `name` | Name string, zero-padded |
| +0x16 | 1 | `flags` | Bits 0–5: which of the template's six hand weapons this enemy may carry; `0x40`: uses missiles; `0x80`: casts spells |
| +0x17 | 1 | *(unknown)* | Not read |

## Notes

- `DARKLAND.ENM` contains 71 type records and 82 named enemy instances
- several enemies can share one template (and so one kind with its variants); a change to a template changes all of them
- a few bytes are still unnamed (see the note at the top)

## Confidence

High. Confirmed by `darkland.enm.xml` and by the restoration's battle code, which builds the enemies from every named field and is checked against the original game.
