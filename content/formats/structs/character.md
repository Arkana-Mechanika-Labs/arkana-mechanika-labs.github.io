---
title: Character Record (Save File)
linkTitle: "Character record"
weight: 1
---

Each character in a Darklands save file occupies exactly **554 bytes (0x22a)**. Fields are **not sequential** — there are gap bytes throughout. All offsets are relative to the start of the character record.

{{< format-meta
  ext="Embedded struct — not a standalone file"
  location="Inside <code>dksave*.sav</code>, repeated num_characters times starting at 0x189"
  endian="Little-endian (16-bit)"
  size="554 B fixed (0x22A)"
  compression="None"
  magic="N/A"
  status="partial"
  source="Wendigo — dksaveXX.sav.xml"
>}}

{{< format-caution >}}
**Partial.** The first 0x80 bytes of a character record are the same record the game uses for a fighter in battle, so many of the "gap" bytes between the character fields are battle working data (position, facing, target, readied weapon values). The restoration's code names nearly all of them; two bytes (+0x1C and +0x7F) are still unnamed. Equipment type and quality fields are non-adjacent.
{{< /format-caution >}}

*Source: `dksaveXX.sav.xml` ([Wendigo's Darklands repo](https://github.com/vvendigo/Darklands))*

> **Note:** Darklands has no class system. Characters are defined by backgrounds, occupations, and 19 individual skills. Equipment type and quality for each slot are **not adjacent** in the struct — see the table below.

## Field Layout

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| +0x00 | 2 | `roster_location` | Location where the character was created or last left the party; an inn's roster lists the characters left there |
| +0x02 | 12 | *(battle data)* | Battle working fields: screen place, position and destination on the battlefield, weapon range, strike quality |
| +0x0e | 2 | *(battle data)* | Pointer (in the program's memory) to the animation data of the current pose |
| +0x10 | 2 | *(battle data)* | Current battle action |
| +0x12 | 2 | `age` | Character age |
| +0x14 | 1 | `status` | 0 = empty, 1 = able, 2 = unconscious, 3 = dead, 5 = away |
| +0x15 | 1 | `heraldic_shield` | Coat-of-arms letter (`'A'`–`'O'`); references `pics\shield?.pic` |
| +0x16 | 1 | *(battle data)* | Animation slot |
| +0x17 | 1 | `sex` | 0 = male, 1 = female |
| +0x18 | 10 | *(battle data)* | Battle working fields: pose, facing, animation frame, aim delay, step and frame delays, fighting and aiming values (+0x1C unnamed) |
| +0x22 | 1 | `equip_missile_type` | Item type of equipped missile weapon |
| +0x23 | 1 | *(battle data)* | Least skill of the readied weapon |
| +0x24 | 1 | `firewall_strength` | Strength of the last Firewall potion drunk (in battle: the fighter's resistance to fire) |
| +0x25 | 25 | `full_name` | Full character name |
| +0x3e | 11 | `short_name` | Nickname (10 chars + null; the null of a 10-letter nickname lands on +0x48) |
| +0x48 | 1 | `weapon_potions` | Weapon potions in effect: high nibble the damage bonus, low nibble the penetration bonus |
| +0x49 | 1 | `encumbrance` | Total weight of the equipped items (a signed byte) |
| +0x4a | 1 | *(battle data)* | Current target |
| +0x4b | 1 | `equip_vital_type` | Item type of equipped vital (torso) armor |
| +0x4c | 1 | `equip_leg_type` | Item type of equipped leg armor |
| +0x4d | 2 | *(battle data)* | Armour values of the two pieces |
| +0x4f | 1 | `equip_vital_q` | Quality of equipped vital armor |
| +0x50 | 1 | `equip_leg_q` | Quality of equipped leg armor |
| +0x51 | 1 | `equip_weapon_type` | Item type of equipped weapon |
| +0x52 | 3 | *(battle data)* | Readied weapon's speed, class and damage |
| +0x55 | 1 | `armour_potions` | Armour potions in effect: high nibble the Firewall, low nibble the Hardarmor bonus (saints' battle blessings use the same byte) |
| +0x56 | 2 | *(battle data)* | Readied weapon's least and full strength |
| +0x58 | 1 | `equip_weapon_q` | Quality of equipped weapon |
| +0x59 | 1 | *(battle data)* | Skill of the readied weapon |
| +0x5a | 1 | `equip_missile_q` | Quality of equipped missile weapon |
| +0x5b | 1 | `equip_shield_q` | Quality of equipped shield |
| +0x5c | 1 | `equip_shield_type` | Item type of equipped shield |
| +0x5d | 7 | `curr_attrs` | Current attribute values (`attribute_set`) |
| +0x64 | 7 | `max_attrs` | Maximum attribute values (`attribute_set`) |
| +0x6b | 19 | `skills` | Skill values (`skill_set`) |
| +0x7e | 1 | `num_items` | Number of item stacks carried (a signed byte) |
| +0x7f | 1 | *(unknown)* | — |
| +0x80 | 20 | known saints | 160-bit bitmask — one bit per saint |
| +0x94 | 22 | `formulae_known` | Bitmask — 3 bits per byte (quality levels q45/q35/q25) |
| +0xaa | 384 | `items` | Up to 64 `item` structs (6 bytes each) |

## attribute_set (7 bytes)

| Offset | Attribute |
|--------|-----------|
| +0x00 | Endurance |
| +0x01 | Strength |
| +0x02 | Agility |
| +0x03 | Perception |
| +0x04 | Intelligence |
| +0x05 | Charisma |
| +0x06 | Divine Favor |

## skill_set (19 bytes)

| Offset | Skill | Code |
|--------|-------|------|
| +0x00 | Edged Weapon | `wEdg` |
| +0x01 | Impact Weapon | `wImp` |
| +0x02 | Flail Weapon | `wFll` |
| +0x03 | Polearm | `wPol` |
| +0x04 | Thrown Weapon | `wThr` |
| +0x05 | Bow | `wBow` |
| +0x06 | Missile Weapon | `wMsl` |
| +0x07 | Alchemy | `alch` |
| +0x08 | Religion | `relg` |
| +0x09 | Virtue | `virt` |
| +0x0a | Speak Common | `spkC` |
| +0x0b | Speak Latin | `spkL` |
| +0x0c | Read/Write | `r_w` |
| +0x0d | Healing | `heal` |
| +0x0e | Artifice | `artf` |
| +0x0f | Stealth | `stlh` |
| +0x10 | Streetwise | `strw` |
| +0x11 | Riding | `ride` |
| +0x12 | Woodwise | `wdws` |

## item (6 bytes)

| Offset | Field |
|--------|-------|
| +0x00 | Item code (word — index into `darkland.lst` item definitions) |
| +0x02 | Type |
| +0x03 | Quality |
| +0x04 | Quantity |
| +0x05 | Weight |
