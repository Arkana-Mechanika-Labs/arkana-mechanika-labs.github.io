---
title: CFILE.DAT — Battle Loot Work File
linkTitle: "Battle loot work file"
weight: 8
---

A work file the game writes and removes during battles. It holds the items lying on the battlefield: what the fallen dropped and what the chests hold, as a plain list of the same 6-byte `item` records found in save files. It is not a fixed data file, and the game does not need it to start.

{{< format-meta
  ext="<code>CFILE.DAT</code>"
  location="<code>DARKLAND\</code> (the game folder)"
  endian="Little-endian (16-bit)"
  size="Variable — a multiple of 6 bytes (one 6-byte item record each), no header; may be empty or absent"
  compression="None on disk (packed inside a saved game's battle file)"
  magic="None — no header"
  status="high"
  source="The restoration's code (battle loot and battle-file save/restore), checked against the original game"
>}}

## Item record (6 bytes)

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| `+0x00` | 2 | `code` | Item index into `DARKLAND.LST` item_definitions |
| `+0x02` | 1 | `type` | Item type byte (mirrors the type stored in `darkland.lst`) |
| `+0x03` | 1 | `quality` | Item quality (1–99) |
| `+0x04` | 1 | `quantity` | Stack count |
| `+0x05` | 1 | `weight` | Item weight |

This is the same `item` struct used in save files and `CHARACTR.TMP`. The file is nothing but these records, one after another.

## How the game uses it

- **Blocks.** Each loot pile on the field (a fallen fighter's items) and each chest owns a block of consecutive records in the file. The battle keeps, in memory, each pile's byte offset into the file and its record count, and an offset for each of up to twenty chests. A pile with nothing to drop has no block.
- **Adding.** New blocks are appended at the end of the file (it is opened for appending, so the first append creates it). When a dungeon level is prepared, the chests' contents are moved into the file this way.
- **Taking.** When the party gathers loot, the chosen blocks are read, merged into the list shown on the loot screen (equal items of the same type and quality add up their counts), and cut out of the file; the rest of the file moves down over the gap, and the offsets kept for later piles and chests move down with it. A pile or chest whose block was taken is marked empty.
- **Removing.** The file is removed when a new battlefield is set up, so it only ever holds the current battlefield's loot. A revisit of the same battlefield finds its piles and chests still in it.
- **Saving.** When a game is saved, the battle file beside it (`SAVES\DKSAVEn.BSV`) stores a packed copy of `CFILE.DAT` together with `TERRAIN.FIL`, the other battle work file, if they exist in the game folder; loading the game writes them back or removes them. A game saved before any battle therefore still carries whatever work files an earlier session left in the folder.

## A copy left in a game folder

Because the file outlives the program, a game folder often holds the one the last battle left behind, and its contents differ from one installation to the next. One 24-byte example holds four records:

| Record | Raw bytes | Code | Quality | Qty | Weight | Identified item |
|--------|-----------|------|---------|-----|--------|-----------------|
| 0 | `73 00 98 2D 03 01` | `0x0073` | 45 | 3 | 1 | Essence o'Grace |
| 1 | `70 00 95 2D 02 01` | `0x0070` | 45 | 2 | 1 | New-wind |
| 2 | `66 00 8B 2D 01 02` | `0x0066` | 45 | 1 | 2 | Thunderbolt |
| 3 | `9B 00 9F 23 01 08` | `0x009B` | 35 | 1 | 8 | S.George GreatSwrd |

`type` and `weight` bytes agree with `DARKLAND.LST` for all four entries. This is simply loot that was not gathered in that battle, not a starting inventory.

## Oddities

- A block whose offset points past the end of the file makes the original's cut compute a negative length, and it then writes a 64 KB file.
- Loot counts are added in a single byte when equal items are merged, so more than 255 of the same item wrap around and the excess is lost.

## Confidence

High. The record layout and the file's life cycle (append, take, removal, save and restore) are reimplemented in the restoration's code and checked against the original game.
