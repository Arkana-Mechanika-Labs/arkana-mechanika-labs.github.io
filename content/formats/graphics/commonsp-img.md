---
title: COMMONSP.IMG — Common Sprite Bank
linkTitle: "Common sprites"
weight: 6
---

Compact startup graphics bank loaded during the VGA bootstrap phase. It holds the fourteen small sprites every screen shares: the mouse pointer, the pieces of the party-panel frames (plain, and lit for the selected member), the corners of framed boxes, the backgrounds of a panel row and of the panel column, and the shield shown for a dead member. Loaded by `DARKLAND.EXE` at startup, after `mgraphic.exe` is installed.

{{< format-meta
  ext="<code>COMMONSP.IMG</code>"
  location="<code>DARKLAND\</code>"
  endian="Little-endian (16-bit)"
  size="4,078 B fixed (0x0FEE) — length word + 14-entry offset table + 4,048-byte payload"
  compression="None"
  magic="None — payload_length word (0x0FD0) at 0x00"
  status="high"
  source="RE — direct file inspection + DARKLAND.EXE startup analysis (2026-04-16); sprite encoding and roles from the restoration's decoder, which draws all 14 sprites"
>}}

*Reverse-engineered from direct file inspection and `DARKLAND.EXE` startup analysis (2026-04-16); completed with the restoration's decoder.*

## File Layout

```
Offset 0x0000:  word       payload_length = 0x0FD0
Offset 0x0002:  word[14]   sprite_offsets — paragraph (16-byte) offsets into the payload
Offset 0x001E:  byte[0x0FD0] payload
```

The leading word is the payload length (`0x0FD0 = 4048`). The header is `0x001E` bytes: `0x001E + 0x0FD0 = 0x0FEE` exactly matches the file size.

The offset table begins at word 1 and contains 14 entries, one per sprite. Each entry counts 16-byte paragraphs from the start of the payload, so sprite *i* starts at payload byte `entry × 16`. The first entry is zero because the first sprite starts the payload. The program turns the 14 entries into the mouse pointer and 13 startup globals: `A3D6`, `A3E5`, `A2E9`, `A33B`, `A33E`, `A392`, `A660`, `A662`, `A664`, `A666`, `A626`, `A628`, `A2E5`.

## Sprite Table

| Entry | Paragraph | File offset | Size (w × h) | Sprite |
|-------|-----------|-------------|--------------|--------|
| 0 | `0x0000` | `0x001E` | 27 × 15 | Mouse pointer |
| 1 | `0x0012` | `0x013E` | 55 × 1 | Line above a panel row |
| 2 | `0x0016` | `0x017E` | 55 × 1 | Line below a panel row |
| 3 | `0x001A` | `0x01BE` | 4 × 40 | Left and right edge of a panel row |
| 4 | `0x0027` | `0x028E` | 4 × 40 | Edge of the selected member's row |
| 5 | `0x0034` | `0x035E` | 55 × 1 | Line above the selected member's row |
| 6 | `0x0038` | `0x039E` | 55 × 1 | Line below the selected member's row |
| 7 | `0x003C` | `0x03DE` | 5 × 4 | Top-left corner of a framed box |
| 8 | `0x003E` | `0x03FE` | 5 × 4 | Bottom-left corner |
| 9 | `0x0040` | `0x041E` | 5 × 4 | Top-right corner |
| 10 | `0x0042` | `0x043E` | 5 × 4 | Bottom-right corner |
| 11 | `0x0044` | `0x045E` | 55 × 38 | Background of one member's row |
| 12 | `0x00CA` | `0x0CBE` | 55 × 11 | Strip of the panel column's background, tiled down the column |
| 13 | `0x00F1` | `0x0F2E` | 14 × 15 | Shield of a dead member |

## Sprite Encoding

Each sprite uses the same row-run form as the battle graphics (`BATTLEGR.IMG`):

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| +0x00 | 1 | `width_minus_1` | Sprite width minus one |
| +0x01 | 1 | `height` | Number of rows |
| +0x02 | varies | `rows[height]` | Per row: a pixel count byte, the row's first column byte, then that many palette-indexed pixels |

Colour 0 is transparent. Dominant pixel values are in the range `0x96..0x9F`.

> **Note:** Short ASCII strings sit just before several sprites (for example `HALLEN`, `CORIDO`, `KBATLMN`). They fill the padding between the end of one sprite and the next 16-byte paragraph boundary and are never read by the game; they look like leftovers from the tool that built the file. Earlier notes read them as sprite labels.

## How the Engine Uses This File

The startup helper `1699:179A0`:

1. Loads `COMMONSP.IMG` into the staging buffer set up at `C103:C105`.
2. Calls `0DDD:0004` (a shared object-allocation service) with the first payload word and tag string `CnnmSp`; stores the returned handle in `9C42`.
3. Calls `0EC4:2EB4` (a far memory-copy helper) with the payload body and the returned base.
4. Walks the 14-entry offset table, sets the default mouse pointer from the first entry, and seeds 13 startup globals in regions `A2xx`, `A3xx`, `A6xx` with the other entries, rebased against the installed base.

Later presentation logic compares `[9C42]` against runtime-selected resource handles, confirming that `COMMONSP.IMG` is installed as a durable common-asset bank rather than a one-shot load buffer.

## Relationship to BATTLEGR.IMG

`COMMONSP.IMG` belongs to the same image-bank family as `BATTLEGR.IMG`. Both files begin with a payload-length word, carry a table of paragraph offsets, and hold row-run sprites. `BATTLEGR.IMG` holds 201 sprites behind a `0x194`-byte header, with similar leftover strings (such as `$VILLA0`, `$MINET3`, `$CITYW0`) in its padding.

## Confidence

High. The restoration's decoder reads all 14 sprites with this layout, every sprite's rows end inside its slot, and the sprites are drawn on the game's screens.
