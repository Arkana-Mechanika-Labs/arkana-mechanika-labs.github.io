---
title: Locations (DARKLAND.LOC)
linkTitle: "Locations"
weight: 1
---

All named locations on the Darklands wilderness map: cities, villages, castles, monasteries, dungeons, caves, shrines, etc. This data is copied into each save file at game creation and updated there during play.

{{< format-meta
  ext="<code>DARKLAND.LOC</code>"
  location="Game root"
  endian="Little-endian (16-bit)"
  size="24,334 B — 2-byte count (0x019E = 414) + 414 × 58-byte location records"
  compression="None"
  magic="None — num_locations word = 0x019E at 0x00"
  status="partial"
  source="Wendigo — darkland.loc.xml; field names from the restoration's travel and card code, checked against save file copies"
>}}

{{< format-caution >}}
**Partial.** The restoration's code names nearly every field of the 58-byte record from how the game uses it. Still unnamed: +0x02 (non-zero for non-cities) and +0x10, which nothing in the game reads, and the trailing bytes +0x22–+0x25. The game's cards can read and set three local values, a mark and three recorded words per place, but what the game stores in them is not established. Runtime fields (`local_rep`, `inn_cache_idx`) are zero in the static file and live in save copies.
{{< /format-caution >}}

*Canonical source: `darkland.loc.xml` ([Wendigo's Darklands repo](https://github.com/vvendigo/Darklands))*

## File Layout

```
Offset 0x00:  word          num_locations = 0x19e (414)
Offset 0x02:  location[414] locations
```

## location struct (58 bytes)

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| +0x00 | 2 | `icon` | Map image type (see enum below) |
| +0x02 | 2 | *(unknown)* | Zero for cities; other locations usually range from `0x08` to `0x0E`; not read by the game |
| +0x04 | 4 | `coords` | Map coordinates (x word + y word) |
| +0x08 | 2 | `notice_range` | How far away (in map tiles) a travelling party notices the place; values 1–10 |
| +0x0a | 2 | `danger` | Added to the weight of random encounters near the place; usually 1–5, pagan altars use `0x63` |
| +0x0c | 2 | `menu` | Arrival card: the card/menu displayed on entering the location |
| +0x0e | 2 | `encounter_card` | The place's own encounter card; usually `0x62`, castles occupied by Raubritters use `0x92` |
| +0x10 | 1 | *(constant)* | Always `0xFF`; not read by the game |
| +0x11 | 1 | `city_size` | City size: 3=small to 8=Köln; non-cities always 1 (the game counts up to 4 as small, 5–6 as moderate, more as large) |
| +0x12 | 2 | `local_rep` | Local reputation, −99 to 99 (0 in this file; non-zero in save copies) |
| +0x14 | 1 | `flags` | Bit flags: `0x04` destroyed (a destroyed place is never chosen as the nearest of its kind), `0x80` set after a city's uprising; zero for active sites, ruins use values such as `0x04`, `0x20`, or `0x24` |
| +0x15 | 3 | `local_values[3]` | Three signed values the cards can read and set; `19 19 19` (25 each) in this file; meaning unknown |
| +0x18 | 2 | `inn_cache_idx` | Inn item cache index (0xffff in this file = nothing stored; set in save) |
| +0x1a | 2 | `mark` | A mark the cards can test; `0x0000` in this file; meaning unknown |
| +0x1c | 6 | `recorded[3]` | Three words the cards can record and read back; zero for almost all sites, Nürnberg's first word is `0x00C0`; meaning unknown |
| +0x22 | 4 | *(constant)* | Zero-filled block; not read |
| +0x26 | 20 | `name` | Location name string |

## location_icon enum

| Value | Location type |
|-------|---------------|
| 0x00 | City |
| 0x01 | Castle (lord or evil lord) |
| 0x02 | Castle (Raubritter) |
| 0x03 | Monastery |
| 0x04 | Possibly tomb or pagan altar |
| 0x05 | Cave (subtype unresolved) |
| 0x06 | Mines |
| 0x08 | Village |
| 0x09 | Ruins of a village |
| 0x0a | Village (square variant; apparently unused) |
| 0x0d | Tomb |
| 0x0f | Dragon's lair (invisible) |
| 0x10 | Spring |
| 0x11 | Lake |
| 0x12 | Shrine |
| 0x13 | Cave (subtype unresolved) |
| 0x14 | Pagan altar |
| 0x15 | Witch sabbat |
| 0x16 | Templar castle (black-topped variant) |
| 0x17 | Hochkönig / Baphomet castle |
| 0x18 | Alpine cave |
| 0x19 | Lady of the lake (magician/astrologer) |
| 0x1a | Ruins of a Raubritter's castle |

Any unlisted icon values display as the standard castle-style image.

## Validation Notes

- Raw `DARKLAND.LOC` bytes confirm the shifted tail-half layout used by the restoration's parser
- `0x15..0x17` is `local_values`, `19 19 19` in every record of the file
- `0x18..0x19` is `inn_cache_idx`
- `0x1a..0x1b` is `mark`, zero in the file
- `0x1c..0x21` is `recorded`, three words
- `0x22..0x25` is a 4-byte zero block
- `0x26..0x39` is the name string
- record 373 (icon 5) lies at map row 931, one row below the map's last row; the party cannot step onto it, in the original as in the restoration

## Confidence

High for the named fields: the restoration's code uses them as the game does and round-trips the records through saved games. The meaning of `local_values`, `mark` and `recorded` is open.
